# Aula 37: Protocolo MQTT e Telemetria IoT
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
import network, time, math, json
import machine, ubinascii
from machine import Pin, ADC
from umqtt.simple import MQTTClient

ntc = ADC(Pin(34))
ntc.atten(ADC.ATTN_11DB)
ntc.width(ADC.WIDTH_12BIT)
led_mqtt = Pin(25, Pin.OUT, value=0)

SSID   = "Wokwi-GUEST"
SENHA  = ""
BROKER = "broker.hivemq.com"
TOPICO_PUB = b"pse/turma2026/equipe01/demo/telemetria"
CLIENT_ID = b"pse-" + ubinascii.hexlify(machine.unique_id())

def ler_ntc_c():
    vout = ntc.read_uv() / 1_000_000
    if vout <= 0.01 or vout >= 3.29:
        return None
    r_ntc = 10000.0 * (vout / (3.3 - vout))
    inv_t = (1.0 / 298.15) + (math.log(r_ntc / 10000.0) / 3950)
    return round((1.0 / inv_t) - 273.15, 2)

# 1. Conecta Wi-Fi
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(SSID, SENHA)
inicio_wifi = time.ticks_ms()
while not wlan.isconnected():
    if time.ticks_diff(time.ticks_ms(), inicio_wifi) >= 15000:
        raise OSError("Wi-Fi indisponivel: reinicie apos verificar a rede")
    time.sleep_ms(200)
print("Wi-Fi OK! IP:", wlan.ifconfig()[0])

# 2. Conecta ao Broker MQTT
client = MQTTClient(CLIENT_ID, BROKER, keepalive=30)
client.connect()
client.sock.settimeout(2)  # Operacoes apos conectar: espera limitada
led_mqtt.value(1)
print("Conectado ao Broker MQTT! Publicando em:", TOPICO_PUB.decode())

t_pub = time.ticks_ms()
t_ping = time.ticks_ms()

try:
    while True:
        agora = time.ticks_ms()
        if time.ticks_diff(agora, t_pub) >= 3000:
            t_pub = agora
            temp = ler_ntc_c()
            payload = json.dumps({"temp_c": temp, "client": CLIENT_ID})
            client.publish(TOPICO_PUB, payload)
            print("[PUB]", payload)

        if time.ticks_diff(time.ticks_ms(), t_ping) >= 15000:
            client.ping()
            t_ping = time.ticks_ms()
except OSError as exc:
    print("Rede indisponivel:", exc)
finally:
    led_mqtt.value(0)
    try:
        client.disconnect()
    except OSError:
        pass
