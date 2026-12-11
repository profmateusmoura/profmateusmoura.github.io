# F29 — Somar os dígitos de uma etiqueta · Um dígito
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Código inteiro entre 0 e 999999.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "7"
# Saída esperada dos prints (sem as perguntas de input):
# Código: 7
# Soma: 7
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

texto_codigo = input('Codigo: ')
codigo = int(texto_codigo)
restante = codigo
soma = 0
while (restante > 0):
    digito = (restante % 10)
    soma = (soma + digito)
    restante = (restante // 10)
print('Código:', codigo)
print('Soma:', soma)
