# F08 — Uma quantidade digitada · Espaços externos
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Texto que representa inteiro não negativo. Textos malformados serão tratados no caderno de validação.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# " 12 "
# Saída esperada dos prints (sem as perguntas de input):
# Quantidade: 12
# Tipo: int
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

texto = input('Texto: ')
quantidade = int(texto)
print('Quantidade:', quantidade)
print('Tipo:', type(quantidade).__name__)
