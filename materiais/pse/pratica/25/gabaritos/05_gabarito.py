# Aula 25: Controle em Malha Fechada (Proporcional P)
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC, PWM
import time, math

adc_sp  = ADC(Pin(34))
adc_ntc = ADC(Pin(35))
adc_sp.atten(ADC.ATTN_11DB)
adc_sp.width(ADC.WIDTH_12BIT)
adc_ntc.atten(ADC.ATTN_11DB)
adc_ntc.width(ADC.WIDTH_12BIT)

sw_hab   = Pin(18, Pin.IN, Pin.PULL_UP)   # 0 = Habilitado
aquecedor = PWM(Pin(25), freq=1000, duty_u16=0)
led_ok    = Pin(26, Pin.OUT, value=0)

KP = 12.0
BETA = 3950
R_FIXO = 10000.0
R0 = 10000.0
T0 = 298.15
VCC = 3.3

def ler_ntc_c():
    vout = adc_ntc.read_uv() / 1_000_000
    if vout <= 0.01 or vout >= (VCC - 0.01):
        return None
    r_ntc = R_FIXO * (vout / (VCC - vout))
    inv_t = (1.0 / T0) + (math.log(r_ntc / R0) / BETA)
    return (1.0 / inv_t) - 273.15

def ler_setpoint_c():
    return 20.0 + (adc_sp.read() * 40.0) / 4095

t_ctrl = time.ticks_ms()

while True:
    agora = time.ticks_ms()

    if time.ticks_diff(agora, t_ctrl) >= 250:
        t_ctrl = agora
        habilitado = (sw_hab.value() == 0)
        sp = ler_setpoint_c()
        pv = ler_ntc_c()

        if not habilitado:
            aquecedor.duty_u16(0)
            led_ok.value(0)
            print("DESABILITADO | Aquecedor: 0.0%")
        elif pv is None:
            aquecedor.duty_u16(0)
            led_ok.value(0)
            print("FALHA SENSOR NTC | Aquecedor desligado por seguranca!")
        else:
            erro = sp - pv
            u_pct = max(0.0, min(100.0, KP * erro))
            aquecedor.duty_u16(int((u_pct / 100.0) * 65535))

            estavel = abs(erro) <= 1.5
            led_ok.value(1 if estavel else 0)
            st = "ESTAVEL" if estavel else "AQUECENDO" if erro > 0 else "ACIMA DO ALVO"

            print(f"SP: {sp:4.1f}C | PV: {pv:4.1f}C | Erro: {erro:+5.1f}C | PWM: {u_pct:5.1f}% | {st}")
