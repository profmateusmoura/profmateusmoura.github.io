# F17 — Etiquetas com while · Três etiquetas
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Limite inteiro entre 0 e 20 para a demonstração.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "3"
# Saída esperada dos prints (sem as perguntas de input):
# Etiqueta: 1
# Etiqueta: 2
# Etiqueta: 3
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

texto_limite = input('Limite: ')
limite = int(texto_limite)
etiqueta = 1
while (etiqueta <= limite):
    print('Etiqueta:', etiqueta)
    etiqueta = (etiqueta + 1)
