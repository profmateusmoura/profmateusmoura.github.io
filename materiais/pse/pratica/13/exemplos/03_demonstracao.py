# Aula 13: Listas ( list ), Índices e Extremos
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time

sensor = ADC(Pin(34))
sensor.atten(ADC.ATTN_11DB)
sensor.width(ADC.WIDTH_12BIT)
btn_medir = Pin(18, Pin.IN, Pin.PULL_UP)

TOTAL_PONTOS = 5
alturas = [0.0] * TOTAL_PONTOS
idx = 0
ant_btn = 1

def ler_altura_mm():
    return (sensor.read() * 100.0) / 4095

print("Nivelamento de mesa: ajuste o potenciometro e clique em MEDIR (5 pontos).")

while True:
    atual = btn_medir.value()

    if atual == 0 and ant_btn == 1:
        if idx < TOTAL_PONTOS:
            valor = round(ler_altura_mm(), 1)
            alturas[idx] = valor
            idx += 1
            print(f"Ponto {idx}/{TOTAL_PONTOS} registrado: {valor} mm")

            if idx == TOTAL_PONTOS:
                menor = min(alturas)
                maior = max(alturas)
                desnivel = maior - menor
                print("\n=== RELATORIO DE NIVELAMENTO ===")
                print("Leituras (mm):", alturas)
                print(f"Min: {menor:.1f} | Max: {maior:.1f} | Desnivel: {desnivel:.1f} mm\n")
        else:
            print("Medicao concluida! Reinicie para nova afericao.")
        time.sleep_ms(50)

    ant_btn = atual
    time.sleep_ms(10)
