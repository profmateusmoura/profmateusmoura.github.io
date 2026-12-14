# Aula 29: Temporização Não Bloqueante ( ticks_ms )
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time

pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)
pot.width(ADC.WIDTH_12BIT)
btn_emerg = Pin(18, Pin.IN, Pin.PULL_UP)

led_verde = Pin(25, Pin.OUT, value=0)
led_azul  = Pin(26, Pin.OUT, value=0)
led_verm  = Pin(27, Pin.OUT, value=0)

t_verde = time.ticks_ms()
t_azul  = time.ticks_ms()
t_tel   = time.ticks_ms()

est_verde = 0
est_azul  = 0

print("Painel multitarefa iniciado (0% time.sleep).")

while True:
    agora = time.ticks_ms()
    emergencia = (btn_emerg.value() == 0)

    if emergencia:
        led_verde.value(0)
        led_azul.value(0)
        led_verm.value(1)
    else:
        led_verm.value(0)

        # Tarefa 1: Heartbeat (500 ms)
        if time.ticks_diff(agora, t_verde) >= 500:
            t_verde = agora
            est_verde = 1 - est_verde
            led_verde.value(est_verde)

        # Tarefa 2: Bomba auxiliar (1200 ms)
        if time.ticks_diff(agora, t_azul) >= 1200:
            t_azul = agora
            est_azul = 1 - est_azul
            led_azul.value(est_azul)

    # Tarefa 3: Telemetria periodica (2000 ms) - roda mesmo em emergencia
    if time.ticks_diff(agora, t_tel) >= 2000:
        t_tel = agora
        volts = pot.read_uv() / 1_000_000
        status = "EMERGENCIA" if emergencia else "OPERANDO"
        print(f"[{agora:7d} ms] Status: {status:10s} | Sensor: {volts:.2f} V")
