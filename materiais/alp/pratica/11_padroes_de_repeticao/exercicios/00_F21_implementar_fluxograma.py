# F21 — Um lote terminado por sentinela
#
# Enunciado
# Leia quantidades positivas até receber 0. O zero encerra e não entra no total nem na contagem. Exiba total, quantidade de leituras úteis e média; se não houver leitura útil, informe Nenhum item.
#
# Domínio e regras
# Inteiros não negativos; a sequência deve terminar em 0. Até 12 leituras na demonstração.
#
# Antes do Python
# Resolva a ficha F21 do Caderno de Fluxogramas: identifique entradas, saídas, regras e desenhe a solução.
# Faça o teste de mesa de dois cenários; depois implemente abaixo.
#
# Casos de conferência
# Duas leituras úteis: entradas {"quantidade": [4, 8, 0]}; saídas Total: 12 / Contagem: 2 / Média: 6.0
# Somente sentinela: entradas {"quantidade": [0]}; saídas Total: 0 / Contagem: 0 / Nenhum item
# Uma leitura útil: entradas {"quantidade": [5, 0]}; saídas Total: 5 / Contagem: 1 / Média: 5.0
#
# Pensamento computacional
# Abstração: distinguir dado de controle e dado a acumular. O teste anterior à soma impede incluir a sentinela.
#
# Entrega
# Programa independente, fluxograma revisado e justificativa da primeira divergência encontrada.
# Os exemplos deste assunto oferecem apoio; este arquivo não contém solução.
