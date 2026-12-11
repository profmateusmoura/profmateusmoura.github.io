# Estado, responsabilidade e abstração — entrada invalida
# Objetivo: Reconhecer estado, comportamento e responsabilidade antes de escrever classes.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# 0 recusado 4
# -1 recusado 4
# True recusado 4

def retirar(produto, quantidade):
    """Retira um inteiro positivo se houver saldo; falhas preservam o registro."""
    if type(quantidade) is not int or quantidade <= 0:
        raise ValueError("Quantidade deve ser um inteiro positivo")
    if quantidade > produto["estoque"]:
        raise ValueError("Saldo insuficiente")
    produto["estoque"] -= quantidade

p = {"nome": "Creme", "estoque": 4}
for q in (0, -1, True):
    try:
        retirar(p, q)
    except ValueError:
        print(q, "recusado", p["estoque"])
