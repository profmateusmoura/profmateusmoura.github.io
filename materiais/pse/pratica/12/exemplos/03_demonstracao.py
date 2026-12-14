# Aula 12: Entrada Analógica (ADC1) e Console
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time

PINO_REGUA = 34
regua = ADC(Pin(PINO_REGUA))
regua.atten(ADC.ATTN_11DB)   # Faixa completa: 0 V a 3,3 V

print("Diagnostico da regua de curso iniciado...")

while True:
    leitura = regua.read()   # 0 a 4095
    print(f"Leitura bruta (GPIO {PINO_REGUA}): {leitura:4d}")
    time.sleep(0.2)
