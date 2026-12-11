# Projeto integrado: reposição e contratos — suite do projeto
# Objetivo: Integrar objetos, regras e testes em uma operação de transferência didática.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# 2 testes OK

class Estoque:
    """Posição didática do mesmo produto em uma unidade."""

    def __init__(self, unidade, saldo):
        """Cria uma posição com saldo inteiro não negativo."""
        if type(saldo) is not int or saldo < 0:
            raise ValueError("Saldo inválido")
        self.unidade = unidade
        self.saldo = saldo


def transferir(origem, destino, quantidade):
    """Coordena uma transferência em memória, sem concorrência ou persistência."""
    if origem is destino:
        raise ValueError("Posições devem ser distintas")
    if type(quantidade) is not int or quantidade <= 0:
        raise ValueError("Quantidade inválida")
    if quantidade > origem.saldo:
        raise ValueError("Saldo insuficiente")
    origem.saldo -= quantidade
    destino.saldo += quantidade

import unittest

class TransferenciaTest(unittest.TestCase):
    def test_sucesso(self):
        a, b = Estoque("Centro", 8), Estoque("Norte", 2)
        transferir(a, b, 3)
        self.assertEqual((a.saldo, b.saldo), (5, 5))
    def test_recusa_preserva(self):
        a, b = Estoque("Centro", 8), Estoque("Norte", 2)
        with self.assertRaises(ValueError):
            transferir(a, b, 9)
        self.assertEqual((a.saldo, b.saldo), (8, 2))

suite = unittest.defaultTestLoader.loadTestsFromTestCase(TransferenciaTest)
resultado = unittest.TestResult()
suite.run(resultado)
assert resultado.wasSuccessful()
print(resultado.testsRun, "testes OK")
