# Classes e instâncias — atributo de classe
# Objetivo: Criar objetos a partir de uma definição comum e distinguir classe de instância.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# cuidados cosmético cosmético

class Produto:
    """Representa nome e estoque didáticos de um produto."""

    def __init__(self, nome, estoque):
        """Inicializa o estado desta instância."""
        self.nome = nome
        self.estoque = estoque

Produto.categoria = "cosmético"
a, b = Produto("Creme", 2), Produto("Batom", 3)
a.categoria = "cuidados"
print(a.categoria, b.categoria, Produto.categoria)
