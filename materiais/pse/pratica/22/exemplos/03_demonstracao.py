# Aula 22: Filtro de Média Móvel e Filtro RC
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time, random

pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)
pot.width(ADC.WIDTH_12BIT)

janela = []
TAMANHO = 5

def ler_com_ruido():
    val = pot.read() + random.randint(-90, 90)
    return max(0, min(4095, val))

while True:
    bruto = ler_com_ruido()
    janela.append(bruto)
    if len(janela) > TAMANHO:
        janela.pop(0)

    filtrado = sum(janela) // len(janela)
    print(f"Bruto(ruido): {bruto:4d} | Filtrado(N={TAMANHO}): {filtrado:4d}")
    time.sleep(0.2)
