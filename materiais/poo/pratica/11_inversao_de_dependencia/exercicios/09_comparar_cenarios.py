# Comparar cenários — Acoplamento e inversão de dependência
#
# Enunciado
# Use as definições dos exemplos desta pasta. Analise os trechos abaixo em execuções independentes.
# Preveja as saídas e desenhe os objetos em cada caso. Depois execute e explique a diferença.
#
# Cenário A
# class FreteDeTeste:
#     def calcular_centavos(self):
#         return 123
#
# assert Orcamento(2000, FreteDeTeste()).total() == 2123
# print("Regra testada sem infraestrutura")
#
# Cenário B
# class Retirada:
#     def calcular_centavos(self):
#         return 0
#
# print(Orcamento(2000, Retirada()).total())
#
# Critérios
# Compare com os cabeçalhos dos exemplos 02 e 03. A entrega deve explicar a causa da diferença, com referência ao contrato e ao estado.
