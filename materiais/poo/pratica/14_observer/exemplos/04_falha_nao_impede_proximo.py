# Observer: acompanhar acontecimentos — falha nao impede proximo
# Objetivo: Publicar mudanças para observadores inscritos, acompanhando ordem, cancelamento e falhas.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# ['RuntimeError']
# 5 1

class EstoqueObservavel:
    """Eventos síncronos em memória; falhas de observadores não revertem saldo."""
    def __init__(self, saldo):
        if type(saldo) is not int or saldo < 0:
            raise ValueError("Saldo inválido")
        self.saldo = saldo
        self._observadores = []
    def assinar(self, observador):
        if observador not in self._observadores:
            self._observadores.append(observador)
    def cancelar(self, observador):
        if observador in self._observadores:
            self._observadores.remove(observador)
    def retirar(self, quantidade):
        if type(quantidade) is not int or not 0 < quantidade <= self.saldo:
            raise ValueError("Retirada inválida")
        antes = self.saldo
        self.saldo -= quantidade
        evento = {"antes": antes, "depois": self.saldo}
        erros = []
        for observador in tuple(self._observadores):
            try:
                observador(dict(evento))
            except Exception as erro:
                erros.append(type(erro).__name__)
        return erros

def falhar(evento):
    raise RuntimeError("Tela indisponível")

eventos = []
e = EstoqueObservavel(8)
e.assinar(falhar)
e.assinar(eventos.append)
print(e.retirar(3))
print(e.saldo, len(eventos))
