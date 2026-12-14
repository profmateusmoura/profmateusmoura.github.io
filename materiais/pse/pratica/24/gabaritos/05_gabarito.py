# Aula 24: Atuadores: Servo Motor e Ponte H
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC, PWM
import time

pot_servo = ADC(Pin(34))
pot_vel   = ADC(Pin(35))
pot_servo.atten(ADC.ATTN_11DB)
pot_servo.width(ADC.WIDTH_12BIT)
pot_vel.atten(ADC.ATTN_11DB)
pot_vel.width(ADC.WIDTH_12BIT)

btn_hor  = Pin(18, Pin.IN, Pin.PULL_UP)
btn_anti = Pin(19, Pin.IN, Pin.PULL_UP)

servo = PWM(Pin(25), freq=50, duty_u16=0)
in1   = Pin(26, Pin.OUT, value=0)
in2   = Pin(27, Pin.OUT, value=0)
ena   = PWM(Pin(14), freq=1000, duty_u16=0)

DUTY_MIN = 1638
DUTY_MAX = 8192

def mover_servo(angulo):
    angulo = max(30, min(150, angulo))   # Limites didaticos; verificar mecanica real
    duty = int(DUTY_MIN + (angulo / 180.0) * (DUTY_MAX - DUTY_MIN))
    servo.duty_u16(duty)
    return angulo

sentido_anterior = 0

def comandar_ponte_h(hor, anti, pct_vel):
    global sentido_anterior
    pct_vel = max(0, min(100, pct_vel))
    sentido = 0 if hor == anti else (1 if hor else -1)
    if sentido != sentido_anterior:
        ena.duty_u16(0)  # Desabilita antes de mudar qualquer direcao
        in1.value(0)
        in2.value(0)
        time.sleep_ms(10)  # Intervalo didatico; driver real exige seu datasheet
        in1.value(1 if sentido == 1 else 0)
        in2.value(1 if sentido == -1 else 0)
        sentido_anterior = sentido
    ena.duty_u16(int(pct_vel * 65535 / 100) if sentido else 0)
    if hor and anti:
        return "CONFLITO (BLOQUEADO)", 0
    return {0: "PARADA", 1: "HORARIO", -1: "ANTI-HORARIO"}[sentido], pct_vel if sentido else 0

t_log = time.ticks_ms()

while True:
    ang_alvo = 30 + (pot_servo.read() * 120) // 4095
    ang_real = mover_servo(ang_alvo)

    pct_vel = (pot_vel.read() * 100) // 4095
    hor  = (btn_hor.value() == 0)
    anti = (btn_anti.value() == 0)

    estado_est, vel_ativa = comandar_ponte_h(hor, anti, pct_vel)

    agora = time.ticks_ms()
    if time.ticks_diff(agora, t_log) >= 500:
        t_log = agora
        print(f"Servo: {ang_real:3d}° | Esteira: {estado_est:20s} | Vel: {vel_ativa:3d}%")
