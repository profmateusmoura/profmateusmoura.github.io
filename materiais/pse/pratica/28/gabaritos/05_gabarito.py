# Aula 28: Menu de Operação e Relatório Padronizado
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC, I2C
import ssd1306
import time, math, dht

ntc = ADC(Pin(34))
ntc.atten(ADC.ATTN_11DB)
ntc.width(ADC.WIDTH_12BIT)
sensor_dig = dht.DHT22(Pin(18))
ultimo_dht = [time.ticks_ms()]
btn_menu = Pin(19, Pin.IN, Pin.PULL_UP)

i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=400000)
if 0x3C not in i2c.scan():
    raise OSError("OLED 0x3C ausente: confira SDA, SCL e alimentacao")
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

N_BUF = 5
buffer = [None] * N_BUF
idx = 0
janela = []
filtro = "MEDIA"

def ler_ntc():
    vout = ntc.read_uv() / 1_000_000
    if vout <= 0.01 or vout >= 3.29:
        return None
    r_ntc = 10000.0 * (vout / (3.3 - vout))
    inv_t = (1.0 / 298.15) + (math.log(r_ntc / 10000.0) / 3950)
    return (1.0 / inv_t) - 273.15

def filtrar(lista, tipo):
    if tipo == "MEDIANA":
        ord_l = sorted(lista)
        return ord_l[len(ord_l) // 2]
    return sum(lista) / len(lista)

def gravar_buffer(b, f, d, e):
    global idx
    buffer[idx] = {"b": b, "f": f, "d": d, "e": e}
    idx = (idx + 1) % N_BUF

def atualizar_oled(f, d, e):
    oled.fill(0)
    oled.text(f"MODO: {filtro}", 0, 0)
    oled.text(f"NTC: {f:5.1f} C", 0, 16)
    oled.text(f"DIG: {d:5.1f} C", 0, 32)
    oled.text(f"DIF.K: {e:5.1f} %", 0, 48)
    oled.show()

def abrir_menu():
    global filtro
    while True:
        print("\n=== MENU DE CALIBRACAO ===")
        print("1: Trocar Filtro | 2: Relatorio (5 ult) | 3: Resumo Erros | 0: Voltar")
        op = input("Opcao: ").strip()

        if op == "1":
            filtro = "MEDIANA" if filtro == "MEDIA" else "MEDIA"
            print("Filtro alterado para:", filtro)

        elif op == "2":
            print("\nRaiz Bruta | Raiz Filtrada | Digital | Diferenca relativa K %")
            for i in range(N_BUF):
                reg = buffer[(idx + i) % N_BUF]
                if reg is not None:
                    print(f"{reg['b']:8.2f} C | {reg['f']:11.2f} C | {reg['d']:5.2f} C | {reg['e']:5.2f}%")

        elif op == "3":
            erros = [r["e"] for r in buffer if r is not None]
            if erros:
                print(f"Amostras: {len(erros)} | Erro Medio: {sum(erros)/len(erros):.2f}% | Erro Max: {max(erros):.2f}%")
            else:
                print("Nenhuma amostra registrada ainda.")

        elif op == "0":
            print("Retornando ao monitoramento...")
            break
        else:
            print("Opcao invalida! Tente 1, 2, 3 ou 0.")

print("Monitoramento iniciado. Pressione o botao MENU para opcoes.")

while True:
    if btn_menu.value() == 0:
        abrir_menu()
        time.sleep_ms(300)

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
        continue


    if t_b is not None:
        janela.append(t_b)
        if len(janela) > 5:
            janela.pop(0)
        t_f = filtrar(janela, filtro)
        err = abs(t_f - t_d) / (t_d + 273.15) * 100.0

        gravar_buffer(t_b, t_f, t_d, err)
        atualizar_oled(t_f, t_d, err)
        print(f"Bruta: {t_b:5.2f}C | Filt({filtro}): {t_f:5.2f}C | Dig: {t_d:5.2f}C | Err: {err:5.2f}%")

    time.sleep(2)
