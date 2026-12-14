# Aula 11: Funções, Parâmetros, Retorno e Escopo
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time

pot_d1 = ADC(Pin(34))
pot_d2 = ADC(Pin(35))
pot_d1.atten(ADC.ATTN_11DB)
pot_d1.width(ADC.WIDTH_12BIT)
pot_d2.atten(ADC.ATTN_11DB)
pot_d2.width(ADC.WIDTH_12BIT)

# 1. Aquisicao
def ler_diametro_mm(canal_adc):
    bruto = canal_adc.read()
    diametro = 20 + (bruto * 180) // 4095   # 20 a 200 mm
    return diametro

# 2. Processamento
def calcular_relacao(d1, d2):
    return d2 / d1

def tipo_transmissao(relacao):
    if relacao < 0.95:
        return "MULTIPLICADORA (mais velocidade)"
    elif relacao <= 1.05:
        return "DIRETA (1:1)"
    else:
        return "REDUTORA (mais torque)"

# 3. Programa principal limpo
while True:
    d1 = ler_diametro_mm(pot_d1)
    d2 = ler_diametro_mm(pot_d2)
    rel = calcular_relacao(d1, d2)
    tipo = tipo_transmissao(rel)

    print(f"D1: {d1:3d}mm | D2: {d2:3d}mm | Relacao i={rel:.2f} -> {tipo}")
    time.sleep(0.3)
