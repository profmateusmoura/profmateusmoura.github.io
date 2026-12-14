# Aula 09: Primeiro Programa e Saídas Digitais
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin
import time

led_a = Pin(25, Pin.OUT, value=0)
led_b = Pin(26, Pin.OUT, value=0)

# 1. Teste de lampadas (executa apenas 1 vez)
print("Teste de lampadas...")
led_a.value(1)
led_b.value(1)
time.sleep(1)

led_a.value(0)
led_b.value(0)
time.sleep(0.5)

# 2. Ciclo continuo de montagem
while True:
    print("Inserir Peca A")
    led_a.value(1)
    led_b.value(0)
    time.sleep(2)

    print("Inserir Peca B")
    led_a.value(0)
    led_b.value(1)
    time.sleep(1.5)

    print("Retirar conjunto")
    led_a.value(0)
    led_b.value(0)
    time.sleep(1)
