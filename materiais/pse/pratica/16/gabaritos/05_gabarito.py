# Aula 16: Seleção de Modos e Laço for
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin
import time

valv_a = Pin(25, Pin.OUT, value=0)
valv_b = Pin(26, Pin.OUT, value=0)
led_err = Pin(27, Pin.OUT, value=0)

while True:
    print("\n=== TESTE DE VALVULAS ===")
    print("A: Canal A | B: Canal B | C: Teste Completo")
    op = input("Comando: ").strip().upper()

    if op == "A":
        for i in range(1, 4):
            print(f"Valvula A - acionamento {i}/3")
            valv_a.value(1); time.sleep(0.4)
            valv_a.value(0); time.sleep(0.3)

    elif op == "B":
        for i in range(1, 4):
            print(f"Valvula B - acionamento {i}/3")
            valv_b.value(1); time.sleep(0.4)
            valv_b.value(0); time.sleep(0.3)

    elif op == "C":
        for ciclo in range(1, 5):
            print(f"Teste completo - ciclo {ciclo}/4")
            valv_a.value(1); valv_b.value(0); time.sleep(0.4)
            valv_a.value(0); time.sleep(0.2)
            valv_b.value(1); time.sleep(0.4)
            valv_b.value(0); time.sleep(0.2)

    else:
        print("Comando invalido!")
        for i in range(2):
            led_err.value(1); time.sleep(0.2)
            led_err.value(0); time.sleep(0.2)
