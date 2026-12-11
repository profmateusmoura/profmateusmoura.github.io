# F22 — O maior lote observado · Recorde no meio
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Número de lotes entre 1 e 8; quantidades inteiras não negativas.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "3"
# "2"
# "8"
# "5"
# Saída esperada dos prints (sem as perguntas de input):
# Maior: 8
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

texto_lotes = input('Lotes: ')
lotes = int(texto_lotes)
maior = 0
for indice in range(0, lotes):
    texto_quantidade = input('Quantidade: ')
    quantidade = int(texto_quantidade)
    if (quantidade > maior):
        maior = quantidade
print('Maior:', maior)
