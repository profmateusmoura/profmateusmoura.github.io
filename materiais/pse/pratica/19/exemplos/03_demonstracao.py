# Aula 19: Dicionários ( dict ), Busca e Buffer Circular
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time

sensor = ADC(Pin(34))
sensor.atten(ADC.ATTN_11DB)
sensor.width(ADC.WIDTH_12BIT)
btn_insp = Pin(18, Pin.IN, Pin.PULL_UP)

N = 5
buffer = [None] * N
idx = 0
seq = 0

def gravar_amostra(valor):
    global idx, seq
    seq += 1
    buffer[idx] = {"id": seq, "adc": valor}
    idx = (idx + 1) % N

def imprimir_cronologico():
    print("\n--- ULTIMAS 5 AMOSTRAS (CRONOLOGICO) ---")
    for i in range(N):
        pos = (idx + i) % N
        reg = buffer[pos]
        if reg is not None:
            print(f"ID #{reg['id']:03d} | ADC: {reg['adc']:4d}")
    print("----------------------------------------\n")

while True:
    gravar_amostra(sensor.read())

    if btn_insp.value() == 0:
        imprimir_cronologico()
        time.sleep_ms(300)

    time.sleep(0.5)
