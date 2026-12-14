# Aula 11: Entradas Digitais, Pull-down e Pin.PULL_UP
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin
import time

btn_pd = Pin(18, Pin.IN)               # Pull-down externo (10k ao GND)
btn_pu = Pin(19, Pin.IN, Pin.PULL_UP)  # Pull-up interno (botao ao GND)

led_pd = Pin(25, Pin.OUT, value=0)
led_pu = Pin(26, Pin.OUT, value=0)

while True:
    val_pd = btn_pd.value()
    val_pu = btn_pu.value()

    # Cada LED espelha diretamente o valor lido no pino
    led_pd.value(val_pd)
    led_pu.value(val_pu)

    print("Pull-down:", val_pd, "| PULL_UP:", val_pu)
    time.sleep(0.2)
