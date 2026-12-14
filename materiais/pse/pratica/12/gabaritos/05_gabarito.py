# Aula 12: Entrada Analógica (ADC1) e Console
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time

PINO_X = 34
PINO_Y = 35
PINO_BTN = 18

eixo_x = ADC(Pin(PINO_X))
eixo_y = ADC(Pin(PINO_Y))
eixo_x.atten(ADC.ATTN_11DB)
eixo_x.width(ADC.WIDTH_12BIT)
eixo_y.atten(ADC.ATTN_11DB)
eixo_y.width(ADC.WIDTH_12BIT)

botao = Pin(PINO_BTN, Pin.IN, Pin.PULL_UP)

print("Diagnostico de Joystick (X, Y e SEL) iniciado...")

while True:
    x = eixo_x.read()
    y = eixo_y.read()
    btn = botao.value()

    print(f"X: {x:4d} | Y: {y:4d} | Botao (PULL_UP): {btn}")
    time.sleep(0.2)
