# Aula 15: Detecção de Borda e Debounce
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin
import time

btn_peca = Pin(19, Pin.IN, Pin.PULL_UP)
btn_reset = Pin(18, Pin.IN, Pin.PULL_UP)

led_verde = Pin(25, Pin.OUT, value=0)
led_verm = Pin(26, Pin.OUT, value=0)
buzzer = Pin(27, Pin.OUT, value=0)

META_LOTE = 5
contagem = 0
ant_peca = 1
ant_reset = 1

led_verde.value(1)
led_verm.value(0)
print("Sistema pronto. Lote: 0/5")

while True:
    atual_peca = btn_peca.value()
    atual_reset = btn_reset.value()

    # Borda de descida no botao PECA
    if atual_peca == 0 and ant_peca == 1:
        if contagem < META_LOTE:
            contagem += 1
            print(f"Pecas no lote: {contagem}/{META_LOTE}")

            if contagem == META_LOTE:
                led_verde.value(0)
                led_verm.value(1)
                print("LOTE COMPLETO! Aguardando Reset.")
                buzzer.value(1)
                time.sleep_ms(200)
                buzzer.value(0)
        time.sleep_ms(50)  # Debounce

    # Borda de descida no botao RESET
    if atual_reset == 0 and ant_reset == 1:
        contagem = 0
        led_verde.value(1)
        led_verm.value(0)
        print("Novo lote iniciado. Lote: 0/5")
        time.sleep_ms(50)  # Debounce

    ant_peca = atual_peca
    ant_reset = atual_reset
    time.sleep_ms(10)
