# Identidade, representação e dados — chave de valor
# Objetivo: Distinguir ser o mesmo objeto de possuir os mesmos valores.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# 1000 False

from dataclasses import dataclass


@dataclass(frozen=True)
class Etiqueta:
    """Valor composto por código e nome; tipos anotados não validam entradas."""
    codigo: int
    nome: str

a, b = Etiqueta(1, "Creme"), Etiqueta(1, "Creme")
precos = {a: 1000}
print(precos[b], a is b)
