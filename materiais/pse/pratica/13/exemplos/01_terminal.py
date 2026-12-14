# Aula 13: Listas ( list ), Índices e Extremos
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
CAPACIDADE = 4
leituras = [0.0] * CAPACIDADE
indice = 0

novos_dados = [1.2, 2.5, 1.8, 3.1, 2.9]   # 5 dados para uma lista de 4!

for valor in novos_dados:
    if indice < CAPACIDADE:
        leituras[indice] = valor
        indice += 1
        print(f"Gravado [{indice}/{CAPACIDADE}]: {valor}")
    else:
        print(f"BLOQUEADO: lista cheia! Valor {valor} ignorado.")

print("Lista final:", leituras)
print(f"Min: {min(leituras)} | Max: {max(leituras)} | Amplitude: {max(leituras) - min(leituras):.2f}")
