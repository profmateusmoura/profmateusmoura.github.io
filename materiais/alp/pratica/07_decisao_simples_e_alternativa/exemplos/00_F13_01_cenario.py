# F13 — Retirar sem tornar o saldo negativo · Retirada comum
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Saldo inteiro não negativo; quantidade inteira. Retirada total é permitida.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "8"
# "3"
# Saída esperada dos prints (sem as perguntas de input):
# Retirada realizada
# Saldo final: 5
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

texto_saldo = input('Saldo: ')
saldo = int(texto_saldo)
texto_quantidade = input('Quantidade: ')
quantidade = int(texto_quantidade)
if ((quantidade > 0) and (quantidade <= saldo)):
    saldo = (saldo - quantidade)
    print('Retirada realizada')
else:
    print('Retirada recusada')
print('Saldo final:', saldo)
