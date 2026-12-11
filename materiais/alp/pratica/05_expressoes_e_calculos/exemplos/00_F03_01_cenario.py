# F03 — Planejar o subtotal · Três unidades
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Preço inteiro não negativo em centavos; quantidade inteira positiva. A validação dessas precondições não faz parte deste primeiro roteiro.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "1200"
# "3"
# Saída esperada dos prints (sem as perguntas de input):
# Subtotal: 3600
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

texto_preco = input('Preco: ')
preco = int(texto_preco)
texto_quantidade = input('Quantidade: ')
quantidade = int(texto_quantidade)
subtotal = (preco * quantidade)
print('Subtotal:', subtotal)
