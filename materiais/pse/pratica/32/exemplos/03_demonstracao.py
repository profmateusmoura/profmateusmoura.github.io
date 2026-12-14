# Aula 32: Atuadores: Servo Motor e Ponte H
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC, PWM
import time

pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)
pot.width(ADC.WIDTH_12BIT)

servo = PWM(Pin(25), freq=50, duty_u16=0)
DUTY_MIN = 1638
DUTY_MAX = 8192

def mover_servo(angulo):
    angulo = max(0, min(180, angulo))
    duty = int(DUTY_MIN + (angulo / 180.0) * (DUTY_MAX - DUTY_MIN))
    servo.duty_u16(duty)
    return angulo, duty

t_log = time.ticks_ms()

while True:
    leitura = pot.read()
    ang_alvo = (leitura * 180) // 4095
    ang, duty = mover_servo(ang_alvo)

    agora = time.ticks_ms()
    if time.ticks_diff(agora, t_log) >= 300:
        t_log = agora
        print(f"ADC: {leitura:4d} | Angulo: {ang:3d}° | duty_u16: {duty}")
