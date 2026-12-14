# Aula 15: Filtro de Mediana e Rejeição de Outliers
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time

sensor = ADC(Pin(34))
sensor.atten(ADC.ATTN_11DB)
sensor.width(ADC.WIDTH_12BIT)

btn_pico = Pin(18, Pin.IN, Pin.PULL_UP)
led_mediana = Pin(25, Pin.OUT, value=0)
led_media = Pin(26, Pin.OUT, value=0)

TAMANHO = 5
LIMIAR = 2500
janela = []

def ler_com_pico():
    if btn_pico.value() == 0:
        return 4095
    return sensor.read()

def calcular_media(lista):
    return sum(lista) // len(lista)

def calcular_mediana(lista):
    ordenada = sorted(lista)
    return ordenada[len(ordenada) // 2]

while True:
    bruto = ler_com_pico()
    janela.append(bruto)
    if len(janela) > TAMANHO:
        janela.pop(0)

    media = calcular_media(janela)
    mediana = calcular_mediana(janela)

    alarme_media = 1 if media >= LIMIAR else 0
    alarme_mediana = 1 if mediana >= LIMIAR else 0

    led_media.value(alarme_media)
    led_mediana.value(alarme_mediana)

    print(f"Bruto: {bruto:4d} | Media: {media:4d} (Alm={alarme_media}) | "
          f"Mediana: {mediana:4d} (Alm={alarme_mediana})")
    time.sleep(0.25)
