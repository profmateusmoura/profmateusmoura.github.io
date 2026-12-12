# Objetivo: observar colisão, sondagem circular e marcador de remoção.
# Domínio: SKUs ASCII em maiúsculas; tabela fixa, sem redimensionamento.
# A soma de códigos é didática e não reproduz hash(str) do Python.
# Não lê nem grava arquivos. Confira: True, True, False.
REMOVIDO = object()


def indice(chave, tamanho):
    return sum(ord(letra) for letra in chave) % tamanho


def localizar(tabela, chave):
    inicio = indice(chave, len(tabela))
    for passo in range(len(tabela)):
        posicao = (inicio + passo) % len(tabela)
        if tabela[posicao] is None:
            return None
        if tabela[posicao] is not REMOVIDO and tabela[posicao] == chave:
            return posicao
    return None


def inserir(tabela, chave):
    if localizar(tabela, chave) is not None:
        return False
    inicio = indice(chave, len(tabela))
    for passo in range(len(tabela)):
        posicao = (inicio + passo) % len(tabela)
        if tabela[posicao] is None or tabela[posicao] is REMOVIDO:
            tabela[posicao] = chave
            return True
    raise OverflowError("Tabela cheia")


def remover(tabela, chave):
    posicao = localizar(tabela, chave)
    if posicao is None:
        return False
    tabela[posicao] = REMOVIDO
    return True


if __name__ == "__main__":
    tabela = [None] * 7
    inserir(tabela, "BLU-101")
    inserir(tabela, "BLU-108")
    print(indice("BLU-101", 7) == indice("BLU-108", 7))
    remover(tabela, "BLU-101")
    print(localizar(tabela, "BLU-108") is not None)
    print(localizar(tabela, "BLU-101") is not None)
