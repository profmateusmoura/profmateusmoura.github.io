# Aula 02: Algoritmo, Pseudocódigo e Morse
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
import time

PONTO = 0.25
TRACO = 0.75
PAUSA_PULSO = 0.25
PAUSA_LETRA = 1.25

print("Iniciando transmissao da letra A (.-)")

while True:
    print(". (curto)")
    time.sleep(PONTO)
    time.sleep(PAUSA_PULSO)

    print("- (longo)")
    time.sleep(TRACO)

    print("--- pausa ---")
    time.sleep(PAUSA_LETRA)
