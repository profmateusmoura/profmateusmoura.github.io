# Classes abstratas e interfaces — protocol estrutural
# Objetivo: Formalizar capacidades esperadas e distinguir contrato estrutural de herança nominal.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# 2200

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

from typing import Protocol

class Calculadora(Protocol):
    def calcular_centavos(self) -> int: ...

class Promocional:
    def calcular_centavos(self) -> int:
        return 200

def total(subtotal: int, frete: Calculadora) -> int:
    return subtotal + frete.calcular_centavos()

print(total(2000, Promocional()))
