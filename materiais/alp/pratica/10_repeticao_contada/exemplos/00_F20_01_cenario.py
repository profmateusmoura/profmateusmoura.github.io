# F20 — Conferência em contagem regressiva · Três volumes
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Quantidade inteira entre 0 e 20; range com passo -1.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "3"
# Saída esperada dos prints (sem as perguntas de input):
# Restam: 3
# Restam: 2
# Restam: 1
# Conferência encerrada
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

texto_volumes = input('Volumes: ')
volumes = int(texto_volumes)
for restantes in range(volumes, 0, -1):
    print('Restam:', restantes)
print('Conferência encerrada')
