# Comparar cenários — Observer: acompanhar acontecimentos
#
# Enunciado
# Use as definições dos exemplos desta pasta. Analise os trechos abaixo em execuções independentes.
# Preveja as saídas e desenhe os objetos em cada caso. Depois execute e explique a diferença.
#
# Cenário A
# eventos = []
# e = EstoqueObservavel(8)
# e.assinar(eventos.append)
# e.retirar(1)
# e.cancelar(eventos.append)
# e.retirar(1)
# print(len(eventos), e.saldo)
#
# Cenário B
# eventos = []
# e = EstoqueObservavel(8)
# e.assinar(eventos.append)
# e.assinar(eventos.append)
# e.retirar(1)
# print(len(eventos))
#
# Critérios
# Compare com os cabeçalhos dos exemplos 02 e 03. A entrega deve explicar a causa da diferença, com referência ao contrato e ao estado.
