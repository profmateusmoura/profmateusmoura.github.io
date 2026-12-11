# Composição de objetos — teste captura
# Objetivo: Construir uma colaboração entre objetos sem recorrer imediatamente à herança.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# Preço capturado: OK

class Produto:
    """Representa um preço de catálogo didático."""

    def __init__(self, nome, preco_centavos):
        """Recebe nome e preço inteiro não negativo."""
        if type(preco_centavos) is not int or preco_centavos < 0:
            raise ValueError("Preço inválido")
        self.nome = nome
        self.preco_centavos = preco_centavos


class LinhaPedido:
    """Usa um produto e preserva o preço aplicado na criação."""

    def __init__(self, produto, quantidade):
        """Recebe produto válido e quantidade inteira positiva."""
        if type(quantidade) is not int or quantidade <= 0:
            raise ValueError("Quantidade inválida")
        self.produto = produto
        self.quantidade = quantidade
        self.preco_aplicado = produto.preco_centavos

    def subtotal(self):
        """Calcula usando a fotografia do preço."""
        return self.quantidade * self.preco_aplicado

p = Produto("Creme", 1000)
item = LinhaPedido(p, 2)
p.preco_centavos = 1500
assert item.subtotal() == 2000
print("Preço capturado: OK")
