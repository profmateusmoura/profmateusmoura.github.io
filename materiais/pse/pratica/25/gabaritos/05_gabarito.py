# Aula 25: Matrizes e Teclado 4×4 sem Biblioteca
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin
import time

LINHAS = [Pin(p, Pin.OPEN_DRAIN, value=1) for p in (13, 14, 27, 26)]
COLUNAS = [Pin(p, Pin.IN, Pin.PULL_UP) for p in (25, 33, 32, 18)]

led_ok = Pin(19, Pin.OUT, value=0)
led_err = Pin(21, Pin.OUT, value=0)

TECLAS = [
    ["1", "2", "3", "A"],
    ["4", "5", "6", "B"],
    ["7", "8", "9", "C"],
    ["*", "0", "#", "D"]
]

SENHA_CORRETA = "2026"
digitado = ""

for linha in LINHAS:
    linha.value(1)

def ler_tecla():
    for l in range(4):
        LINHAS[l].value(0)
        for c in range(4):
            if COLUNAS[c].value() == 0:
                time.sleep_ms(30)
                while COLUNAS[c].value() == 0:
                    time.sleep_ms(10)
                LINHAS[l].value(1)
                return TECLAS[l][c]
        LINHAS[l].value(1)
    return None

print("Digite o codigo e pressione # (* para cancelar):")

while True:
    tecla = ler_tecla()
    if tecla is not None:
        if tecla == "*":
            digitado = ""
            print("Entrada cancelada.")
        elif tecla == "#":
            if digitado == SENHA_CORRETA:
                print("ACESSO LIBERADO!")
                led_ok.value(1); time.sleep(2); led_ok.value(0)
            else:
                print(f"ACESSO NEGADO! Codigo '{digitado}' invalido.")
                led_err.value(1); time.sleep(2); led_err.value(0)
            digitado = ""
        else:
            if len(digitado) < 6:
                digitado += tecla
                print("Digitado:", digitado)
    time.sleep_ms(20)
