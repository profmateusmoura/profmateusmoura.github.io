# Aula 22: Filtro de Média Móvel e Filtro RC
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time, random

ldr = ADC(Pin(34))
ldr.atten(ADC.ATTN_11DB)
ldr.width(ADC.WIDTH_12BIT)
led = Pin(25, Pin.OUT, value=0)

janela_3 = []
janela_10 = []
estado_led = 0

def ler_ldr_ruidoso():
    val = ldr.read() + random.randint(-120, 120)
    return max(0, min(4095, val))

def atualizar_media(janela, valor, tamanho):
    janela.append(valor)
    if len(janela) > tamanho:
        janela.pop(0)
    return sum(janela) // len(janela)

while True:
    bruto = ler_ldr_ruidoso()
    m3 = atualizar_media(janela_3, bruto, 3)
    m10 = atualizar_media(janela_10, bruto, 10)

    if m10 >= 2500:
        estado_led = 1
    elif m10 <= 2000:
        estado_led = 0

    led.value(estado_led)
    print(f"Bruto: {bruto:4d} | Media(3): {m3:4d} | Media(10): {m10:4d} | LED: {estado_led}")
    time.sleep(0.2)
