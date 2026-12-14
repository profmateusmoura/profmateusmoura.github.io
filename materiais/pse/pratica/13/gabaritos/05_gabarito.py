# Aula 13: Listas ( list ), Índices e Extremos
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time

adc_v = ADC(Pin(34))
adc_v.atten(ADC.ATTN_11DB)
adc_v.width(ADC.WIDTH_12BIT)

btn_gravar = Pin(18, Pin.IN, Pin.PULL_UP)
btn_limpar = Pin(19, Pin.IN, Pin.PULL_UP)

led_ok = Pin(25, Pin.OUT, value=0)
led_full = Pin(26, Pin.OUT, value=0)

CAPACIDADE = 6
historico = [0.0] * CAPACIDADE
qtd = 0
ant_grav = 1
ant_limp = 1

def ler_volts():
    return round(adc_v.read_uv() / 1_000_000, 2)

def atualizar_leds(cheio):
    led_ok.value(0 if cheio else 1)
    led_full.value(1 if cheio else 0)

def exibir_resumo(lista):
    menor = min(lista)
    maior = max(lista)
    print("Historico:", lista)
    print(f"Min: {menor:.2f}V | Max: {maior:.2f}V | Amplitude: {maior - menor:.2f}V")

atualizar_leds(False)
print("Registrador pronto (0/6).")

while True:
    ag = btn_gravar.value()
    al = btn_limpar.value()

    if ag == 0 and ant_grav == 1:
        if qtd < CAPACIDADE:
            v = ler_volts()
            historico[qtd] = v
            qtd += 1
            print(f"[{qtd}/{CAPACIDADE}] Gravado: {v:.2f} V")
            if qtd == CAPACIDADE:
                atualizar_leds(True)
                print("--- MEMORIA COMPLETA ---")
                exibir_resumo(historico)
        else:
            print("MEMORIA CHEIA! Nenhum dado alterado.")
            exibir_resumo(historico)
        time.sleep_ms(50)

    if al == 0 and ant_limp == 1:
        historico = [0.0] * CAPACIDADE
        qtd = 0
        atualizar_leds(False)
        print("Memoria limpa! Pronto para novo lote (0/6).")
        time.sleep_ms(50)

    ant_grav = ag
    ant_limp = al
    time.sleep_ms(10)
