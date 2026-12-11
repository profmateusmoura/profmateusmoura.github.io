# Teste de mesa — Singleton: uma instância e suas consequências
#
# Enunciado
# Sem executar, percorra o programa e registre: nomes, objetos, campos, chamadas, valores retornados e saída.
# Use setas para referências; marque cada alteração. Depois execute e compare com o exemplo 01.
#
# Programa para analisar
# class Configuracao:
#     """Singleton didático: processo único, sem concorrência nem subclasses."""
#     _instancia = None
#     def __new__(cls, tema="claro"):
#         if cls._instancia is None:
#             cls._instancia = super().__new__(cls)
#         return cls._instancia
#     def __init__(self, tema="claro"):
#         if getattr(self, "_inicializada", False):
#             return
#         self.tema = tema
#         self._inicializada = True
#
# a, b = Configuracao(), Configuracao()
# print(a is b)
#
# Critérios
# Mostre estados intermediários, não apenas a saída final.
# Justifique quais instruções alteram estado e quais apenas consultam.
