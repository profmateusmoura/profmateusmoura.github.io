# Caderno 09 — Árvores binárias e balanceamento
# Enunciado: implemente as operações estudadas sem copiar a solução do exemplo 95_abb_avl.py.
# Use dados didáticos das Lojas Blue e declare o contrato da estrutura.
# Registre dois casos comuns, um caso vazio e um caso de fronteira.
# Antes do código: desenhe a representação e preveja cada alteração de referência ou estado.
# Confira os valores preservados e devolvidos; explique o custo de cada operação.
# Não use entrada/saída de arquivos neste exercício. Entregue programa, testes e justificativas.
# Inclua: três remoções (folha, um filho, dois filhos), quatro casos de rotação,
# três percursos, uma ABB degenerada e verificação de alturas/fatores após cada alteração.

# Requisitos concretos e conferência:
# Implemente inserir, buscar, remover, percursos e balanceamento.
# Guarde a raiz devolvida. Ignore duplicatas; vazia tem altura 0.
# ABB com [10,20,30,40,50,60,70]: altura 7. Compare com AVL.
# [30,20,10], [10,20,30], [30,10,20], [10,30,20]:
# em todos os casos AVL, raiz final 20 e em-ordem [10,20,30].
# Recrie [40,20,60,10,30,50,70] antes de cada caso:
# retire 10 (folha); retire 20 após 10 (um filho); retire 40 (dois filhos).
# No último caso use sucessor em-ordem e preserve os seis valores restantes.
# Verifique ordenação global, alturas e fatores após cada mudança.
# Teste duplicatas, busca ausente, remoção de todos e árvore vazia.
