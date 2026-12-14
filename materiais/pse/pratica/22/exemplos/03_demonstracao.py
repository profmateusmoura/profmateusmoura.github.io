# Aula 22: Máquina de Estados Finitos (FSM)
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin
import time

btn_carro = Pin(18, Pin.IN, Pin.PULL_UP)
led_verm  = Pin(25, Pin.OUT, value=0)
led_amar  = Pin(26, Pin.OUT, value=0)
led_verd  = Pin(27, Pin.OUT, value=0)

FECHADA  = "FECHADA"
ABRINDO  = "ABRINDO"
ABERTA   = "ABERTA"
FECHANDO = "FECHANDO"

estado = FECHADA
t_estado = time.ticks_ms()

def ir_para(novo):
    global estado, t_estado
    print(f"[FSM] {estado} -> {novo}")
    estado = novo
    t_estado = time.ticks_ms()

print("Cancela iniciada no estado:", estado)

while True:
    agora = time.ticks_ms()
    decorrido = time.ticks_diff(agora, t_estado)
    carro = (btn_carro.value() == 0)

    if estado == FECHADA:
        led_verm.value(1); led_amar.value(0); led_verd.value(0)
        if carro:
            ir_para(ABRINDO)

    elif estado == ABRINDO:
        led_verm.value(0); led_amar.value(1); led_verd.value(0)
        if decorrido >= 1500:
            ir_para(ABERTA)

    elif estado == ABERTA:
        led_verm.value(0); led_amar.value(0); led_verd.value(1)
        if carro:
            t_estado = agora               # Renova tempo de permanencia aberta
        elif decorrido >= 3000:
            ir_para(FECHANDO)

    elif estado == FECHANDO:
        led_verm.value(0); led_amar.value(1); led_verd.value(0)
        if carro:
            ir_para(ABRINDO)               # Seguranca antiesmagamento!
        elif decorrido >= 1500:
            ir_para(FECHADA)
