# F21 — Um lote terminado por sentinela · Duas leituras úteis
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Inteiros não negativos; a sequência deve terminar em 0. Até 12 leituras na demonstração.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "4"
# "8"
# "0"
# Saída esperada dos prints (sem as perguntas de input):
# Total: 12
# Contagem: 2
# Média: 6.0
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

total = 0
contagem = 0
texto_quantidade = input('Quantidade: ')
quantidade = int(texto_quantidade)
while (quantidade != 0):
    total = (total + quantidade)
    contagem = (contagem + 1)
    texto_quantidade = input('Quantidade: ')
    quantidade = int(texto_quantidade)
print('Total:', total)
print('Contagem:', contagem)
if (contagem > 0):
    media = (total / contagem)
    print('Média:', media)
else:
    print('Nenhum item')
