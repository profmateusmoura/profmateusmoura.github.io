# F31 — Atendimento com várias retiradas · Aceita, recusa, encerra
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Opções textuais terminadas por 0; quantidades inteiras. A conversão numérica tem entrada válida; acrescente tratamento de texto malformado como extensão.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "1"
# "3"
# "1"
# "9"
# "0"
# Saída esperada dos prints (sem as perguntas de input):
# Retirada realizada
# Saldo: 5
# Retirada recusada
# Saldo: 5
# Encerrando
# Saldo final: 5
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

def pode_retirar(saldo, quantidade):
    """Devolve um resultado; não lê nem imprime."""
    return ((quantidade > 0) and (quantidade <= saldo))


saldo = 8
opcao = ''
while (opcao != '0'):
    opcao = input('Opcao: ')
    if (opcao == '1'):
        texto_quantidade = input('Quantidade: ')
        quantidade = int(texto_quantidade)
        if pode_retirar(saldo, quantidade):
            saldo = (saldo - quantidade)
            print('Retirada realizada')
        else:
            print('Retirada recusada')
        print('Saldo:', saldo)
    else:
        if (opcao == '0'):
            print('Encerrando')
        else:
            print('Opção inválida')
print('Saldo final:', saldo)
