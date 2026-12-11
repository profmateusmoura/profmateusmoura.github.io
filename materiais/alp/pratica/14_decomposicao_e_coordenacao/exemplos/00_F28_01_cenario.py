# F28 — Relatório de vários itens · Dois itens
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Número de itens entre 0 e 6; preços inteiros não negativos e quantidades positivas.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "2"
# "1000"
# "2"
# "500"
# "3"
# Saída esperada dos prints (sem as perguntas de input):
# Item: 2000
# Item: 1500
# Total: 3500
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

def subtotal(preco, quantidade):
    """Devolve um resultado; não lê nem imprime."""
    return (preco * quantidade)


texto_itens = input('Itens: ')
itens = int(texto_itens)
total = 0
for indice in range(0, itens):
    texto_preco = input('Preco: ')
    preco = int(texto_preco)
    texto_quantidade = input('Quantidade: ')
    quantidade = int(texto_quantidade)
    parcial = subtotal(preco, quantidade)
    total = (total + parcial)
    print('Item:', parcial)
print('Total:', total)
