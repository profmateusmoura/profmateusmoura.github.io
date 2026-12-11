# Métodos, self e formas de chamada — sequencia
# Objetivo: Associar operações ao objeto e distinguir retorno de alteração de estado.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# False
# True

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

estoque = Estoque(1)
print(estoque.disponivel(2))
estoque.repor(1)
print(estoque.disponivel(2))
