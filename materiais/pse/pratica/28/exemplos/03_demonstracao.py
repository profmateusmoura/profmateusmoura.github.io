# Aula 28: Menu de Operação e Relatório Padronizado
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time, math, dht

ntc = ADC(Pin(34))
ntc.atten(ADC.ATTN_11DB)
ntc.width(ADC.WIDTH_12BIT)
sensor_dig = dht.DHT22(Pin(18))
ultimo_dht = [time.ticks_ms()]

filtro = "MEDIA"
janela = []

def ler_ntc():
    vout = ntc.read_uv() / 1_000_000
    if vout <= 0.01 or vout >= 3.29:
        return None
    r_ntc = 10000.0 * (vout / (3.3 - vout))
    inv_t = (1.0 / 298.15) + (math.log(r_ntc / 10000.0) / 3950)
    return (1.0 / inv_t) - 273.15

def aplicar_filtro(lista, tipo):
    if tipo == "MEDIANA":
        ord_l = sorted(lista)
        return ord_l[len(ord_l) // 2]
    return sum(lista) / len(lista)

def coletar_e_exibir():
    t_b = ler_ntc()
    espera = 2000 - time.ticks_diff(time.ticks_ms(), ultimo_dht[0])
    if espera > 0:
        time.sleep_ms(espera)
    ultimo_dht[0] = time.ticks_ms()
    try:
        sensor_dig.measure()
        t_d = sensor_dig.temperature()
    except OSError as exc:
        print("Falha DHT22:", exc)
        time.sleep(2)
        return

    if t_b is None:
        print("ERRO: Sensor NTC fora da faixa.")
        return
    janela.append(t_b)
    if len(janela) > 5:
        janela.pop(0)
    t_f = aplicar_filtro(janela, filtro)
    err = abs(t_f - t_d) / (t_d + 273.15) * 100.0
    print(f"[{filtro:7s}] {t_b:5.2f}C | {t_f:5.2f}C | {t_d:5.2f}C | {err:5.2f}%")

while True:
    print("\n=== MENU DE BANCADA ===")
    print("1: Ler 1 amostra | 2: Coletar 3 amostras | 3: Trocar Filtro | 4: Status")
    op = input("Opcao: ").strip()

    if op == "1":
        coletar_e_exibir()
    elif op == "2":
        for _ in range(3):
            coletar_e_exibir()
            time.sleep(2)
    elif op == "3":
        filtro = "MEDIANA" if filtro == "MEDIA" else "MEDIA"
        print("Filtro ativo agora:", filtro)
    elif op == "4":
        print(f"Filtro: {filtro} | Amostras na janela: {len(janela)}/5")
    else:
        print("Opcao invalida! Digite 1, 2, 3 ou 4.")
