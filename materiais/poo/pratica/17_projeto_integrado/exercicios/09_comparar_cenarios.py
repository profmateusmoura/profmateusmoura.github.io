# Comparar cenários — Projeto integrado: reposição e contratos
#
# Enunciado
# Use as definições dos exemplos desta pasta. Analise os trechos abaixo em execuções independentes.
# Preveja as saídas e desenhe os objetos em cada caso. Depois execute e explique a diferença.
#
# Cenário A
# a, b = Estoque("Centro", 8), Estoque("Norte", 2)
# try:
#     transferir(a, b, 9)
# except ValueError as erro:
#     print(erro)
# print(a.saldo, b.saldo)
#
# Cenário B
# a, b = Estoque("Centro", 8), Estoque("Norte", 2)
# antes = a.saldo + b.saldo
# transferir(a, b, 8)
# print(a.saldo, b.saldo)
# print(a.saldo + b.saldo == antes)
#
# Critérios
# Compare com os cabeçalhos dos exemplos 02 e 03. A entrega deve explicar a causa da diferença, com referência ao contrato e ao estado.
