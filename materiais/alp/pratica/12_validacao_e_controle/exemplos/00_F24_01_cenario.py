# F24 — Um menu que permanece aberto · Erro, consulta e saída
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Sequência de opções textuais terminada por 0; até 10 opções na demonstração.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "x"
# "1"
# "0"
# Saída esperada dos prints (sem as perguntas de input):
# Opção inválida
# Saldo: 8
# Atendimento encerrado
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

saldo = 8
opcao = ''
while (opcao != '0'):
    opcao = input('Opcao: ')
    if (opcao == '1'):
        print('Saldo:', saldo)
    else:
        if (opcao == '0'):
            print('Atendimento encerrado')
        else:
            print('Opção inválida')
