# Aula 18: Barramentos I2C e Display OLED SSD1306
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC, I2C
import ssd1306
import time, math, dht

# Hardware
ntc = ADC(Pin(34))
ntc.atten(ADC.ATTN_11DB)
ntc.width(ADC.WIDTH_12BIT)
sensor_dig = dht.DHT22(Pin(18))
ultimo_dht = [time.ticks_ms()]

i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=400000)
print("I2C scan:", [hex(d) for d in i2c.scan()])
if 0x3C not in i2c.scan():
    raise OSError("OLED 0x3C ausente: confira SDA, SCL e alimentacao")
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

# Constantes NTC
BETA = 3950
R_FIXO = 10000.0
R0 = 10000.0
T0 = 298.15
VCC = 3.3

def ler_temp_ntc():
    vout = ntc.read_uv() / 1_000_000
    if vout <= 0.01 or vout >= (VCC - 0.01):
        return None
    r_ntc = R_FIXO * (vout / (VCC - vout))
    inv_t = (1.0 / T0) + (math.log(r_ntc / R0) / BETA)
    return (1.0 / inv_t) - 273.15

def erro_percentual(medido, ref):
    if ref <= -273.15:
        raise ValueError("Referencia abaixo do zero absoluto")
    # Diferenca relativa a temperatura absoluta da referencia (kelvin).
    return abs(medido - ref) / (ref + 273.15) * 100.0

def atualizar_oled(t_ntc, t_dig, erro):
    oled.fill(0)
    oled.text("RAIZ vs DIGITAL", 4, 0)
    oled.text(f"NTC: {t_ntc:5.1f} C", 0, 16)
    oled.text(f"DIG: {t_dig:5.1f} C", 0, 32)
    oled.text(f"DIF.K: {erro:5.1f} %", 0, 48)
    oled.show()

while True:
    t_ntc = ler_temp_ntc()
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


    if t_ntc is not None:
        err = erro_percentual(t_ntc, t_dig)
        atualizar_oled(t_ntc, t_dig, err)
        print(f"NTC: {t_ntc:.1f}C | DIG: {t_dig:.1f}C | Dif.K: {err:.1f}%")
    else:
        oled.fill(0)
        oled.text("ERRO SENSOR NTC", 0, 24)
        oled.show()

    time.sleep(2)
