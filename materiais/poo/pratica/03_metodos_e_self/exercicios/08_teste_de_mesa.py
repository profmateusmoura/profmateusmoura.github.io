# Teste de mesa — Métodos, self e formas de chamada
#
# Enunciado
# Sem executar, percorra o programa e registre: nomes, objetos, campos, chamadas, valores retornados e saída.
# Use setas para referências; marque cada alteração. Depois execute e compare com o exemplo 01.
#
# Programa para analisar
# class Estoque:
#     """Agrupa um saldo e operações didáticas; use quantidades positivas."""
#
#     def __init__(self, saldo):
#         """Recebe o saldo inicial não negativo."""
#         self.saldo = saldo
#
#     def repor(self, quantidade):
#         """Acrescenta a quantidade positiva ao saldo."""
#         self.saldo += quantidade
#
#     def disponivel(self, quantidade):
#         """Consulta se há saldo, sem modificar o objeto."""
#         return self.saldo >= quantidade
#
# estoque = Estoque(4)
# print(estoque.disponivel(5))
# print(estoque.saldo)
#
# Critérios
# Mostre estados intermediários, não apenas a saída final.
# Justifique quais instruções alteram estado e quais apenas consultam.
