# Aula 14: Condicionais ( if/elif/else ) e Histerese
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time

ldr = ADC(Pin(34))
ldr.atten(ADC.ATTN_11DB)
ldr.width(ADC.WIDTH_12BIT)

chave_modo = Pin(18, Pin.IN, Pin.PULL_UP)  # 0 = MANUAL, 1 = AUTO
lampada = Pin(25, Pin.OUT, value=0)

estado_luz = 0

while True:
    leitura = ldr.read()
    modo_manual = (chave_modo.value() == 0)

    if modo_manual:
        estado_luz = 1
        texto_modo = "MANUAL"
    else:
        texto_modo = "AUTO"
        if leitura >= 2500:       # Escureceu
            estado_luz = 1
        elif leitura <= 1500:     # Clareou
            estado_luz = 0

    lampada.value(estado_luz)
    print(f"Modo: {texto_modo:6s} | LDR(ADC): {leitura:4d} | Lampada: {estado_luz}")
    time.sleep(0.2)
