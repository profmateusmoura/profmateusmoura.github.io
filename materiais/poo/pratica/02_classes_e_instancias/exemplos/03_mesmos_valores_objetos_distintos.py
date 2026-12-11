# Classes e instâncias — mesmos valores objetos distintos
# Objetivo: Criar objetos a partir de uma definição comum e distinguir classe de instância.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# False

class Produto:
    """Representa nome e estoque didáticos de um produto."""

    def __init__(self, nome, estoque):
        """Inicializa o estado desta instância."""
        self.nome = nome
        self.estoque = estoque

a = Produto("Creme", 2)
b = Produto("Creme", 2)
print(a is b)
