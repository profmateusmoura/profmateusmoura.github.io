# Aula 34: Controle PI e PID Básico com Anti-Windup
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC, PWM
import time

adc_sp  = ADC(Pin(34))
adc_pv  = ADC(Pin(35))
adc_sp.atten(ADC.ATTN_11DB)
adc_sp.width(ADC.WIDTH_12BIT)
adc_pv.atten(ADC.ATTN_11DB)
adc_pv.width(ADC.WIDTH_12BIT)

btn_rst = Pin(18, Pin.IN, Pin.PULL_UP)
atuador = PWM(Pin(25), freq=1000, duty_u16=0)

KP = 1.5
KI = 0.6
TS_MS = 250
DT = TS_MS / 1000.0
I_LIMITE = 80.0     # Limite anti-windup (em % de contribuicao integral)

integral = 0.0
t_ctrl = time.ticks_ms()

while True:
    if btn_rst.value() == 0:
        integral = 0.0

    agora = time.ticks_ms()
    if time.ticks_diff(agora, t_ctrl) >= TS_MS:
        dt_s = time.ticks_diff(agora, t_ctrl) / 1000.0
        t_ctrl = agora
        sp = (adc_sp.read() * 100.0) / 4095
        pv = (adc_pv.read() * 100.0) / 4095

        erro = sp - pv
        p = KP * erro

        # Integral com anti-windup direto no termo I
        integral += KI * erro * dt_s
        integral = max(-I_LIMITE, min(I_LIMITE, integral))

        u_pct = max(0.0, min(100.0, p + integral))
        atuador.duty_u16(int((u_pct / 100.0) * 65535))

        print(f"SP:{sp:5.1f} | PV:{pv:5.1f} | Err:{erro:+5.1f} | P:{p:+5.1f} | I:{integral:+5.1f} | PWM:{u_pct:5.1f}%")
