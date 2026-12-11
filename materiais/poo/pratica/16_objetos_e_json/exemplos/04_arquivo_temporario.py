# Objetos, arquivos e JSON — arquivo temporario
# Objetivo: Separar o modelo de objetos do formato utilizado para trocar dados.
# Domínio: valores e limites declarados no código; preços em centavos quando presentes.
# Execução: Python 3.10+, biblioteca padrão, sem input e sem rede.
# Dados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.
# O exemplo de arquivo usa diretório temporário isolado.
# Antes de executar, desenhe os objetos e preveja a saída.
# Saída esperada:
# Creme 1200

import json


class Produto:
    """Representa um nome válido e preço em centavos."""

    def __init__(self, nome, preco_centavos):
        """Valida o estado reconstruído ou criado manualmente."""
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("Nome inválido")
        if type(preco_centavos) is not int or preco_centavos < 0:
            raise ValueError("Preço inválido")
        self.nome = nome
        self.preco_centavos = preco_centavos


def para_registro(produto):
    """Converte o domínio para campos simples de JSON."""
    return {"nome": produto.nome, "preco_centavos": produto.preco_centavos}


def do_registro(registro):
    """Exige campos mínimos; valores passam pelo construtor."""
    if not isinstance(registro, dict) or not {"nome", "preco_centavos"} <= registro.keys():
        raise ValueError("Registro incompleto")
    return Produto(registro["nome"], registro["preco_centavos"])

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as pasta:
    caminho = Path(pasta) / "produto.json"
    with caminho.open("w", encoding="utf-8") as arquivo:
        json.dump(para_registro(Produto("Creme", 1200)), arquivo, ensure_ascii=False)
    with caminho.open(encoding="utf-8") as arquivo:
        p = do_registro(json.load(arquivo))
    print(p.nome, p.preco_centavos)
