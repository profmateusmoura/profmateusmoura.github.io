# F10 — Do lote às caixas · Dezessete em caixas de cinco
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Unidades inteiras não negativas e capacidade inteira positiva.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "17"
# "5"
# Saída esperada dos prints (sem as perguntas de input):
# Caixas: 3
# Sobras: 2
# Reconstruído: 17
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

texto_unidades = input('Unidades: ')
unidades = int(texto_unidades)
texto_capacidade = input('Capacidade: ')
capacidade = int(texto_capacidade)
caixas = (unidades // capacidade)
sobras = (unidades % capacidade)
reconstruido = ((caixas * capacidade) + sobras)
print('Caixas:', caixas)
print('Sobras:', sobras)
print('Reconstruído:', reconstruido)
