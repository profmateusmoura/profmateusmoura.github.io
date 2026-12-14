# Aula 12: Divisor de Tensão e adc.read_uv()
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time

adc_bat = ADC(Pin(34))
adc_ref = ADC(Pin(35))
adc_bat.atten(ADC.ATTN_11DB)
adc_bat.width(ADC.WIDTH_12BIT)
adc_ref.atten(ADC.ATTN_11DB)
adc_ref.width(ADC.WIDTH_12BIT)

R1 = 22000
R2 = 3300

def ler_volts(canal_adc):
    return canal_adc.read_uv() / 1_000_000

def recuperar_vin(vout, r1, r2):
    return vout * ((r1 + r2) / r2)

def status_bateria(vin):
    if vin < 10.5:
        return "DESCARREGADA"
    elif vin <= 13.0:
        return "NORMAL"
    else:
        return "SOBRETENSAO"

while True:
    v_ref = ler_volts(adc_ref)
    v_out = ler_volts(adc_bat)
    v_bat = recuperar_vin(v_out, R1, R2)
    st = status_bateria(v_bat)

    print(f"Ref(10k/10k): {v_ref:.2f}V | Vout: {v_out:.2f}V | Bateria: {v_bat:5.2f}V [{st}]")
    time.sleep(0.3)
