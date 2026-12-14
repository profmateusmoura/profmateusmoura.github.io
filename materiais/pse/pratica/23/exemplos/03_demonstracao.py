# Aula 23: Interrupções de Hardware ( Pin.irq ) e Flags
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, disable_irq, enable_irq
import micropython
micropython.alloc_emergency_exception_buf(100)
import time

btn_emg  = Pin(18, Pin.IN, Pin.PULL_UP)
led_proc = Pin(25, Pin.OUT, value=0)
led_emg  = Pin(26, Pin.OUT, value=0)

flag_emergencia = False

# Rotina de Interrupcao (ISR): recebe o objeto 'pino' automaticamente!
def isr_emergencia(pino):
    global flag_emergencia
    flag_emergencia = True

# Associa a borda de descida (1 -> 0) a funcao ISR
btn_emg.irq(trigger=Pin.IRQ_FALLING, handler=isr_emergencia)

t_pisca = time.ticks_ms()
estado_proc = 0

print("Sistema rodando. Clique em EMERG para disparar a IRQ!")

while True:
    if flag_emergencia or btn_emg.value() == 0:
        flag_emergencia = False
        led_proc.value(0)
        led_emg.value(1)
        print("[IRQ] EMERGENCIA CAPTURADA PELO HARDWARE!")
        break   # Encerra operacao em estado seguro

    agora = time.ticks_ms()
    if time.ticks_diff(agora, t_pisca) >= 500:
        t_pisca = agora
        estado_proc = 1 - estado_proc
        led_proc.value(estado_proc)
