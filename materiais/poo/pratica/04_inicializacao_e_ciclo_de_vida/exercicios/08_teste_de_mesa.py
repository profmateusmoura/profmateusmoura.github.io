# Teste de mesa — Inicialização e ciclo de vida
#
# Enunciado
# Sem executar, percorra o programa e registre: nomes, objetos, campos, chamadas, valores retornados e saída.
# Use setas para referências; marque cada alteração. Depois execute e compare com o exemplo 01.
#
# Programa para analisar
# from io import StringIO
#
#
# class Produto:
#     """Nasce com um nome preenchido e saldo inteiro não negativo."""
#     def __init__(self, nome, saldo=0):
#         if not isinstance(nome, str) or not nome.strip():
#             raise ValueError("Nome inválido")
#         if type(saldo) is not int or saldo < 0:
#             raise ValueError("Saldo inválido")
#         self.nome = nome.strip()
#         self.saldo = saldo
#
# p = Produto(" Creme ", 4)
# print(p.nome, p.saldo)
#
# Critérios
# Mostre estados intermediários, não apenas a saída final.
# Justifique quais instruções alteram estado e quais apenas consultam.
