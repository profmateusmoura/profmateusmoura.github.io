# F15 — Três situações de estoque · Fronteira suficiente
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Saldo inteiro não negativo.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "5"
# Saída esperada dos prints (sem as perguntas de input):
# Estoque suficiente
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

texto_saldo = input('Saldo: ')
saldo = int(texto_saldo)
if (saldo == 0):
    print('Sem estoque')
else:
    if (saldo < 5):
        print('Estoque baixo')
    else:
        print('Estoque suficiente')
