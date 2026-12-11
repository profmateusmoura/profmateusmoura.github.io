# F27 — Coordenar uma cotação · Compra com frete
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Preço e frete inteiros não negativos; quantidade inteira positiva.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "1200"
# "3"
# "500"
# Saída esperada dos prints (sem as perguntas de input):
# Total: 4100
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

def subtotal(preco, quantidade):
    """Devolve um resultado; não lê nem imprime."""
    return (preco * quantidade)


def total_com_frete(subtotal, frete):
    """Devolve um resultado; não lê nem imprime."""
    return (subtotal + frete)


def mensagem(total):
    """Devolve um resultado; não lê nem imprime."""
    return ('Total: ' + str(total))


texto_preco = input('Preco: ')
preco = int(texto_preco)
texto_quantidade = input('Quantidade: ')
quantidade = int(texto_quantidade)
texto_frete = input('Frete: ')
frete = int(texto_frete)
parcial = subtotal(preco, quantidade)
total = total_com_frete(parcial, frete)
texto = mensagem(total)
print(texto)
