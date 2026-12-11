# F11 — Uma retirada seria permitida? · Quantidade zero
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Saldo inteiro não negativo; quantidade inteira, incluindo zero e valores negativos para investigar o contrato.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "8"
# "0"
# Saída esperada dos prints (sem as perguntas de input):
# Permitida: False
# Saldo preservado: 8
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

texto_saldo = input('Saldo: ')
saldo = int(texto_saldo)
texto_quantidade = input('Quantidade: ')
quantidade = int(texto_quantidade)
permitida = ((quantidade > 0) and (quantidade <= saldo))
print('Permitida:', permitida)
print('Saldo preservado:', saldo)
