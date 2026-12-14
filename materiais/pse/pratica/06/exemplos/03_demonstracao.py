# Aula 06: Condicionais ( if/elif/else ) e Histerese
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time

sensor_temp = ADC(Pin(34))
sensor_temp.atten(ADC.ATTN_11DB)
sensor_temp.width(ADC.WIDTH_12BIT)

chave_hab = Pin(18, Pin.IN, Pin.PULL_UP)  # 0 = Habilitado, 1 = Desabilitado
exaustor = Pin(25, Pin.OUT, value=0)

estado_exaustor = 0

while True:
    leitura = sensor_temp.read()
    habilitado = (chave_hab.value() == 0)

    if not habilitado:
        estado_exaustor = 0
    else:
        if leitura >= 2400:
            estado_exaustor = 1
        elif leitura <= 1800:
            estado_exaustor = 0
        # Entre 1801 e 2399 mantem estado_exaustor inalterado

    exaustor.value(estado_exaustor)
    print(f"Hab: {habilitado} | Temp(ADC): {leitura:4d} | Exaustor: {estado_exaustor}")
    time.sleep(0.2)
