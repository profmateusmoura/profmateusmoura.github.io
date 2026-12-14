# Aula 18: Intertravamento e Prioridade de Emergência
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin
import time

btn_abrir  = Pin(18, Pin.IN, Pin.PULL_UP)
btn_fechar = Pin(19, Pin.IN, Pin.PULL_UP)
sw_emerg   = Pin(21, Pin.IN, Pin.PULL_UP)
sw_fim_ab  = Pin(22, Pin.IN, Pin.PULL_UP)

motor_abrir  = Pin(25, Pin.OUT, value=0)
motor_fechar = Pin(26, Pin.OUT, value=0)
led_alarme   = Pin(27, Pin.OUT, value=0)

while True:
    emerg  = (sw_emerg.value() == 0)
    abrir  = (btn_abrir.value() == 0)
    fechar = (btn_fechar.value() == 0)
    fim_ab = (sw_fim_ab.value() == 0)

    if emerg:
        motor_abrir.value(0)
        motor_fechar.value(0)
        led_alarme.value(1)
        status = "EMERGENCIA ATIVA"
    elif abrir and fechar:
        motor_abrir.value(0)
        motor_fechar.value(0)
        led_alarme.value(0)
        status = "CONFLITO (INTERTRAVADO)"
    elif abrir and not fim_ab:
        motor_fechar.value(0)  # Primeiro desliga o sentido oposto
        motor_abrir.value(1)
        led_alarme.value(0)
        status = "ABRINDO PORTAO"
    elif abrir and fim_ab:
        motor_abrir.value(0)
        motor_fechar.value(0)
        led_alarme.value(0)
        status = "BLOQUEADO: FIM DE CURSO ABERTO"
    elif fechar:
        motor_abrir.value(0)
        motor_fechar.value(1)
        led_alarme.value(0)
        status = "FECHANDO PORTAO"
    else:
        motor_abrir.value(0)
        motor_fechar.value(0)
        led_alarme.value(0)
        status = "PARADO"

    print(f"Status: {status}")
    time.sleep(0.15)
