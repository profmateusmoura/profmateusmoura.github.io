# Aula 19: Dicionários ( dict ), Busca e Buffer Circular
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
N = 4
buffer = [None] * N
idx = 0

# Simulando 6 leituras entrando em um buffer de tamanho 4
for id_leitura in range(1, 7):
    buffer[idx] = {"id": id_leitura, "valor": id_leitura * 100}
    idx = (idx + 1) % N

print("Buffer bruto na memoria:", buffer)
print("Proximo indice a sobrescrever (mais antigo):", idx)

# Busca sequencial por ID
def buscar_por_id(lista, alvo):
    for item in lista:
        if item is not None and item["id"] == alvo:
            return item
    return None

print("Busca ID 5:", buscar_por_id(buffer, 5))
print("Busca ID 1:", buscar_por_id(buffer, 1))
