# Teste de mesa — Polimorfismo e contratos
#
# Enunciado
# Sem executar, percorra o programa e registre: nomes, objetos, campos, chamadas, valores retornados e saída.
# Use setas para referências; marque cada alteração. Depois execute e compare com o exemplo 01.
#
# Programa para analisar
# class FreteFixo:
#     """Calcula um frete fixo didático em centavos."""
#
#     def calcular_centavos(self):
#         """Retorna 500 centavos."""
#         return 500
#
#
# class RetiradaNaLoja:
#     """Atende ao mesmo contrato sem custo de frete."""
#
#     def calcular_centavos(self):
#         """Retorna zero centavos."""
#         return 0
#
#
# class Orcamento:
#     """Recebe uma estratégia de frete em vez de escolher seu tipo."""
#
#     def __init__(self, subtotal, frete):
#         """Recebe subtotal válido em centavos e estratégia compatível."""
#         self.subtotal = subtotal
#         self.frete = frete
#
#     def total(self):
#         """Soma subtotal e frete na mesma unidade."""
#         return self.subtotal + self.frete.calcular_centavos()
#
# print(Orcamento(2000, FreteFixo()).total())
#
# Critérios
# Mostre estados intermediários, não apenas a saída final.
# Justifique quais instruções alteram estado e quais apenas consultam.
