# Teste de mesa — Factory: decidir como criar
#
# Enunciado
# Sem executar, percorra o programa e registre: nomes, objetos, campos, chamadas, valores retornados e saída.
# Use setas para referências; marque cada alteração. Depois execute e compare com o exemplo 01.
#
# Programa para analisar
# from abc import ABC, abstractmethod
#
#
# class FreteFixo:
#     def __init__(self, valor):
#         if type(valor) is not int or valor < 0:
#             raise ValueError("Frete inválido")
#         self.valor = valor
#     def calcular_centavos(self):
#         return self.valor
#
#
# class Retirada:
#     def calcular_centavos(self):
#         return 0
#
#
# def criar_frete(opcao, valor=500):
#     """Fábrica simples; opções desconhecidas são recusadas."""
#     if opcao == "fixo":
#         return FreteFixo(valor)
#     if opcao == "retirada":
#         return Retirada()
#     raise ValueError("Opção desconhecida")
#
#
# class Cotador(ABC):
#     @abstractmethod
#     def criar_frete(self):
#         raise NotImplementedError
#     def cotar(self, subtotal):
#         return subtotal + self.criar_frete().calcular_centavos()
#
#
# class CotadorRetirada(Cotador):
#     def criar_frete(self):
#         return Retirada()
#
# f = criar_frete("fixo", 500)
# print(f.calcular_centavos())
#
# Critérios
# Mostre estados intermediários, não apenas a saída final.
# Justifique quais instruções alteram estado e quais apenas consultam.
