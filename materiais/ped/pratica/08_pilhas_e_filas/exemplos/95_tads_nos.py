# Objetivo: comparar o contrato de pilha/fila com a representação por nós.
# Domínio: etiquetas textuais didáticas das Lojas Blue; biblioteca padrão.
# Execute este arquivo isoladamente. Não lê nem grava arquivos.
# Confira: pilha remove BLU-108; fila atende BLU-101; fila termina vazia.
def pilha_nova():
    return {"topo": None}


def empilhar(pilha, valor):
    pilha["topo"] = {"valor": valor, "proximo": pilha["topo"]}


def desempilhar(pilha):
    if pilha["topo"] is None:
        raise IndexError("Pilha vazia")
    no = pilha["topo"]
    pilha["topo"] = no["proximo"]
    return no["valor"]


def fila_nova():
    return {"inicio": None, "fim": None}


def enfileirar(fila, valor):
    novo = {"valor": valor, "proximo": None}
    if fila["fim"] is None:
        fila["inicio"] = novo
    else:
        fila["fim"]["proximo"] = novo
    fila["fim"] = novo


def desenfileirar(fila):
    if fila["inicio"] is None:
        raise IndexError("Fila vazia")
    no = fila["inicio"]
    fila["inicio"] = no["proximo"]
    if fila["inicio"] is None:
        fila["fim"] = None
    return no["valor"]


if __name__ == "__main__":
    pilha, fila = pilha_nova(), fila_nova()
    for sku in ["BLU-101", "BLU-108"]:
        empilhar(pilha, sku)
        enfileirar(fila, sku)
    print("Pilha:", desempilhar(pilha))
    print("Fila:", desenfileirar(fila))
    desenfileirar(fila)
    print("Fila vazia:", fila["inicio"] is None and fila["fim"] is None)
