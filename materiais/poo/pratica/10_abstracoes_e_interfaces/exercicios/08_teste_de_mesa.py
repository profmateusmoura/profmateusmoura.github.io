# Teste de mesa — Classes abstratas e interfaces
#
# Enunciado
# Sem executar, percorra o programa e registre: nomes, objetos, campos, chamadas, valores retornados e saída.
# Use setas para referências; marque cada alteração. Depois execute e compare com o exemplo 01.
#
# Programa para analisar
# from abc import ABC, abstractmethod
#
#
# class Frete(ABC):
#     """Contrato: devolver inteiro não negativo em centavos."""
#     @abstractmethod
#     def calcular_centavos(self):
#         """Calcula sem efeitos externos."""
#         raise NotImplementedError
#
#
# class FreteFixo(Frete):
#     def calcular_centavos(self):
#         return 500
#
#
# class Retirada(Frete):
#     def calcular_centavos(self):
#         return 0
#
# print(FreteFixo().calcular_centavos())
#
# Critérios
# Mostre estados intermediários, não apenas a saída final.
# Justifique quais instruções alteram estado e quais apenas consultam.
