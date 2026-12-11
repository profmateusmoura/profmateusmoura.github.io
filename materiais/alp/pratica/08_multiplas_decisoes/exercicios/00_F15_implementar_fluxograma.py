# F15 — Três situações de estoque
#
# Enunciado
# Classifique um saldo: zero significa Sem estoque; de 1 a 4 significa Estoque baixo; 5 ou mais significa Estoque suficiente. Escolha uma única mensagem por execução. Investigue o efeito de testar a faixa geral antes do zero.
#
# Domínio e regras
# Saldo inteiro não negativo.
#
# Antes do Python
# Resolva a ficha F15 do Caderno de Fluxogramas: identifique entradas, saídas, regras e desenhe a solução.
# Faça o teste de mesa de dois cenários; depois implemente abaixo.
#
# Casos de conferência
# Zerado: entradas {"saldo": [0]}; saídas Sem estoque
# Último valor baixo: entradas {"saldo": [4]}; saídas Estoque baixo
# Fronteira suficiente: entradas {"saldo": [5]}; saídas Estoque suficiente
#
# Pensamento computacional
# Decomposição de uma classificação: construir faixas exclusivas e conferir seus limites.
#
# Entrega
# Programa independente, fluxograma revisado e justificativa da primeira divergência encontrada.
# Os exemplos deste assunto oferecem apoio; este arquivo não contém solução.
