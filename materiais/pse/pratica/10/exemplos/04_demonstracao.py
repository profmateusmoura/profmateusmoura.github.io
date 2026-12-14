# Aula 10: Algoritmo, Pseudocódigo e Morse
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin
import time

led = Pin(25, Pin.OUT, value=0)
buzzer = Pin(27, Pin.OUT, value=0)

PONTO = 0.25
TRACO = 0.75
PAUSA_PULSO = 0.25
PAUSA_LETRA = 1.50

print("Identificador de bancada: Letra A (.-)")

while True:
    # Pulso curto (.)
    led.value(1)
    buzzer.value(1)
    time.sleep(PONTO)
    led.value(0)
    buzzer.value(0)
    time.sleep(PAUSA_PULSO)

    # Pulso longo (-)
    led.value(1)
    buzzer.value(1)
    time.sleep(TRACO)
    led.value(0)
    buzzer.value(0)

    # Intervalo antes de repetir a letra
    time.sleep(PAUSA_LETRA)
