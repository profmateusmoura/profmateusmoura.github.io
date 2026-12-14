# Aula 16: Linearização de NTC 10k e Comparação de Medidas
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time, math, dht

ntc = ADC(Pin(34))
ntc.atten(ADC.ATTN_11DB)
ntc.width(ADC.WIDTH_12BIT)
sensor_dig = dht.DHT22(Pin(18))
ultimo_dht = [time.ticks_ms()]

BETA = 3950
R_FIXO = 10000.0
R0 = 10000.0
T0 = 298.15
VCC = 3.3
janela = []

def ler_temp_ntc():
    vout = ntc.read_uv() / 1_000_000
    if vout <= 0.01 or vout >= (VCC - 0.01):
        return None
    r_ntc = R_FIXO * (vout / (VCC - vout))
    inv_t = (1.0 / T0) + (math.log(r_ntc / R0) / BETA)
    return (1.0 / inv_t) - 273.15

def atualizar_media(lista, valor, tamanho=5):
    lista.append(valor)
    if len(lista) > tamanho:
        lista.pop(0)
    return sum(lista) / len(lista)

def erro_percentual(medido, ref):
    if ref <= -273.15:
        raise ValueError("Referencia abaixo do zero absoluto")
    # Diferenca relativa a temperatura absoluta da referencia (kelvin).
    return abs(medido - ref) / (ref + 273.15) * 100.0

while True:
    t_bruto = ler_temp_ntc()
    espera = 2000 - time.ticks_diff(time.ticks_ms(), ultimo_dht[0])
    if espera > 0:
        time.sleep_ms(espera)
    ultimo_dht[0] = time.ticks_ms()
    try:
        sensor_dig.measure()
        t_dig = sensor_dig.temperature()
    except OSError as exc:
        print("Falha DHT22:", exc)
        time.sleep(2)
        continue


    if t_bruto is not None:
        t_filt = atualizar_media(janela, t_bruto, 5)
        err = erro_percentual(t_filt, t_dig)
        print(f"Bruto: {t_bruto:5.2f}C | Filtrado: {t_filt:5.2f}C | "
              f"Digital: {t_dig:5.2f}C | Dif.K: {err:5.2f}%")
    else:
        print("Falha na leitura do NTC!")

    time.sleep(2)   # Intervalo minimo seguro para o DHT22
