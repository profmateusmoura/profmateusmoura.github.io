# Aula 10: Intertravamento e Prioridade de Emergência
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin
import time

btn_avanca = Pin(18, Pin.IN, Pin.PULL_UP)
btn_recua  = Pin(19, Pin.IN, Pin.PULL_UP)
sw_emerg   = Pin(21, Pin.IN, Pin.PULL_UP)

rele_avanca = Pin(25, Pin.OUT, value=0)
rele_recua  = Pin(26, Pin.OUT, value=0)
led_alarme  = Pin(27, Pin.OUT, value=0)

while True:
    emerg  = (sw_emerg.value() == 0)
    avanca = (btn_avanca.value() == 0)
    recua  = (btn_recua.value() == 0)

    if emerg:                              # 1a prioridade: Emergencia
        rele_avanca.value(0)
        rele_recua.value(0)
        led_alarme.value(1)
        status = "EMERGENCIA"
    elif avanca and recua:                 # 2a prioridade: Intertravamento
        rele_avanca.value(0)
        rele_recua.value(0)
        led_alarme.value(0)
        status = "CONFLITO (BLOQUEADO)"
    elif avanca:                           # 3a prioridade: Avanca
        rele_recua.value(0)  # Primeiro desliga o sentido oposto
        rele_avanca.value(1)
        led_alarme.value(0)
        status = "AVANCANDO"
    elif recua:                            # 4a prioridade: Recua
        rele_avanca.value(0)
        rele_recua.value(1)
        led_alarme.value(0)
        status = "RECUANDO"
    else:                                  # Repouso
        rele_avanca.value(0)
        rele_recua.value(0)
        led_alarme.value(0)
        status = "PARADO"

    print(f"Status: {status}")
    time.sleep(0.15)
