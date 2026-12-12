# Caderno 10 — Grafos
# Enunciado: implemente as operações estudadas sem copiar a solução do exemplo 95_grafos.py.
# Use dados didáticos das Lojas Blue e declare o contrato da estrutura.
# Registre dois casos comuns, um caso vazio e um caso de fronteira.
# Antes do código: desenhe a representação e preveja cada alteração de referência ou estado.
# Confira os valores preservados e devolvidos; explique o custo de cada operação.
# Não use entrada/saída de arquivos neste exercício. Entregue programa, testes e justificativas.

# Requisitos concretos e conferência:
# Grafo não dirigido: A:[B,C], B:[A,D], C:[A,D], D:[B,C], E:[].
# Preserve a ordem dos vizinhos e converta para matriz na ordem A,B,C,D,E.
# Implemente BFS com deque e DFS recursiva, marcando visitados.
# A partir de A: BFS [A,B,C,D]; DFS [A,B,D,C].
# A partir de E: ambos produzem [E].
# Registre fila e visitados na BFS; cada vértice será processado uma vez.
# Percorra também componentes desconectados e explique O(V+E).
