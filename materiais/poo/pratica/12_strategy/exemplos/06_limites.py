# Strategy: variar uma regra — limites
# Objetivo: Encapsular algoritmos intercambiáveis e escolher comportamentos por composição.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# Frete inválido
# Fronteira zero: OK

class FreteFixo:
    def __init__(self, centavos):
        if type(centavos) is not int or centavos < 0:
            raise ValueError("Frete inválido")
        self.centavos = centavos
    def calcular_centavos(self):
        return self.centavos


class Retirada:
    def calcular_centavos(self):
        return 0


class Orcamento:
    def __init__(self, subtotal, estrategia):
        if type(subtotal) is not int or subtotal < 0:
            raise ValueError("Subtotal inválido")
        self.subtotal = subtotal
        self.estrategia = estrategia
    def total(self):
        frete = self.estrategia.calcular_centavos()
        if type(frete) is not int or frete < 0:
            raise ValueError("Frete inválido")
        return self.subtotal + frete

assert Orcamento(0, Retirada()).total() == 0
try:
    FreteFixo(-1)
except ValueError as erro:
    print(erro)
print("Fronteira zero: OK")
