# Aula 23: Interrupções de Hardware ( Pin.irq ) e Flags
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, disable_irq, enable_irq
import micropython
micropython.alloc_emergency_exception_buf(100)
import time

btn_pulso = Pin(18, Pin.IN, Pin.PULL_UP)
btn_rst   = Pin(19, Pin.IN, Pin.PULL_UP)
led_ok    = Pin(25, Pin.OUT, value=0)
led_fast  = Pin(26, Pin.OUT, value=0)

FUROS_POR_VOLTA = 4
pulsos_janela = 0
pulsos_total  = 0
ultimo_pulso  = 0

def isr_pulso(pino):
    global pulsos_janela, pulsos_total, ultimo_pulso
    agora = time.ticks_ms()
    if time.ticks_diff(agora, ultimo_pulso) >= 40:   # Debounce sem sleep
        ultimo_pulso = agora
        pulsos_janela += 1
        pulsos_total = (pulsos_total + 1) % 1000000000  # Contador limitado

btn_pulso.irq(trigger=Pin.IRQ_FALLING, handler=isr_pulso)

t_janela = time.ticks_ms()
ant_rst = 1
led_ok.value(1)

print("Tacometro por IRQ iniciado (4 furos/volta)...")

while True:
    agora = time.ticks_ms()

    # Calculo de velocidade a cada 1000 ms (nao bloqueante)
    if time.ticks_diff(agora, t_janela) >= 1000:
        dt_ms = time.ticks_diff(agora, t_janela)
        t_janela = agora
        estado_irq = disable_irq()
        p_1s = pulsos_janela
        pulsos_janela = 0
        total = pulsos_total
        enable_irq(estado_irq)

        rpm = p_1s * 60000 / (FUROS_POR_VOLTA * dt_ms)

        if rpm >= 60:
            led_ok.value(0)
            led_fast.value(1)
            alerta = " [SOBREVELOCIDADE]"
        else:
            led_ok.value(1)
            led_fast.value(0)
            alerta = ""

        print(f"Pulsos/s: {p_1s:2d} | Velocidade: {rpm:5.1f} RPM | Total: {total}{alerta}")

    # Reset do acumulador total
    atual_rst = btn_rst.value()
    if atual_rst == 0 and ant_rst == 1:
        estado_irq = disable_irq()
        pulsos_total = 0
        enable_irq(estado_irq)
        print("Contador total zerado.")
    ant_rst = atual_rst
