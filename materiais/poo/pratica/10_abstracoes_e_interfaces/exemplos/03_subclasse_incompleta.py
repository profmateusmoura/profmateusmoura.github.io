# Classes abstratas e interfaces — subclasse incompleta
# Objetivo: Formalizar capacidades esperadas e distinguir contrato estrutural de herança nominal.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# Falta implementar o contrato

from abc import ABC, abstractmethod


class Frete(ABC):
    """Contrato: devolver inteiro não negativo em centavos."""
    @abstractmethod
    def calcular_centavos(self):
        """Calcula sem efeitos externos."""
        raise NotImplementedError


class FreteFixo(Frete):
    def calcular_centavos(self):
        return 500


class Retirada(Frete):
    def calcular_centavos(self):
        return 0

class SemCalculo(Frete):
    pass

try:
    SemCalculo()
except TypeError:
    print("Falta implementar o contrato")
