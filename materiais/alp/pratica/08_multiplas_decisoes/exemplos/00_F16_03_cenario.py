# F16 — Frete por região · Outra região
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Textos comparados exatamente, com a primeira letra maiúscula. Opção desconhecida não recebe tarifa padrão.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "Sul"
# Saída esperada dos prints (sem as perguntas de input):
# Região desconhecida
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

regiao = input('Regiao: ')
if (regiao == 'Centro'):
    print('Frete:', 500)
else:
    if (regiao == 'Norte'):
        print('Frete:', 800)
    else:
        if (regiao == 'Retirada'):
            print('Frete:', 0)
        else:
            print('Região desconhecida')
