"""Exemplo integrado em memória, sem concorrência nem persistência transacional.

Objetivo: ligar domínio, política intercambiável, criação e observadores.
Entradas: código não vazio, saldo inteiro não negativo, quantidade inteira positiva.
Execute com Python 3.10+. Não cria arquivos e não usa rede.
Saída esperada:
5 5
1 evento(s); 0 falha(s)
Recusada: Limite da política
5 5
JSON recuperado: Centro 5
"""
from dataclasses import dataclass, asdict
from typing import Protocol
import json


class Posicao:
    """Saldo do mesmo produto numa unidade; alterações coordenadas pelo serviço."""
    def __init__(self, unidade, codigo, saldo):
        if not isinstance(unidade, str) or not unidade.strip():
            raise ValueError("Unidade inválida")
        if not isinstance(codigo, str) or not codigo.strip():
            raise ValueError("Código inválido")
        if type(saldo) is not int or saldo < 0:
            raise ValueError("Saldo inválido")
        self.unidade, self.codigo, self._saldo = unidade, codigo, saldo

    @property
    def saldo(self):
        return self._saldo


class Politica(Protocol):
    def verificar(self, quantidade: int) -> None: ...


class SemLimiteAdicional:
    def verificar(self, quantidade):
        return None


class LimitePorOperacao:
    def __init__(self, limite):
        if type(limite) is not int or limite <= 0:
            raise ValueError("Limite inválido")
        self.limite = limite

    def verificar(self, quantidade):
        if quantidade > self.limite:
            raise ValueError("Limite da política")


def criar_politica(opcao):
    """Fábrica simples: escolha explícita; não é Factory Method."""
    if opcao == "livre":
        return SemLimiteAdicional()
    if opcao == "limite3":
        return LimitePorOperacao(3)
    raise ValueError("Política desconhecida")


@dataclass(frozen=True)
class TransferenciaConcluida:
    codigo: str
    origem: str
    destino: str
    quantidade: int


class Reposicao:
    """Coordena uma operação; política e observadores são colaboradores externos.

    A política fornecida deve apenas validar, sem modificar as posições.
    Erros de observadores são devolvidos; não desfazem transferência já realizada.
    """
    def __init__(self, politica: Politica):
        self.politica = politica
        self._observadores = []

    def assinar(self, observador):
        if observador not in self._observadores:
            self._observadores.append(observador)

    def transferir(self, origem, destino, quantidade):
        if origem is destino or origem.codigo != destino.codigo:
            raise ValueError("Posições incompatíveis")
        if type(quantidade) is not int or not 0 < quantidade <= origem.saldo:
            raise ValueError("Quantidade inválida")
        self.politica.verificar(quantidade)
        # O serviço é o coordenador de escrita deste pequeno módulo de domínio.
        origem._saldo -= quantidade
        destino._saldo += quantidade
        evento = TransferenciaConcluida(origem.codigo, origem.unidade,
                                       destino.unidade, quantidade)
        erros = []
        for observador in tuple(self._observadores):
            try:
                observador(evento)
            except Exception as erro:
                erros.append(type(erro).__name__)
        return erros


def exportar(posicao):
    """Adaptador: entidade não depende de JSON nem abre arquivos."""
    return json.dumps({"unidade": posicao.unidade, "codigo": posicao.codigo,
                       "saldo": posicao.saldo}, ensure_ascii=False)


def reconstruir(texto):
    registro = json.loads(texto)
    if not isinstance(registro, dict) or not {"unidade", "codigo", "saldo"} <= registro.keys():
        raise ValueError("Registro incompleto")
    return Posicao(registro["unidade"], registro["codigo"], registro["saldo"])


def demonstrar():
    origem, destino = Posicao("Centro", "P01", 8), Posicao("Norte", "P01", 2)
    servico = Reposicao(criar_politica("limite3"))
    historico = []
    servico.assinar(historico.append)
    erros = servico.transferir(origem, destino, 3)
    assert origem.saldo + destino.saldo == 10
    print(origem.saldo, destino.saldo)
    print(len(historico), "evento(s);", len(erros), "falha(s)")
    try:
        servico.transferir(origem, destino, 4)
    except ValueError as erro:
        print("Recusada:", erro)
    assert len(historico) == 1
    print(origem.saldo, destino.saldo)
    recuperada = reconstruir(exportar(origem))
    assert recuperada is not origem
    print("JSON recuperado:", recuperada.unidade, recuperada.saldo)
    assert asdict(historico[0])["quantidade"] == 3


if __name__ == "__main__":
    demonstrar()
