# Aula 29: Temporização Não Bloqueante ( ticks_ms )
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin
import time

btn_alerta = Pin(18, Pin.IN, Pin.PULL_UP)
led_status = Pin(25, Pin.OUT, value=0)
led_alerta = Pin(27, Pin.OUT, value=0)

ultimo_pisca = time.ticks_ms()
estado_status = 0

print("Sistema nao bloqueante ativo! Teste o botao a qualquer instante.")

while True:
    agora = time.ticks_ms()

    # Tarefa 1: piscar LED de status a cada 1000 ms (sem sleep!)
    if time.ticks_diff(agora, ultimo_pisca) >= 1000:
        ultimo_pisca = agora
        estado_status = 1 - estado_status
        led_status.value(estado_status)

    # Tarefa 2: resposta instantanea ao botao (executa milhares de vezes por segundo)
    if btn_alerta.value() == 0:
        led_alerta.value(1)
    else:
        led_alerta.value(0)
