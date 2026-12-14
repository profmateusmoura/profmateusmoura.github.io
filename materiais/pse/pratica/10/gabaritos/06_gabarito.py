# Aula 10: Algoritmo, Pseudocódigo e Morse
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin
import time

led_p = Pin(25, Pin.OUT, value=0)
buzzer = Pin(27, Pin.OUT, value=0)

PONTO = 0.25
TRACO = 0.75
PAUSA_PULSO = 0.25
PAUSA_LETRA = 1.50

while True:
    # 1. Ponto (.)
    led_p.value(1); buzzer.value(1); time.sleep(PONTO)
    led_p.value(0); buzzer.value(0); time.sleep(PAUSA_PULSO)

    # 2. Traco (-)
    led_p.value(1); buzzer.value(1); time.sleep(TRACO)
    led_p.value(0); buzzer.value(0); time.sleep(PAUSA_PULSO)

    # 3. Traco (-)
    led_p.value(1); buzzer.value(1); time.sleep(TRACO)
    led_p.value(0); buzzer.value(0); time.sleep(PAUSA_PULSO)

    # 4. Ponto (.)
    led_p.value(1); buzzer.value(1); time.sleep(PONTO)
    led_p.value(0); buzzer.value(0)

    # Pausa entre repeticoes
    time.sleep(PAUSA_LETRA)
