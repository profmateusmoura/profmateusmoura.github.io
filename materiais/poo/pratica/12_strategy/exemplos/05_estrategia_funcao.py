# Strategy: variar uma regra — estrategia funcao
# Objetivo: Encapsular algoritmos intercambiáveis e escolher comportamentos por composição.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# 2500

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

def total_com_funcao(subtotal, calcular_frete):
    return subtotal + calcular_frete()

print(total_com_funcao(2000, lambda: 500))
