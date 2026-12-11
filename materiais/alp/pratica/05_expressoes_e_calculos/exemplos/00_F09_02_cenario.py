# F09 — O troco da compra · Pagamento exato
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Preço não negativo, quantidade positiva e pago >= preço × quantidade, todos inteiros.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "1200"
# "3"
# "3600"
# Saída esperada dos prints (sem as perguntas de input):
# Subtotal: 3600
# Troco: 0
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

texto_preco = input('Preco: ')
preco = int(texto_preco)
texto_quantidade = input('Quantidade: ')
quantidade = int(texto_quantidade)
texto_pago = input('Pago: ')
pago = int(texto_pago)
subtotal = (preco * quantidade)
troco = (pago - subtotal)
print('Subtotal:', subtotal)
print('Troco:', troco)
