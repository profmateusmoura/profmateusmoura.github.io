# Caderno 06 — Listas encadeadas
# Enunciado: implemente as operações estudadas sem copiar a solução do exemplo 95_encadeada.py.
# Use dados didáticos das Lojas Blue e declare o contrato da estrutura.
# Registre dois casos comuns, um caso vazio e um caso de fronteira.
# Antes do código: desenhe a representação e preveja cada alteração de referência ou estado.
# Confira os valores preservados e devolvidos; explique o custo de cada operação.
# Não use entrada/saída de arquivos neste exercício. Entregue programa, testes e justificativas.
# Inclua cabeça, meio, cauda, valor ausente e uma demonstração de ordem incorreta de ligações.

# Requisitos concretos e conferência:
# Represente 10 → 20 → 30; implemente inserir_depois e remover_primeiro.
# A remoção devolverá a cabeça atualizada e se o valor foi encontrado.
# Insira 15 após 10: [10,15,20,30]; remova 20 e 10: [15,30].
# Remova 30: a cauda 15 apontará para None. Remova 15: cabeça None.
# Remover ausente ou remover da lista vazia não pode quebrar a cadeia.
# Desenhe também o erro de alterar próximo antes de guardar o sucessor.
