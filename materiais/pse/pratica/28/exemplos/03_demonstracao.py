# Aula 28: Conectividade Wi-Fi e Servidor Web / API JSON
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
import network, time
from machine import Pin

led_wifi = Pin(25, Pin.OUT, value=0)

SSID  = "Wokwi-GUEST"
SENHA = ""

def conectar_wifi(ssid, senha, timeout_s=15):
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        print("Conectando ao Wi-Fi:", ssid)
        wlan.connect(ssid, senha)
        inicio = time.ticks_ms()
        while not wlan.isconnected():
            led_wifi.value(1 - led_wifi.value())   # Pisca enquanto conecta
            time.sleep_ms(250)
            if time.ticks_diff(time.ticks_ms(), inicio) > timeout_s * 1000:
                print("ERRO: Timeout na conexao Wi-Fi!")
                return None

    led_wifi.value(1)   # Aceso fixo = conectado
    ip = wlan.ifconfig()[0]
    print("Wi-Fi conectado! IP do ESP32:", ip)
    return wlan

wlan = conectar_wifi(SSID, SENHA)
