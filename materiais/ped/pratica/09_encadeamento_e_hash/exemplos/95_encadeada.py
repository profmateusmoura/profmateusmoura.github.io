# Objetivo: inserir e remover nós preservando o restante da cadeia.
# Domínio: números inteiros didáticos; duplicatas removidas uma por chamada.
# Não lê nem grava arquivos. Execute isoladamente.
# Confira: [10, 15, 20, 30], depois [10, 15, 30], depois [15, 30].
def inserir_depois(anterior, valor):
    novo = {"valor": valor, "proximo": None}
    novo["proximo"] = anterior["proximo"]
    anterior["proximo"] = novo
    return novo


def remover_primeiro(cabeca, valor):
    anterior, atual = None, cabeca
    while atual is not None and atual["valor"] != valor:
        anterior, atual = atual, atual["proximo"]
    if atual is None:
        return cabeca
    if anterior is None:
        return atual["proximo"]
    anterior["proximo"] = atual["proximo"]
    return cabeca


def valores(cabeca):
    saida = []
    while cabeca is not None:
        saida.append(cabeca["valor"])
        cabeca = cabeca["proximo"]
    return saida


if __name__ == "__main__":
    cabeca = {"valor": 10, "proximo": {"valor": 20, "proximo": {"valor": 30, "proximo": None}}}
    inserir_depois(cabeca, 15)
    print(valores(cabeca))
    cabeca = remover_primeiro(cabeca, 20)
    print(valores(cabeca))
    cabeca = remover_primeiro(cabeca, 10)
    print(valores(cabeca))
