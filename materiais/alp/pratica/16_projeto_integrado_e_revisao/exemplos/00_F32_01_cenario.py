# F32 — Fechar a compra e conferir a regra · No limite grátis
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Número de itens entre 0 e 6; preços inteiros não negativos e quantidades positivas.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "2"
# "2000"
# "2"
# "3000"
# "2"
# Saída esperada dos prints (sem as perguntas de input):
# Subtotal: 10000
# Frete: 0
# Total: 10000
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

def subtotal(preco, quantidade):
    """Devolve um resultado; não lê nem imprime."""
    return (preco * quantidade)


texto_itens = input('Itens: ')
itens = int(texto_itens)
subtotal_compra = 0
for indice in range(0, itens):
    texto_preco = input('Preco: ')
    preco = int(texto_preco)
    texto_quantidade = input('Quantidade: ')
    quantidade = int(texto_quantidade)
    parcial = subtotal(preco, quantidade)
    subtotal_compra = (subtotal_compra + parcial)
if (itens == 0):
    frete = 0
else:
    if (subtotal_compra >= 10000):
        frete = 0
    else:
        frete = 500
total = (subtotal_compra + frete)
print('Subtotal:', subtotal_compra)
print('Frete:', frete)
print('Total:', total)
