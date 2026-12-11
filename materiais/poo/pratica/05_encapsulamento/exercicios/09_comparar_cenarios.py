# Comparar cenários — Encapsulamento, invariantes e propriedades
#
# Enunciado
# Use as definições dos exemplos desta pasta. Analise os trechos abaixo em execuções independentes.
# Preveja as saídas e desenhe os objetos em cada caso. Depois execute e explique a diferença.
#
# Cenário A
# e = Estoque(4)
# try:
#     e.retirar(5)
# except ValueError as erro:
#     print(erro)
# print(e.consultar())
#
# Cenário B
# e = Estoque(4)
# try:
#     e.retirar(True)
# except ValueError as erro:
#     print(erro)
# print(e.consultar())
#
# Critérios
# Compare com os cabeçalhos dos exemplos 02 e 03. A entrega deve explicar a causa da diferença, com referência ao contrato e ao estado.
