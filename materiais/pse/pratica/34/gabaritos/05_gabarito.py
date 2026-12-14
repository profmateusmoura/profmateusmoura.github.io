# Aula 34: Controle PI e PID Básico com Anti-Windup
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

sw_hab    = Pin(18, Pin.IN, Pin.PULL_UP)   # 0 = Habilitado
aquecedor = PWM(Pin(25), freq=1000, duty_u16=0)
led_ok    = Pin(26, Pin.OUT, value=0)

# Parametros PID
KP = 10.0
KI = 1.5
KD = 2.0
TS_MS = 250
DT = TS_MS / 1000.0
I_MAX = 50.0

# Constantes NTC
BETA = 3950
R_FIXO = 10000.0
R0 = 10000.0
T0 = 298.15
VCC = 3.3

termo_i = 0.0
erro_ant = 0.0
t_ctrl = time.ticks_ms()

def ler_ntc_c():
    vout = adc_ntc.read_uv() / 1_000_000
    if vout <= 0.01 or vout >= (VCC - 0.01):
        return None
    r_ntc = R_FIXO * (vout / (VCC - vout))
    inv_t = (1.0 / T0) + (math.log(r_ntc / R0) / BETA)
    return (1.0 / inv_t) - 273.15

def ler_setpoint_c():
    return 20.0 + (adc_sp.read() * 40.0) / 4095

while True:
    agora = time.ticks_ms()

    if time.ticks_diff(agora, t_ctrl) >= TS_MS:
        dt_s = time.ticks_diff(agora, t_ctrl) / 1000.0
        t_ctrl = agora
        habilitado = (sw_hab.value() == 0)
        sp = ler_setpoint_c()
        pv = ler_ntc_c()

        if not habilitado or pv is None:
            termo_i = 0.0
            erro_ant = 0.0
            aquecedor.duty_u16(0)
            led_ok.value(0)
            msg = "DESABILITADO" if not habilitado else "FALHA NTC"
            print(f"{msg} | Integral zerada | PWM: 0.0%")
        else:
            erro = sp - pv

            # P
            termo_p = KP * erro

            # I com Anti-Windup
            termo_i += KI * erro * dt_s
            termo_i = max(-I_MAX, min(I_MAX, termo_i))

            # D
            termo_d = KD * ((erro - erro_ant) / dt_s)
            erro_ant = erro

            # Saida saturada
            u_pct = max(0.0, min(100.0, termo_p + termo_i + termo_d))
            aquecedor.duty_u16(int((u_pct / 100.0) * 65535))
            led_ok.value(1 if abs(erro) <= 1.0 else 0)

            print(f"SP:{sp:4.1f}C | PV:{pv:4.1f}C | P:{termo_p:+5.1f} | "
                  f"I:{termo_i:+5.1f} | D:{termo_d:+5.1f} | PWM:{u_pct:5.1f}%")
