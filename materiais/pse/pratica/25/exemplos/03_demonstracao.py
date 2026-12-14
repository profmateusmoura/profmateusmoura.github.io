# Aula 25: Matrizes e Teclado 4×4 sem Biblioteca
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin
import time

LINHAS = [Pin(p, Pin.OPEN_DRAIN, value=1) for p in (13, 14, 27, 26)]
COLUNAS = [Pin(p, Pin.IN, Pin.PULL_UP) for p in (25, 33, 32, 18)]

TECLAS = [
    ["1", "2", "3", "A"],
    ["4", "5", "6", "B"],
    ["7", "8", "9", "C"],
    ["*", "0", "#", "D"]
]

# OPEN_DRAIN: 1 libera a linha (alta impedancia); 0 a leva ao GND.
for linha in LINHAS:
    linha.value(1)

def ler_tecla():
    for l in range(4):
        LINHAS[l].value(0)                # Ativa apenas a linha l
        for c in range(4):
            if COLUNAS[c].value() == 0:   # Tecla pressionada!
                time.sleep_ms(30)         # Debounce
                while COLUNAS[c].value() == 0:
                    time.sleep_ms(10)     # Aguarda soltar a tecla
                LINHAS[l].value(1)
                return TECLAS[l][c]
        LINHAS[l].value(1)                # Desativa a linha l
    return None

print("Teclado 4x4 pronto. Pressione qualquer tecla...")

while True:
    tecla = ler_tecla()
    if tecla is not None:
        print("Tecla pressionada:", tecla)
    time.sleep_ms(20)
