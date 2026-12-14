# Aula 29: Protocolo MQTT e Telemetria IoT
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
import network, time, math, json
import machine, ubinascii
from machine import Pin, ADC
from umqtt.simple import MQTTClient

ntc = ADC(Pin(34))
pot = ADC(Pin(35))
ntc.atten(ADC.ATTN_11DB)
ntc.width(ADC.WIDTH_12BIT)
pot.atten(ADC.ATTN_11DB)
pot.width(ADC.WIDTH_12BIT)

led_mqtt = Pin(25, Pin.OUT, value=0)
atuador  = Pin(26, Pin.OUT, value=0)

SSID   = "Wokwi-GUEST"
SENHA  = ""
BROKER = "broker.hivemq.com"
TOPICO_PUB = b"pse/turma2026/equipe01/telemetria"
TOPICO_SUB = b"pse/turma2026/equipe01/comando"
CLIENT_ID = b"pse-" + ubinascii.hexlify(machine.unique_id())

setpoint = 35.0

def ler_ntc_c():
    vout = ntc.read_uv() / 1_000_000
    if vout <= 0.01 or vout >= 3.29:
        return None
    r_ntc = 10000.0 * (vout / (3.3 - vout))
    inv_t = (1.0 / 298.15) + (math.log(r_ntc / 10000.0) / 3950)
    return round((1.0 / inv_t) - 273.15, 2)

def validar_comando(dados, campo):
    if not isinstance(dados, dict) or not dados or any(k not in ("sp", campo) for k in dados):
        raise ValueError("Objeto/campos invalidos")
    if "sp" in dados and (type(dados["sp"]) not in (int, float) or not 20 <= dados["sp"] <= 60):
        raise ValueError("SP deve ser numero entre 20 e 60")
    if campo in dados and (type(dados[campo]) not in (bool, int) or dados[campo] not in (0, 1)):
        raise ValueError("Comando deve ser booleano ou inteiro 0/1")
    return dados

def callback_mqtt(topico, msg):
    global setpoint
    if topico != TOPICO_SUB:
        return
    try:
        cmd = validar_comando(json.loads(msg.decode()), "atuador")
        # Validar tudo antes de alterar qualquer saida ou parametro.
        if "sp" in cmd:
            setpoint = float(cmd["sp"])
        if "atuador" in cmd:
            atuador.value(int(cmd["atuador"]))
        print("Comando aplicado:", setpoint, atuador.value())
    except (ValueError, TypeError, UnicodeError) as exc:
        print("Comando rejeitado:", exc)

# 1. Wi-Fi
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(SSID, SENHA)
inicio_wifi = time.ticks_ms()
while not wlan.isconnected():
    if time.ticks_diff(time.ticks_ms(), inicio_wifi) >= 15000:
        raise OSError("Wi-Fi indisponivel: reinicie apos verificar a rede")
    time.sleep_ms(200)
print("Wi-Fi conectado! IP:", wlan.ifconfig()[0])

# 2. MQTT
client = MQTTClient(CLIENT_ID, BROKER, keepalive=30)
client.set_callback(callback_mqtt)
client.connect()
client.sock.settimeout(2)  # Operacoes apos conectar: espera limitada
client.subscribe(TOPICO_SUB)
led_mqtt.value(1)
print("MQTT ativo! Assinando:", TOPICO_SUB.decode())

t_pub = time.ticks_ms()
t_ping = time.ticks_ms()

try:
    while True:
        # Consulta mensagens; operacoes de rede ainda podem bloquear
        client.check_msg()

        agora = time.ticks_ms()
        if time.ticks_diff(agora, t_pub) >= 3000:
            t_pub = agora
            dados = {
                "temp_c": ler_ntc_c(),
                "carga_pct": (pot.read() * 100) // 4095,
                "sp": setpoint,
                "atuador": atuador.value()
            }
            payload = json.dumps(dados)
            client.publish(TOPICO_PUB, payload)
            print("[PUB]", payload)

        time.sleep_ms(50)

        if time.ticks_diff(time.ticks_ms(), t_ping) >= 15000:
            client.ping()
            t_ping = time.ticks_ms()
except OSError as exc:
    print("Rede indisponivel:", exc)
finally:
    led_mqtt.value(0)
    atuador.value(0)
    try:
        client.disconnect()
    except OSError:
        pass
