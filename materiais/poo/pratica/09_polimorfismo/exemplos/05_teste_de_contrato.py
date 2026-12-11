# Polimorfismo e contratos — teste de contrato
# Objetivo: Trocar um comportamento mantendo a forma de uso pelo cliente.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# Dois contratos conferidos

class FreteFixo:
    """Calcula um frete fixo didático em centavos."""

    def calcular_centavos(self):
        """Retorna 500 centavos."""
        return 500


class RetiradaNaLoja:
    """Atende ao mesmo contrato sem custo de frete."""

    def calcular_centavos(self):
        """Retorna zero centavos."""
        return 0


class Orcamento:
    """Recebe uma estratégia de frete em vez de escolher seu tipo."""

    def __init__(self, subtotal, frete):
        """Recebe subtotal válido em centavos e estratégia compatível."""
        self.subtotal = subtotal
        self.frete = frete

    def total(self):
        """Soma subtotal e frete na mesma unidade."""
        return self.subtotal + self.frete.calcular_centavos()

for frete in (FreteFixo(), RetiradaNaLoja()):
    valor = frete.calcular_centavos()
    assert type(valor) is int and valor >= 0
print("Dois contratos conferidos")
