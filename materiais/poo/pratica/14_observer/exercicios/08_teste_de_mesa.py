# Teste de mesa — Observer: acompanhar acontecimentos
#
# Enunciado
# Sem executar, percorra o programa e registre: nomes, objetos, campos, chamadas, valores retornados e saída.
# Use setas para referências; marque cada alteração. Depois execute e compare com o exemplo 01.
#
# Programa para analisar
# class EstoqueObservavel:
#     """Eventos síncronos em memória; falhas de observadores não revertem saldo."""
#     def __init__(self, saldo):
#         if type(saldo) is not int or saldo < 0:
#             raise ValueError("Saldo inválido")
#         self.saldo = saldo
#         self._observadores = []
#     def assinar(self, observador):
#         if observador not in self._observadores:
#             self._observadores.append(observador)
#     def cancelar(self, observador):
#         if observador in self._observadores:
#             self._observadores.remove(observador)
#     def retirar(self, quantidade):
#         if type(quantidade) is not int or not 0 < quantidade <= self.saldo:
#             raise ValueError("Retirada inválida")
#         antes = self.saldo
#         self.saldo -= quantidade
#         evento = {"antes": antes, "depois": self.saldo}
#         erros = []
#         for observador in tuple(self._observadores):
#             try:
#                 observador(dict(evento))
#             except Exception as erro:
#                 erros.append(type(erro).__name__)
#         return erros
#
# a, b = [], []
# e = EstoqueObservavel(8)
# e.assinar(a.append)
# e.assinar(b.append)
# e.retirar(3)
# print(a, b)
#
# Critérios
# Mostre estados intermediários, não apenas a saída final.
# Justifique quais instruções alteram estado e quais apenas consultam.
