# Aula 15: Filtro de Mediana e Rejeição de Outliers
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time

sensor = ADC(Pin(34))
sensor.atten(ADC.ATTN_11DB)
sensor.width(ADC.WIDTH_12BIT)
btn_pico = Pin(18, Pin.IN, Pin.PULL_UP)

TAMANHO = 5
janela = []

def ler_sensor_com_falha():
    if btn_pico.value() == 0:    # Simula pico eletrico de 4095
        return 4095
    return sensor.read()

def calcular_mediana(lista):
    ordenada = sorted(lista)
    return ordenada[len(ordenada) // 2]

while True:
    bruto = ler_sensor_com_falha()
    janela.append(bruto)
    if len(janela) > TAMANHO:
        janela.pop(0)

    media = sum(janela) // len(janela)
    mediana = calcular_mediana(janela)

    print(f"Bruto: {bruto:4d} | Media(5): {media:4d} | Mediana(5): {mediana:4d}")
    time.sleep(0.25)
