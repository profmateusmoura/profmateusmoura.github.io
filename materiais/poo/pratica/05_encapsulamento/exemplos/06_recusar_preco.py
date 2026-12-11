# Encapsulamento, invariantes e propriedades — recusar preco
# Objetivo: Manter regras verdadeiras durante toda a vida de um objeto.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# Preço inválido
# 2490

class Estoque:
    """Mantém saldo inteiro não negativo por meio da interface pública."""

    def __init__(self, saldo):
        """Recusa estados iniciais inválidos."""
        if type(saldo) is not int or saldo < 0:
            raise ValueError("Saldo inválido")
        self._saldo = saldo

    def consultar(self):
        """Devolve o saldo sem alterá-lo."""
        return self._saldo

    def retirar(self, quantidade):
        """Recusa entradas inválidas antes de qualquer alteração."""
        if type(quantidade) is not int or quantidade <= 0:
            raise ValueError("Quantidade inválida")
        if quantidade > self._saldo:
            raise ValueError("Saldo insuficiente")
        self._saldo -= quantidade


class Produto:
    """Guarda preço em centavos inteiros não negativos."""

    def __init__(self, preco_centavos):
        """Usa a propriedade para validar o estado inicial."""
        self.preco_centavos = preco_centavos

    @property
    def preco_centavos(self):
        """Devolve o preço armazenado."""
        return self._preco_centavos

    @preco_centavos.setter
    def preco_centavos(self, valor):
        """Valida antes de substituir o preço."""
        if type(valor) is not int or valor < 0:
            raise ValueError("Preço inválido")
        self._preco_centavos = valor

p = Produto(2490)
try:
    p.preco_centavos = -1
except ValueError as erro:
    print(erro)
print(p.preco_centavos)
