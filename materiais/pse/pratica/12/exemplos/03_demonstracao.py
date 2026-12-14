# Aula 12: Divisor de Tensão e adc.read_uv()
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time

canal = ADC(Pin(34))
canal.atten(ADC.ATTN_11DB)
canal.width(ADC.WIDTH_12BIT)

while True:
    bruto = canal.read()
    v_bruto = (bruto * 3.3) / 4095
    v_calibrado = canal.read_uv() / 1_000_000
    diff_mv = (v_calibrado - v_bruto) * 1000

    print(f"Bruto: {v_bruto:.3f}V | read_uv(): {v_calibrado:.3f}V | Dif: {diff_mv:+.1f} mV")
    time.sleep(0.3)
