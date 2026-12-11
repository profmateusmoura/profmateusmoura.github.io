# Estado, responsabilidade e abstração — referencia ao registro
# Objetivo: Reconhecer estado, comportamento e responsabilidade antes de escrever classes.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# 6 True

def retirar(produto, quantidade):
    """Retira um inteiro positivo se houver saldo; falhas preservam o registro."""
    if type(quantidade) is not int or quantidade <= 0:
        raise ValueError("Quantidade deve ser um inteiro positivo")
    if quantidade > produto["estoque"]:
        raise ValueError("Saldo insuficiente")
    produto["estoque"] -= quantidade

p = {"nome": "Shampoo", "estoque": 8}
outra_ficha = p
retirar(outra_ficha, 2)
print(p["estoque"], outra_ficha is p)
