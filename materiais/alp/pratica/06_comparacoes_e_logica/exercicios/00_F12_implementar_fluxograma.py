# F12 — Investigar a regra de frete
#
# Enunciado
# Uma compra tem direito a frete grátis quando o subtotal é pelo menos 10000 centavos ou quando a retirada ocorre na loja. Calcule e exiba a elegibilidade, sem calcular total nem escolher mensagens por if.
#
# Domínio e regras
# Subtotal inteiro não negativo; retirada recebe o texto sim ou nao, em minúsculas.
#
# Antes do Python
# Resolva a ficha F12 do Caderno de Fluxogramas: identifique entradas, saídas, regras e desenhe a solução.
# Faça o teste de mesa de dois cenários; depois implemente abaixo.
#
# Casos de conferência
# Abaixo do limite: entradas {"subtotal": [9999], "retirada": ["nao"]}; saídas Frete grátis: False
# No limite: entradas {"subtotal": [10000], "retirada": ["nao"]}; saídas Frete grátis: True
# Retirada na loja: entradas {"subtotal": [2000], "retirada": ["sim"]}; saídas Frete grátis: True
#
# Pensamento computacional
# Generalização: a regra combina alternativas; teste cada motivo isoladamente e o caso em que nenhum vale.
#
# Entrega
# Programa independente, fluxograma revisado e justificativa da primeira divergência encontrada.
# Os exemplos deste assunto oferecem apoio; este arquivo não contém solução.
