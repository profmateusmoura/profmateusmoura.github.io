# Teste de mesa — Acoplamento e inversão de dependência
#
# Enunciado
# Sem executar, percorra o programa e registre: nomes, objetos, campos, chamadas, valores retornados e saída.
# Use setas para referências; marque cada alteração. Depois execute e compare com o exemplo 01.
#
# Programa para analisar
# from typing import Protocol
#
#
# class CalculadoraFrete(Protocol):
#     def calcular_centavos(self) -> int: ...
#
#
# class Orcamento:
#     """Regra depende somente da capacidade de calcular frete."""
#     def __init__(self, subtotal: int, frete: CalculadoraFrete):
#         if type(subtotal) is not int or subtotal < 0:
#             raise ValueError("Subtotal inválido")
#         self.subtotal = subtotal
#         self.frete = frete
#
#     def total(self):
#         valor = self.frete.calcular_centavos()
#         if type(valor) is not int or valor < 0:
#             raise ValueError("Frete inválido")
#         return self.subtotal + valor
#
#
# class FreteFixo:
#     def calcular_centavos(self):
#         return 500
#
# frete = FreteFixo()
# orcamento = Orcamento(2000, frete)
# print(orcamento.total())
#
# Critérios
# Mostre estados intermediários, não apenas a saída final.
# Justifique quais instruções alteram estado e quais apenas consultam.
