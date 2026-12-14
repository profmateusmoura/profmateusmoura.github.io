# Aula 30: Arquitetura Integrada: FSM, PID e Watchdog ( WDT )
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, WDT
import machine, time

btn_travar = Pin(18, Pin.IN, Pin.PULL_UP)
led_hb     = Pin(25, Pin.OUT, value=0)

if machine.reset_cause() == machine.WDT_RESET:
    print(">>> RECUPERADO DE TRAVAMENTO PELO WATCHDOG (WDT_RESET)! <<<")
else:
    print(">>> Boot normal iniciado. <<<")

time.sleep(2)                     # Margem de seguranca antes de armar o WDT
wdt = WDT(timeout=5000)           # 5 segundos para alimentar ou reinicia!
print("Watchdog armado (5000 ms). Clique em TRAVAR para simular um bug.")

t_pisca = time.ticks_ms()
estado_led = 0

while True:
    wdt.feed()                    # Alimenta o Watchdog a cada ciclo saudavel

    if btn_travar.value() == 0:
        print("SIMULANDO TRAVAMENTO DE CPU! Aguarde 5s para o WDT agir...")
        while True:
            pass                  # Loop infinito sem wdt.feed()!

    agora = time.ticks_ms()
    if time.ticks_diff(agora, t_pisca) >= 500:
        t_pisca = agora
        estado_led = 1 - estado_led
        led_hb.value(estado_led)

    wdt.feed()  # Apos concluir as tarefas; nao certifica a seguranca da planta
