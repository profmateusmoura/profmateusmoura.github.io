# Aula 30: Máquina de Estados Finitos (FSM)
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin
import time

btn_ini = Pin(18, Pin.IN, Pin.PULL_UP)
btn_rst = Pin(19, Pin.IN, Pin.PULL_UP)
sw_emg  = Pin(21, Pin.IN, Pin.PULL_UP)

valv_ent = Pin(25, Pin.OUT, value=0)
motor    = Pin(26, Pin.OUT, value=0)
valv_sai = Pin(27, Pin.OUT, value=0)
alarme   = Pin(14, Pin.OUT, value=0)

REPOUSO    = "REPOUSO"
ENCHENDO   = "ENCHENDO"
MISTURANDO = "MISTURANDO"
DRENANDO   = "DRENANDO"
EMERGENCIA = "EMERGENCIA"

estado = REPOUSO
t_estado = time.ticks_ms()

def ir_para(novo):
    global estado, t_estado
    if novo != estado:
        print(f"[FSM] {estado} -> {novo}")
        estado = novo
        t_estado = time.ticks_ms()

def definir_saidas(ent, mot, sai, alm):
    valv_ent.value(ent)
    motor.value(mot)
    valv_sai.value(sai)
    alarme.value(alm)

print("Misturador pronto no estado:", estado)

while True:
    agora = time.ticks_ms()
    decorrido = time.ticks_diff(agora, t_estado)

    iniciar = (btn_ini.value() == 0)
    reset   = (btn_rst.value() == 0)
    emerg   = (sw_emg.value() == 0)

    # Prioridade global: emergencia vence qualquer estado
    if emerg and estado != EMERGENCIA:
        ir_para(EMERGENCIA)

    if estado == EMERGENCIA:
        definir_saidas(0, 0, 0, 1)
        if not emerg and reset:
            ir_para(REPOUSO)

    elif estado == REPOUSO:
        definir_saidas(0, 0, 0, 0)
        if iniciar:
            ir_para(ENCHENDO)

    elif estado == ENCHENDO:
        definir_saidas(1, 0, 0, 0)
        if decorrido >= 3000:
            ir_para(MISTURANDO)

    elif estado == MISTURANDO:
        definir_saidas(0, 1, 0, 0)
        if decorrido >= 4000:
            ir_para(DRENANDO)

    elif estado == DRENANDO:
        definir_saidas(0, 0, 1, 0)
        if decorrido >= 3000:
            ir_para(REPOUSO)
