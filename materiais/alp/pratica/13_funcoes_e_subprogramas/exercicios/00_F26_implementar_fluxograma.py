# F26 — Uma função responde à regra de retirada
#
# Enunciado
# Defina pode_retirar(saldo, quantidade), retornando bool conforme F11. A função não modifica saldo e não imprime. Faça duas chamadas por execução: a quantidade solicitada e outra uma unidade acima do saldo.
#
# Domínio e regras
# Saldo inteiro não negativo; quantidade inteira.
#
# Antes do Python
# Resolva a ficha F26 do Caderno de Fluxogramas: identifique entradas, saídas, regras e desenhe a solução.
# Faça o teste de mesa de dois cenários; depois implemente abaixo.
#
# Casos de conferência
# Solicitação aceita: entradas {"saldo": [8], "quantidade": [3]}; saídas Solicitada: True / Acima do saldo: False / Saldo: 8
# Solicitação zero: entradas {"saldo": [8], "quantidade": [0]}; saídas Solicitada: False / Acima do saldo: False / Saldo: 8
# Saldo zerado: entradas {"saldo": [0], "quantidade": [1]}; saídas Solicitada: False / Acima do saldo: False / Saldo: 0
#
# Pensamento computacional
# Abstração de contrato: o chamador conhece entradas e resposta, sem duplicar a expressão em vários lugares.
#
# Entrega
# Programa independente, fluxograma revisado e justificativa da primeira divergência encontrada.
# Os exemplos deste assunto oferecem apoio; este arquivo não contém solução.
