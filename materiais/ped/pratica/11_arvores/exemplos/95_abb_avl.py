# Objetivo: inserir, buscar, remover e percorrer ABB; comparar com AVL.
# Domínio: inteiros distintos; duplicatas não são inseridas.
# Nós são dicionários; não é necessário conhecer classes.
# Alturas armazenadas: árvore vazia = 0, folha = 1.
# Não lê nem grava arquivos. Confira raiz 20; em-ordem [10, 20, 30];
# após remover 20, em-ordem [10, 30].
def altura(no):
    return 0 if no is None else no["altura"]


def atualizar(no):
    no["altura"] = 1 + max(altura(no["esquerda"]), altura(no["direita"]))


def fator(no):
    return 0 if no is None else altura(no["esquerda"]) - altura(no["direita"])


def girar_direita(raiz):
    nova = raiz["esquerda"]
    meio = nova["direita"]
    nova["direita"] = raiz
    raiz["esquerda"] = meio
    atualizar(raiz)
    atualizar(nova)
    return nova


def girar_esquerda(raiz):
    nova = raiz["direita"]
    meio = nova["esquerda"]
    nova["esquerda"] = raiz
    raiz["direita"] = meio
    atualizar(raiz)
    atualizar(nova)
    return nova


def balancear(no):
    if no is None:
        return None
    atualizar(no)
    if fator(no) > 1:
        if fator(no["esquerda"]) < 0:
            no["esquerda"] = girar_esquerda(no["esquerda"])
        return girar_direita(no)
    if fator(no) < -1:
        if fator(no["direita"]) > 0:
            no["direita"] = girar_direita(no["direita"])
        return girar_esquerda(no)
    return no


def inserir(no, valor, avl=True):
    if no is None:
        return {"valor": valor, "esquerda": None, "direita": None, "altura": 1}
    if valor < no["valor"]:
        no["esquerda"] = inserir(no["esquerda"], valor, avl)
    elif valor > no["valor"]:
        no["direita"] = inserir(no["direita"], valor, avl)
    atualizar(no)
    return balancear(no) if avl else no


def buscar(no, valor):
    while no is not None:
        if valor == no["valor"]:
            return True
        no = no["esquerda"] if valor < no["valor"] else no["direita"]
    return False


def remover(no, valor, avl=True):
    if no is None:
        return None
    if valor < no["valor"]:
        no["esquerda"] = remover(no["esquerda"], valor, avl)
    elif valor > no["valor"]:
        no["direita"] = remover(no["direita"], valor, avl)
    else:
        if no["esquerda"] is None:
            return no["direita"]
        if no["direita"] is None:
            return no["esquerda"]
        sucessor = no["direita"]
        while sucessor["esquerda"] is not None:
            sucessor = sucessor["esquerda"]
        no["valor"] = sucessor["valor"]
        no["direita"] = remover(no["direita"], sucessor["valor"], avl)
    atualizar(no)
    return balancear(no) if avl else no


def percorrer(no, ordem="em"):
    if ordem not in ("pre", "em", "pos"):
        raise ValueError("Ordem inválida")
    if no is None:
        return []
    valor = [no["valor"]]
    return ((valor if ordem == "pre" else []) + percorrer(no["esquerda"], ordem)
            + (valor if ordem == "em" else []) + percorrer(no["direita"], ordem)
            + (valor if ordem == "pos" else []))


if __name__ == "__main__":
    raiz = None
    for etiqueta in [30, 10, 20]:
        raiz = inserir(raiz, etiqueta)
    print("Raiz:", raiz["valor"])
    print("Em-ordem:", percorrer(raiz))
    raiz = remover(raiz, 20)
    print("Após remoção:", percorrer(raiz))
