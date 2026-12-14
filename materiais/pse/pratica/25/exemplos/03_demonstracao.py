# Aula 25: Controle em Malha Fechada (Proporcional P)
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC, PWM
import time

adc_sp = ADC(Pin(34))
adc_pv = ADC(Pin(35))
adc_sp.atten(ADC.ATTN_11DB)
adc_sp.width(ADC.WIDTH_12BIT)
adc_pv.atten(ADC.ATTN_11DB)
adc_pv.width(ADC.WIDTH_12BIT)

atuador = PWM(Pin(25), freq=1000, duty_u16=0)

KP = 2.5   # Ganho proporcional (2.5% de PWM por 1% de erro)

def calcular_p(sp, pv, kp):
    erro = sp - pv
    u = max(0.0, min(100.0, kp * erro))
    return erro, u

t_ctrl = time.ticks_ms()

while True:
    agora = time.ticks_ms()

    # Malha de controle executada com periodo fixo Ts = 200 ms
    if time.ticks_diff(agora, t_ctrl) >= 200:
        t_ctrl = agora
        sp = (adc_sp.read() * 100.0) / 4095
        pv = (adc_pv.read() * 100.0) / 4095

        erro, u_pct = calcular_p(sp, pv, KP)
        duty = int((u_pct / 100.0) * 65535)
        atuador.duty_u16(duty)

        print(f"SP: {sp:5.1f}% | PV: {pv:5.1f}% | Erro: {erro:+5.1f}% | PWM: {u_pct:5.1f}%")
