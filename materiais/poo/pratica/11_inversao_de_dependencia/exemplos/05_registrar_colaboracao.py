# Acoplamento e inversão de dependência — registrar colaboracao
# Objetivo: Separar regras dos detalhes, injetar colaboradores e testar sem infraestrutura.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# 1050 1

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

class Espiao:
    def __init__(self):
        self.chamadas = 0
    def calcular_centavos(self):
        self.chamadas += 1
        return 50

f = Espiao()
print(Orcamento(1000, f).total(), f.chamadas)
