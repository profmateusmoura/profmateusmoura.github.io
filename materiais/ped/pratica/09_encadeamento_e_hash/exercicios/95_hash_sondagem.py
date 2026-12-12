# Caderno 07 — Tabelas de dispersão e hash
# Enunciado: implemente as operações estudadas sem copiar a solução do exemplo 95_hash_sondagem.py.
# Use dados didáticos das Lojas Blue e declare o contrato da estrutura.
# Registre dois casos comuns, um caso vazio e um caso de fronteira.
# Antes do código: desenhe a representação e preveja cada alteração de referência ou estado.
# Confira os valores preservados e devolvidos; explique o custo de cada operação.
# Não use entrada/saída de arquivos neste exercício. Entregue programa, testes e justificativas.
# Inclua chaves que colidem, tabela cheia, duplicata, remoção e busca depois da remoção.

# Requisitos concretos e conferência:
# Use 7 posições, soma de ord(caractere) % 7 e sondagem circular.
# Implemente inserir, buscar e remover com marcador REMOVIDO.
# BLU-101, BLU-108 e BLU-178 têm índice inicial 5; ocuparão 5, 6 e 0.
# Remova BLU-101; buscar BLU-178 ainda deve encontrá-la.
# Reinserir BLU-108 não pode duplicá-la na posição removida.
# BLU-185 poderá reutilizar 5 após verificar a ausência da chave.
# Encha a tabela e recuse a próxima inserção sem sobrescrever.
# Limite cada sondagem a N posições; registre índices e fator de carga.
