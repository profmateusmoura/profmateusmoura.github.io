# F13 — Retirar sem tornar o saldo negativo
#
# Enunciado
# Receba saldo e quantidade. Se a quantidade for positiva e couber no saldo, efetue a retirada e exiba o saldo restante. Caso contrário, exiba Retirada recusada e mantenha o saldo. Exiba o saldo final em ambos os caminhos.
#
# Domínio e regras
# Saldo inteiro não negativo; quantidade inteira. Retirada total é permitida.
#
# Antes do Python
# Resolva a ficha F13 do Caderno de Fluxogramas: identifique entradas, saídas, regras e desenhe a solução.
# Faça o teste de mesa de dois cenários; depois implemente abaixo.
#
# Casos de conferência
# Retirada comum: entradas {"saldo": [8], "quantidade": [3]}; saídas Retirada realizada / Saldo final: 5
# Retirada total: entradas {"saldo": [8], "quantidade": [8]}; saídas Retirada realizada / Saldo final: 0
# Recusa: entradas {"saldo": [8], "quantidade": [9]}; saídas Retirada recusada / Saldo final: 8
#
# Pensamento computacional
# Refinamento: a condição de F11 passa a escolher entre atualizar e preservar estado.
#
# Entrega
# Programa independente, fluxograma revisado e justificativa da primeira divergência encontrada.
# Os exemplos deste assunto oferecem apoio; este arquivo não contém solução.
