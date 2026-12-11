# F12 — Investigar a regra de frete · Abaixo do limite
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Subtotal inteiro não negativo; retirada recebe o texto sim ou nao, em minúsculas.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "9999"
# "nao"
# Saída esperada dos prints (sem as perguntas de input):
# Frete grátis: False
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

texto_subtotal = input('Subtotal: ')
subtotal = int(texto_subtotal)
retirada = input('Retirada: ')
gratis = ((subtotal >= 10000) or (retirada == 'sim'))
print('Frete grátis:', gratis)
