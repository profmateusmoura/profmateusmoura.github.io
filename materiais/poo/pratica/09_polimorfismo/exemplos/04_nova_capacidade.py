# Polimorfismo e contratos — nova capacidade
# Objetivo: Trocar um comportamento mantendo a forma de uso pelo cliente.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# 2200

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

class FretePromocional:
    def calcular_centavos(self):
        return 200

print(Orcamento(2000, FretePromocional()).total())
