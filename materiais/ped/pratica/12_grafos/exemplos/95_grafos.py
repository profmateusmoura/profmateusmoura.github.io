# Objetivo: comparar BFS e DFS numa rede com ciclos das Lojas Blue.
# Domínio: grafo não dirigido, vizinhos na ordem informada.
# Não lê nem grava arquivos. Confira BFS A B C D; DFS A B D C.
from collections import deque


def bfs(grafo, inicio):
    fila, vistos, saida = deque([inicio]), {inicio}, []
    while fila:
        atual = fila.popleft()
        saida.append(atual)
        for vizinho in grafo[atual]:
            if vizinho not in vistos:
                vistos.add(vizinho)
                fila.append(vizinho)
    return saida


def dfs(grafo, inicio):
    vistos, saida = set(), []
    def visitar(atual):
        vistos.add(atual)
        saida.append(atual)
        for vizinho in grafo[atual]:
            if vizinho not in vistos:
                visitar(vizinho)
    visitar(inicio)
    return saida


def matriz(grafo, ordem):
    return [[int(destino in grafo[origem]) for destino in ordem] for origem in ordem]


if __name__ == "__main__":
    rede = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D"], "D": ["B", "C"]}
    print("BFS:", bfs(rede, "A"))
    print("DFS:", dfs(rede, "A"))
    print("Matriz:", matriz(rede, ["A", "B", "C", "D"]))
