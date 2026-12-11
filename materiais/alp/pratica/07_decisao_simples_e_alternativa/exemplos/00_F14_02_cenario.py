# F14 — Separar lotes pares e ímpares · Ímpar
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Quantidade inteira não negativa, incluindo zero.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "7"
# Saída esperada dos prints (sem as perguntas de input):
# Ímpar
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

texto_quantidade = input('Quantidade: ')
quantidade = int(texto_quantidade)
if ((quantidade % 2) == 0):
    print('Par')
else:
    print('Ímpar')
