# Teste de mesa — Encapsulamento, invariantes e propriedades
#
# Enunciado
# Sem executar, percorra o programa e registre: nomes, objetos, campos, chamadas, valores retornados e saída.
# Use setas para referências; marque cada alteração. Depois execute e compare com o exemplo 01.
#
# Programa para analisar
# class Estoque:
#     """Mantém saldo inteiro não negativo por meio da interface pública."""
#
#     def __init__(self, saldo):
#         """Recusa estados iniciais inválidos."""
#         if type(saldo) is not int or saldo < 0:
#             raise ValueError("Saldo inválido")
#         self._saldo = saldo
#
#     def consultar(self):
#         """Devolve o saldo sem alterá-lo."""
#         return self._saldo
#
#     def retirar(self, quantidade):
#         """Recusa entradas inválidas antes de qualquer alteração."""
#         if type(quantidade) is not int or quantidade <= 0:
#             raise ValueError("Quantidade inválida")
#         if quantidade > self._saldo:
#             raise ValueError("Saldo insuficiente")
#         self._saldo -= quantidade
#
#
# class Produto:
#     """Guarda preço em centavos inteiros não negativos."""
#
#     def __init__(self, preco_centavos):
#         """Usa a propriedade para validar o estado inicial."""
#         self.preco_centavos = preco_centavos
#
#     @property
#     def preco_centavos(self):
#         """Devolve o preço armazenado."""
#         return self._preco_centavos
#
#     @preco_centavos.setter
#     def preco_centavos(self, valor):
#         """Valida antes de substituir o preço."""
#         if type(valor) is not int or valor < 0:
#             raise ValueError("Preço inválido")
#         self._preco_centavos = valor
#
# e = Estoque(4)
# e.retirar(4)
# print(e.consultar())
#
# Critérios
# Mostre estados intermediários, não apenas a saída final.
# Justifique quais instruções alteram estado e quais apenas consultam.
