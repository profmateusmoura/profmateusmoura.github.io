# Aula 27: Dicionários ( dict ), Busca e Buffer Circular
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time

sensor = ADC(Pin(34))
sensor.atten(ADC.ATTN_11DB)
sensor.width(ADC.WIDTH_12BIT)
btn_busca = Pin(18, Pin.IN, Pin.PULL_UP)
led_alm = Pin(26, Pin.OUT, value=0)
buzzer = Pin(27, Pin.OUT, value=0)

N = 5
LIMIAR = 3200
buffer = [None] * N
idx = 0
seq = 0

def gravar(valor):
    global idx, seq
    seq += 1
    st = "ALERTA" if valor >= LIMIAR else "OK"
    buffer[idx] = {"id": seq, "valor": valor, "status": st}
    idx = (idx + 1) % N
    return st

def exibir_caixa_preta():
    print("\n=== CAIXA-PRETA (ULTIMAS 5 AMOSTRAS) ===")
    for i in range(N):
        reg = buffer[(idx + i) % N]
        if reg is not None:
            print(f"ID #{reg['id']:03d} | Valor: {reg['valor']:4d} | Status: {reg['status']}")
    print("========================================\n")

def buscar_registro(id_alvo):
    for reg in buffer:
        if reg is not None and reg["id"] == id_alvo:
            return reg
    return None

print("Monitoramento iniciado (limiar = 3200)...")

while True:
    leitura = sensor.read()
    status = gravar(leitura)

    if status == "ALERTA":
        led_alm.value(1)
        buzzer.value(1); time.sleep_ms(150); buzzer.value(0)
        exibir_caixa_preta()
    else:
        led_alm.value(0)

    if btn_busca.value() == 0:
        exibir_caixa_preta()
        try:
            alvo = int(input("Digite o ID para consultar: "))
            achado = buscar_registro(alvo)
            if achado:
                print("Encontrado:", achado)
            else:
                print(f"ID #{alvo} nao encontrado no buffer atual.")
        except ValueError:
            print("Entrada invalida! Digite apenas numeros.")
        time.sleep_ms(300)

    time.sleep(0.4)
