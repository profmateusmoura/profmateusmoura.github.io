# Métodos, self e formas de chamada — metodos de classe
# Objetivo: Associar operações ao objeto e distinguir retorno de alteração de estado.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# 0 True
# False

class Estoque:
    """Agrupa um saldo e operações didáticas; use quantidades positivas."""

    def __init__(self, saldo):
        """Recebe o saldo inicial não negativo."""
        self.saldo = saldo

    def repor(self, quantidade):
        """Acrescenta a quantidade positiva ao saldo."""
        self.saldo += quantidade

    def disponivel(self, quantidade):
        """Consulta se há saldo, sem modificar o objeto."""
        return self.saldo >= quantidade

class Posicao:
    def __init__(self, saldo):
        self.saldo = saldo

    @classmethod
    def vazia(cls):
        return cls(0)

    @staticmethod
    def quantidade_positiva(q):
        return type(q) is int and q > 0

e = Posicao.vazia()
print(e.saldo, isinstance(e, Posicao))
print(Posicao.quantidade_positiva(True))
