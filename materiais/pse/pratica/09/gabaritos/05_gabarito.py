# Aula 09: Laço while e Saída PWM
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC, PWM
import time

pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)
pot.width(ADC.WIDTH_12BIT)

chave_hab = Pin(18, Pin.IN, Pin.PULL_UP)   # 0 = Habilitado
alimentador = PWM(Pin(25), freq=1000, duty_u16=0)
alimentador.duty_u16(0)

# 1. Trava de partida segura usando while
pct = (pot.read() * 100) // 4095
while pct > 20:
    print(f"BLOQUEADO ({pct}%): reduza o potenciometro para <= 20%!")
    time.sleep(0.4)
    pct = (pot.read() * 100) // 4095       # Renova a leitura dentro do laco!

print("Partida segura liberada!")

# 2. Operacao continua com zona morta e habilitacao
while True:
    pct = (pot.read() * 100) // 4095
    habilitado = (chave_hab.value() == 0)

    if not habilitado or pct < 20:
        duty = 0
    else:
        duty = int(((pct - 20) / 80) * 65535)

    alimentador.duty_u16(duty)
    print(f"Hab: {habilitado} | Ajuste: {pct:3d}% | duty_u16: {duty:5d}")
    time.sleep(0.15)
