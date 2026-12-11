# Estado, responsabilidade e abstração — retirada recusada
# Objetivo: Reconhecer estado, comportamento e responsabilidade antes de escrever classes.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# Saldo insuficiente
# 2

def retirar(produto, quantidade):
    """Retira um inteiro positivo se houver saldo; falhas preservam o registro."""
    if type(quantidade) is not int or quantidade <= 0:
        raise ValueError("Quantidade deve ser um inteiro positivo")
    if quantidade > produto["estoque"]:
        raise ValueError("Saldo insuficiente")
    produto["estoque"] -= quantidade

produto = {"nome": "Batom", "estoque": 2}
try:
    retirar(produto, 3)
except ValueError as erro:
    print(erro)
print(produto["estoque"])
