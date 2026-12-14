# Aula 09: Primeiro Programa e Saídas Digitais
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin
import time

led_status = Pin(25, Pin.OUT, value=0)

# --- INICIALIZACAO (executa 1 vez ao energizar ou reiniciar) ---
print("Autoteste inicial...")
led_status.value(1)
time.sleep(2)
led_status.value(0)
time.sleep(0.5)
print("Maquina pronta! Iniciando operacao.")

# --- CICLO CONTINUO ---
while True:
    led_status.value(1)
    time.sleep(0.3)
    led_status.value(0)
    time.sleep(0.7)
