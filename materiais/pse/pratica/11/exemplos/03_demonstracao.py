# Aula 11: Funções, Parâmetros, Retorno e Escopo
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin
import time

saida_a = Pin(25, Pin.OUT, value=0)
saida_b = Pin(26, Pin.OUT, value=0)

def acionar_pulsos(pino, quantidade, duracao_s):
    for i in range(1, quantidade + 1):
        pino.value(1)
        time.sleep(duracao_s)
        pino.value(0)
        time.sleep(duracao_s)

while True:
    print("Avancando 3 etiquetas no Canal A (rapido)...")
    acionar_pulsos(saida_a, 3, 0.2)
    time.sleep(0.8)

    print("Avancando 2 etiquetas no Canal B (lento)...")
    acionar_pulsos(saida_b, 2, 0.5)
    time.sleep(1.2)
