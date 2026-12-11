# Inicialização e ciclo de vida — excecao tambem fecha
# Objetivo: Distinguir criação, inicialização, referências e liberação explícita de recursos.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# Bloco interrompido
# Recurso fechado: True

from io import StringIO


class Produto:
    """Nasce com um nome preenchido e saldo inteiro não negativo."""
    def __init__(self, nome, saldo=0):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("Nome inválido")
        if type(saldo) is not int or saldo < 0:
            raise ValueError("Saldo inválido")
        self.nome = nome.strip()
        self.saldo = saldo

try:
    with StringIO() as fluxo:
        fluxo.write("rascunho")
        raise ValueError("Bloco interrompido")
except ValueError as erro:
    print(erro)
assert fluxo.closed
print("Recurso fechado:", fluxo.closed)
