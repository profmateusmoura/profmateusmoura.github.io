# F30 — Agrupar dois lotes por uma medida comum · Coprimos
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Dois inteiros positivos até 999. Exibir o MDC ao terminar.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "7"
# "5"
# Saída esperada dos prints (sem as perguntas de input):
# Estado: 5 2
# Estado: 2 1
# Estado: 1 0
# MDC: 1
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

texto_a = input('A: ')
a = int(texto_a)
texto_b = input('B: ')
b = int(texto_b)
while (b != 0):
    resto = (a % b)
    a = b
    b = resto
    print('Estado:', a, b)
print('MDC:', a)
