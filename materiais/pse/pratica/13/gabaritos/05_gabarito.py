# Aula 13: Operadores, Conversão de Escala e Limites
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time

pot_larg = ADC(Pin(34))
pot_alt = ADC(Pin(35))
pot_larg.atten(ADC.ATTN_11DB)
pot_larg.width(ADC.WIDTH_12BIT)
pot_alt.atten(ADC.ATTN_11DB)
pot_alt.width(ADC.WIDTH_12BIT)

AREA_MINIMA = 100

while True:
    largura = (pot_larg.read() * 20) // 4095
    altura = (pot_alt.read() * 15) // 4095
    area = largura * altura

    abaixo = (area < AREA_MINIMA)
    no_limite = (area == AREA_MINIMA)
    aprovada = (area >= AREA_MINIMA)

    print(f"L:{largura:2d}cm x A:{altura:2d}cm = {area:3d}cm2 | "
          f"Abaixo:{abaixo} | Limite:{no_limite} | Aprovada:{aprovada}")
    time.sleep(0.3)
