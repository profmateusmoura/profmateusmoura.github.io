# Teste de mesa — Estado, responsabilidade e abstração
#
# Enunciado
# Sem executar, percorra o programa e registre: nomes, objetos, campos, chamadas, valores retornados e saída.
# Use setas para referências; marque cada alteração. Depois execute e compare com o exemplo 01.
#
# Programa para analisar
# def retirar(produto, quantidade):
#     """Retira um inteiro positivo se houver saldo; falhas preservam o registro."""
#     if type(quantidade) is not int or quantidade <= 0:
#         raise ValueError("Quantidade deve ser um inteiro positivo")
#     if quantidade > produto["estoque"]:
#         raise ValueError("Saldo insuficiente")
#     produto["estoque"] -= quantidade
#
# produto = {"nome": "Shampoo", "estoque": 8}
# retirar(produto, 3)
# print(produto["estoque"])
#
# Critérios
# Mostre estados intermediários, não apenas a saída final.
# Justifique quais instruções alteram estado e quais apenas consultam.
