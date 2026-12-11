# Comparar cenários — Composição de objetos
#
# Enunciado
# Use as definições dos exemplos desta pasta. Analise os trechos abaixo em execuções independentes.
# Preveja as saídas e desenhe os objetos em cada caso. Depois execute e explique a diferença.
#
# Cenário A
# p = Produto("Shampoo", 1000)
# linha = LinhaPedido(p, 2)
# p.preco_centavos = 1500
# print(linha.subtotal())
#
# Cenário B
# p = Produto("Shampoo", 1000)
# a = LinhaPedido(p, 1)
# p.preco_centavos = 1500
# b = LinhaPedido(p, 1)
# print(a.subtotal(), b.subtotal())
#
# Critérios
# Compare com os cabeçalhos dos exemplos 02 e 03. A entrega deve explicar a causa da diferença, com referência ao contrato e ao estado.
