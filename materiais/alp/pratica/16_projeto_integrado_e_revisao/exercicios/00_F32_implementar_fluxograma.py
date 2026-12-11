# F32 — Fechar a compra e conferir a regra
#
# Enunciado
# Leia quantos itens há na compra e acumule os subtotais usando uma função. Compra vazia não paga frete. Para compra não vazia, subtotal de pelo menos 10000 tem frete zero; abaixo disso, frete 500. Exiba subtotal, frete e total. Planeje cenários nas fronteiras.
#
# Domínio e regras
# Número de itens entre 0 e 6; preços inteiros não negativos e quantidades positivas.
#
# Antes do Python
# Resolva a ficha F32 do Caderno de Fluxogramas: identifique entradas, saídas, regras e desenhe a solução.
# Faça o teste de mesa de dois cenários; depois implemente abaixo.
#
# Casos de conferência
# No limite grátis: entradas {"itens": [2], "preco": [2000, 3000], "quantidade": [2, 2]}; saídas Subtotal: 10000 / Frete: 0 / Total: 10000
# Abaixo do limite: entradas {"itens": [1], "preco": [1200], "quantidade": [3]}; saídas Subtotal: 3600 / Frete: 500 / Total: 4100
# Compra vazia: entradas {"itens": [0], "preco": [], "quantidade": []}; saídas Subtotal: 0 / Frete: 0 / Total: 0
#
# Pensamento computacional
# Verificar o modelo completo: casos comuns, vazios e de fronteira precisam produzir resultados coerentes em papel, simulação e Python.
#
# Entrega
# Programa independente, fluxograma revisado e justificativa da primeira divergência encontrada.
# Os exemplos deste assunto oferecem apoio; este arquivo não contém solução.
