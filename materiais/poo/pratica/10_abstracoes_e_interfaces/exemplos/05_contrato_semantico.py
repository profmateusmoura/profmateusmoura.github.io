# Classes abstratas e interfaces — contrato semantico
# Objetivo: Formalizar capacidades esperadas e distinguir contrato estrutural de herança nominal.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# False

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

class FreteErrado(Frete):
    def calcular_centavos(self):
        return -1

valor = FreteErrado().calcular_centavos()
print(type(valor) is int and valor >= 0)
