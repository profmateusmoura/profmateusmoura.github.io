# F31 — Atendimento com várias retiradas
#
# Enunciado
# Inicie saldo em 8. Repita opções: 1 pede uma quantidade e tenta retirar; 0 encerra; outra opção informa erro. Use pode_retirar como função e preserve saldo após recusa. Exiba saldo após cada tentativa e ao encerrar.
#
# Domínio e regras
# Opções textuais terminadas por 0; quantidades inteiras. A conversão numérica tem entrada válida; acrescente tratamento de texto malformado como extensão.
#
# Antes do Python
# Resolva a ficha F31 do Caderno de Fluxogramas: identifique entradas, saídas, regras e desenhe a solução.
# Faça o teste de mesa de dois cenários; depois implemente abaixo.
#
# Casos de conferência
# Aceita, recusa, encerra: entradas {"opcao": ["1", "1", "0"], "quantidade": [3, 9]}; saídas Retirada realizada / Saldo: 5 / Retirada recusada / Saldo: 5 / Encerrando / Saldo final: 5
# Sair sem retirar: entradas {"opcao": ["0"], "quantidade": []}; saídas Encerrando / Saldo final: 8
# Retirada total: entradas {"opcao": ["1", "0"], "quantidade": [8]}; saídas Retirada realizada / Saldo: 0 / Encerrando / Saldo final: 0
#
# Pensamento computacional
# Integrar: separar repetição do atendimento, decisão da opção, regra da retirada e mudança de estado.
#
# Entrega
# Programa independente, fluxograma revisado e justificativa da primeira divergência encontrada.
# Os exemplos deste assunto oferecem apoio; este arquivo não contém solução.
