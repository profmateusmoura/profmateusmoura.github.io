# Caderno 05 — TADs, pilhas e filas
# Enunciado: implemente as operações estudadas sem copiar a solução do exemplo 95_tads_nos.py.
# Use dados didáticos das Lojas Blue e declare o contrato da estrutura.
# Registre dois casos comuns, um caso vazio e um caso de fronteira.
# Antes do código: desenhe a representação e preveja cada alteração de referência ou estado.
# Confira os valores preservados e devolvidos; explique o custo de cada operação.
# Não use entrada/saída de arquivos neste exercício. Entregue programa, testes e justificativas.

# Requisitos concretos e conferência:
# Implemente criar_pilha, empilhar, desempilhar, criar_fila, enfileirar e desenfileirar.
# Use nós com valor/próximo; a fila terá cabeça e cauda.
# Insira pedidos BLU-101, BLU-108 e BLU-178, nessa ordem.
# Retiradas esperadas na pilha: BLU-178, BLU-108, BLU-101.
# Retiradas esperadas na fila: BLU-101, BLU-108, BLU-178.
# Ao esvaziar a fila, cabeça e cauda devem ser None.
# Defina a exceção de remoção vazia e teste inserção depois de esvaziar.
