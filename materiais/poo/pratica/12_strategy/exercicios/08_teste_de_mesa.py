# Teste de mesa — Strategy: variar uma regra
#
# Enunciado
# Sem executar, percorra o programa e registre: nomes, objetos, campos, chamadas, valores retornados e saída.
# Use setas para referências; marque cada alteração. Depois execute e compare com o exemplo 01.
#
# Programa para analisar
# class FreteFixo:
#     def __init__(self, centavos):
#         if type(centavos) is not int or centavos < 0:
#             raise ValueError("Frete inválido")
#         self.centavos = centavos
#     def calcular_centavos(self):
#         return self.centavos
#
#
# class Retirada:
#     def calcular_centavos(self):
#         return 0
#
#
# class Orcamento:
#     def __init__(self, subtotal, estrategia):
#         if type(subtotal) is not int or subtotal < 0:
#             raise ValueError("Subtotal inválido")
#         self.subtotal = subtotal
#         self.estrategia = estrategia
#     def total(self):
#         frete = self.estrategia.calcular_centavos()
#         if type(frete) is not int or frete < 0:
#             raise ValueError("Frete inválido")
#         return self.subtotal + frete
#
# print(Orcamento(2000, FreteFixo(500)).total())
#
# Critérios
# Mostre estados intermediários, não apenas a saída final.
# Justifique quais instruções alteram estado e quais apenas consultam.
