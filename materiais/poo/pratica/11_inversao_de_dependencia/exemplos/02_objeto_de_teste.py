# Acoplamento e inversão de dependência — objeto de teste
# Objetivo: Separar regras dos detalhes, injetar colaboradores e testar sem infraestrutura.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# Regra testada sem infraestrutura

from typing import Protocol


class CalculadoraFrete(Protocol):
    def calcular_centavos(self) -> int: ...


class Orcamento:
    """Regra depende somente da capacidade de calcular frete."""
    def __init__(self, subtotal: int, frete: CalculadoraFrete):
        if type(subtotal) is not int or subtotal < 0:
            raise ValueError("Subtotal inválido")
        self.subtotal = subtotal
        self.frete = frete

    def total(self):
        valor = self.frete.calcular_centavos()
        if type(valor) is not int or valor < 0:
            raise ValueError("Frete inválido")
        return self.subtotal + valor


class FreteFixo:
    def calcular_centavos(self):
        return 500

class FreteDeTeste:
    def calcular_centavos(self):
        return 123

assert Orcamento(2000, FreteDeTeste()).total() == 2123
print("Regra testada sem infraestrutura")
