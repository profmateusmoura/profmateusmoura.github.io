# Aula 13: Operadores, Conversão de Escala e Limites
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time

pot_bateria = ADC(Pin(34))
pot_bateria.atten(ADC.ATTN_11DB)
pot_bateria.width(ADC.WIDTH_12BIT)

MAX_MINUTOS = 300

while True:
    bruto = pot_bateria.read()                     # 0 a 4095
    total_min = (bruto * MAX_MINUTOS) // 4095      # 0 a 300 min (inteiro)

    horas = total_min // 60
    minutos = total_min % 60
    bateria_baixa = (total_min < 30)

    print(f"ADC: {bruto:4d} | Autonomia: {horas}h {minutos:02d}min | Baixa? {bateria_baixa}")
    time.sleep(0.3)
