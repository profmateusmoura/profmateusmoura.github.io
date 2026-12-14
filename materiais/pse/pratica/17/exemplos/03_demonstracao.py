# Aula 17: Laço while e Saída PWM
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC, PWM
import time

pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)
pot.width(ADC.WIDTH_12BIT)

luminaria = PWM(Pin(25), freq=1000, duty_u16=0)

# Teste de patamares fixos na inicializacao
for pct, duty in [(0, 0), (50, 32768), (100, 65535)]:
    print(f"Teste de patamar: {pct}% (duty={duty})")
    luminaria.duty_u16(duty)
    time.sleep(1)

print("Controle continuo pelo potenciometro iniciado...")

while True:
    leitura = pot.read()                        # 0 a 4095
    duty = int((leitura * 65535) / 4095)        # 0 a 65535
    luminaria.duty_u16(duty)
    pct = (leitura * 100) // 4095
    print(f"ADC: {leitura:4d} | Potencia: {pct:3d}% | duty_u16: {duty:5d}")
    time.sleep(0.15)
