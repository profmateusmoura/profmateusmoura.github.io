# Factory: decidir como criar — identidades
# Objetivo: Distinguir fábrica simples, construtor alternativo e Factory Method.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# True False

from abc import ABC, abstractmethod


class FreteFixo:
    def __init__(self, valor):
        if type(valor) is not int or valor < 0:
            raise ValueError("Frete inválido")
        self.valor = valor
    def calcular_centavos(self):
        return self.valor


class Retirada:
    def calcular_centavos(self):
        return 0


def criar_frete(opcao, valor=500):
    """Fábrica simples; opções desconhecidas são recusadas."""
    if opcao == "fixo":
        return FreteFixo(valor)
    if opcao == "retirada":
        return Retirada()
    raise ValueError("Opção desconhecida")


class Cotador(ABC):
    @abstractmethod
    def criar_frete(self):
        raise NotImplementedError
    def cotar(self, subtotal):
        return subtotal + self.criar_frete().calcular_centavos()


class CotadorRetirada(Cotador):
    def criar_frete(self):
        return Retirada()

a, b = criar_frete("fixo"), criar_frete("fixo")
assert a is not b
print(a.calcular_centavos() == b.calcular_centavos(), a is b)
