# Aula 07: Detecção de Borda e Debounce
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin
import time

btn_captura = Pin(19, Pin.IN, Pin.PULL_UP)
led_camera = Pin(25, Pin.OUT, value=0)

anterior = 1
fotos = 0

print("Camera pronta. Pressione o botao para capturar.")

while True:
    atual = btn_captura.value()

    if atual == 0 and anterior == 1:    # Borda de descida
        fotos += 1
        print(f"Captura #{fotos} realizada!")
        led_camera.value(1)
        time.sleep_ms(150)              # Pulso de flash + debounce
        led_camera.value(0)

    anterior = atual
    time.sleep_ms(20)                   # Pequena pausa de estabilidade
