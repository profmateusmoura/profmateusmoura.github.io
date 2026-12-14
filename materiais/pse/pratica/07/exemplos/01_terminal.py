# Aula 07: Detecção de Borda e Debounce
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
leituras = [1, 1, 0, 0, 0, 1, 1, 0, 0, 1]
anterior = 1
contagem = 0

for atual in leituras:
    if atual == 0 and anterior == 1:
        contagem += 1
        print("Borda detectada! Contagem =", contagem)
    anterior = atual

print("Total final:", contagem)
