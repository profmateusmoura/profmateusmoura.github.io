# Aula 16: Linearização de NTC 10k e Comparação de Medidas
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time, math

ntc = ADC(Pin(34))
ntc.atten(ADC.ATTN_11DB)
ntc.width(ADC.WIDTH_12BIT)

BETA = 3950
R_FIXO = 10000.0
R0 = 10000.0
T0 = 298.15
VCC = 3.3

def ler_temp_ntc():
    vout = ntc.read_uv() / 1_000_000
    if vout <= 0.01 or vout >= (VCC - 0.01):
        return None
    r_ntc = R_FIXO * (vout / (VCC - vout))
    inv_t = (1.0 / T0) + (math.log(r_ntc / R0) / BETA)
    return (1.0 / inv_t) - 273.15

while True:
    t_c = ler_temp_ntc()
    if t_c is not None:
        print(f"NTC 10k: {t_c:6.2f} °C")
    else:
        print("ERRO: Leitura fora da faixa (curto ou fio solto)!")
    time.sleep(0.5)
