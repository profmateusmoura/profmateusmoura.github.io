# F23 — Insistir até receber um inteiro positivo
#
# Enunciado
# Leia uma quantidade como texto e repita até receber inteiro maior que zero. Texto malformado deve produzir Digite um inteiro; inteiro não positivo deve produzir Use valor positivo. Somente a entrada aceita é exibida como quantidade final.
#
# Domínio e regras
# Sequência de textos terminada por um inteiro positivo; até 10 tentativas na demonstração.
#
# Antes do Python
# Resolva a ficha F23 do Caderno de Fluxogramas: identifique entradas, saídas, regras e desenhe a solução.
# Faça o teste de mesa de dois cenários; depois implemente abaixo.
#
# Casos de conferência
# Texto, zero e acerto: entradas {"texto": ["abc", "0", "3"]}; saídas Digite um inteiro / Use valor positivo / Quantidade: 3
# Acerto na primeira: entradas {"texto": ["2"]}; saídas Quantidade: 2
# Negativo e acerto: entradas {"texto": ["-1", "4"]}; saídas Use valor positivo / Quantidade: 4
#
# Pensamento computacional
# Refinamento: a precondição de F08 passa a ser verificada por um algoritmo com novas tentativas e causas distintas de recusa.
#
# Entrega
# Programa independente, fluxograma revisado e justificativa da primeira divergência encontrada.
# Os exemplos deste assunto oferecem apoio; este arquivo não contém solução.
