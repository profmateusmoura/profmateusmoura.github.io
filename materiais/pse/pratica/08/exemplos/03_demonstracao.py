# Aula 08: Seleção de Modos e Laço for
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin
import time

led_aviso = Pin(25, Pin.OUT, value=0)
led_erro = Pin(26, Pin.OUT, value=0)
buzzer = Pin(27, Pin.OUT, value=0)

while True:
    print("\n--- SELETOR DE AVISOS ---")
    print("1: Alerta Leve | 2: Emergencia | 3: Fim de Ciclo")
    op = input("Digite o modo: ")

    if op == "1":
        for i in range(2):
            led_aviso.value(1); buzzer.value(1); time.sleep(0.2)
            led_aviso.value(0); buzzer.value(0); time.sleep(0.2)

    elif op == "2":
        for i in range(5):
            led_aviso.value(1); buzzer.value(1); time.sleep(0.1)
            led_aviso.value(0); buzzer.value(0); time.sleep(0.1)

    elif op == "3":
        led_aviso.value(1); buzzer.value(1); time.sleep(0.8)
        led_aviso.value(0); buzzer.value(0)

    else:
        print("Opcao invalida! Tente 1, 2 ou 3.")
        for i in range(3):
            led_erro.value(1); time.sleep(0.15)
            led_erro.value(0); time.sleep(0.15)
