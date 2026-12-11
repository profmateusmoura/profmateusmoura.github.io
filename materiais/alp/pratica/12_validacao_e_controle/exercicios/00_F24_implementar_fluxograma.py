# F24 — Um menu que permanece aberto
#
# Enunciado
# Com saldo inicial 8, repita um menu: opção 1 consulta o saldo, opção 0 encerra, qualquer outra opção informa Opção inválida. A opção é texto. Não confunda escolher uma alternativa com repetir o atendimento.
#
# Domínio e regras
# Sequência de opções textuais terminada por 0; até 10 opções na demonstração.
#
# Antes do Python
# Resolva a ficha F24 do Caderno de Fluxogramas: identifique entradas, saídas, regras e desenhe a solução.
# Faça o teste de mesa de dois cenários; depois implemente abaixo.
#
# Casos de conferência
# Erro, consulta e saída: entradas {"opcao": ["x", "1", "0"]}; saídas Opção inválida / Saldo: 8 / Atendimento encerrado
# Sair imediatamente: entradas {"opcao": ["0"]}; saídas Atendimento encerrado
# Duas consultas: entradas {"opcao": ["1", "1", "0"]}; saídas Saldo: 8 / Saldo: 8 / Atendimento encerrado
#
# Pensamento computacional
# Decomposição: uma estrutura mantém o menu; outra seleciona a ação. São responsabilidades diferentes.
#
# Entrega
# Programa independente, fluxograma revisado e justificativa da primeira divergência encontrada.
# Os exemplos deste assunto oferecem apoio; este arquivo não contém solução.
