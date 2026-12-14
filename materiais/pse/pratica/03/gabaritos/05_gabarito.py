# Aula 03: Entradas Digitais, Pull-down e Pin.PULL_UP
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin
import time

pedal = Pin(18, Pin.IN)                 # Pull-down: pressionado = 1
sensor = Pin(19, Pin.IN, Pin.PULL_UP)   # Pull-up: acionado = 0

led_pedal = Pin(25, Pin.OUT, value=0)
led_sensor = Pin(26, Pin.OUT, value=0)

while True:
    bruto_pedal = pedal.value()
    bruto_sensor = sensor.value()

    # Normalizando para logica ativa = 1
    pedal_ativo = bruto_pedal
    sensor_ativo = int(not bruto_sensor)   # Inverte o 0 para 1

    led_pedal.value(pedal_ativo)
    led_sensor.value(sensor_ativo)

    print("Bruto(P,S):", bruto_pedal, bruto_sensor,
          "| Ativo(P,S):", pedal_ativo, sensor_ativo)
    time.sleep(0.2)
