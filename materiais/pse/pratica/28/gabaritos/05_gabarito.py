# Aula 28: Conectividade Wi-Fi e Servidor Web / API JSON
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import network, socket, time, math, json, errno

ntc = ADC(Pin(34))
ntc.atten(ADC.ATTN_11DB)
ntc.width(ADC.WIDTH_12BIT)
led_wifi = Pin(25, Pin.OUT, value=0)
atuador = Pin(26, Pin.OUT, value=0)  # LED da bancada, ativo alto

def ler_ntc_c():
    v = ntc.read_uv() / 1_000_000
    if v <= 0.01 or v >= 3.29:
        return None
    r = 10000 * v / (3.3 - v)
    return round(1 / (1 / 298.15 + math.log(r / 10000) / 3950) - 273.15, 2)

def conectar_wifi(timeout_ms=15000):
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect("Wokwi-GUEST", "")  # Na placa física, usar a rede da bancada
    inicio = time.ticks_ms()
    while not wlan.isconnected():
        if time.ticks_diff(time.ticks_ms(), inicio) >= timeout_ms:
            led_wifi.value(0)
            raise OSError("Prazo de conexao Wi-Fi excedido")
        led_wifi.value(1 - led_wifi.value())
        time.sleep_ms(100)
    led_wifi.value(1)
    return wlan

def responder(conn, status, tipo, corpo):
    corpo = corpo.encode("utf-8")
    cabecalho = ("HTTP/1.1 " + status + "\r\nContent-Type: " + tipo +
                 "; charset=utf-8\r\nContent-Length: " + str(len(corpo)) +
                 "\r\nConnection: close\r\n\r\n").encode()
    conn.sendall(cabecalho + corpo)

def ler_requisicao(conn):
    # Limites de tamanho e de tempo TOTAL: um cliente lento não prende a bancada.
    inicio = time.ticks_ms()
    dados = b""
    while b"\r\n\r\n" not in dados:
        restante = 200 - time.ticks_diff(time.ticks_ms(), inicio)
        if restante <= 0 or len(dados) >= 2048:
            raise ValueError("Cabecalho incompleto ou grande demais")
        conn.settimeout(restante / 1000)
        parte = conn.recv(min(256, 2048 - len(dados)))
        if not parte:
            raise ValueError("Conexao encerrada antes do cabecalho")
        dados += parte
    campos = dados.split(b"\r\n", 1)[0].decode("ascii").split()
    if len(campos) != 3 or campos[2] not in ("HTTP/1.0", "HTTP/1.1"):
        raise ValueError("Linha HTTP invalida")
    return campos[0], campos[1]

def atender(conn, metodo, rota, temperatura, ip):
    if rota in ("/atuador/on", "/atuador/off"):
        if metodo != "POST":
            responder(conn, "405 Method Not Allowed", "text/plain", "Use POST")
            return
        atuador.value(1 if rota.endswith("/on") else 0)
    elif metodo != "GET":
        responder(conn, "405 Method Not Allowed", "text/plain", "Use GET")
        return
    if rota == "/":
        pagina = ("<!doctype html><html lang='pt-BR'><meta charset='utf-8'>"
                  "<title>Bancada ESP32</title><h1>ESP32</h1>"
                  "<p>Temperatura: " + str(temperatura) + " C</p>"
                  "<p>LED: " + str(atuador.value()) + "</p>"
                  "<form method='post' action='/atuador/on'><button>Ligar LED</button></form>"
                  "<form method='post' action='/atuador/off'><button>Desligar LED</button></form>"
                  "<p><a href='/api/status'>Ver JSON</a></p></html>")
        responder(conn, "200 OK", "text/html", pagina)
    elif rota in ("/api/status", "/atuador/on", "/atuador/off"):
        responder(conn, "200 OK", "application/json", json.dumps(
            {"temp_c": temperatura, "atuador": atuador.value(), "ip": ip}))
    else:
        responder(conn, "404 Not Found", "text/plain", "Rota inexistente")

srv = None
try:
    wlan = conectar_wifi()
    ip = wlan.ifconfig()[0]
    srv = socket.socket()
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("", 80))
    srv.listen(2)
    srv.settimeout(0.05)  # Espera limitada; NÃO significa tempo real estrito
    print("Bancada local: http://" + ip + "/")
    temperatura = ler_ntc_c()
    t_sensor = time.ticks_ms()
    while wlan.isconnected():
        agora = time.ticks_ms()
        if time.ticks_diff(agora, t_sensor) >= 2000:
            t_sensor = agora
            temperatura = ler_ntc_c()
            print("Temperatura:", temperatura, "LED:", atuador.value())
        conn = None
        try:
            conn, endereco = srv.accept()
            metodo, rota = ler_requisicao(conn)
            conn.settimeout(0.2)
            atender(conn, metodo, rota, temperatura, ip)
        except (ValueError, UnicodeError) as exc:
            print("HTTP rejeitado:", exc)
            if conn:
                try:
                    responder(conn, "400 Bad Request", "text/plain", "Requisicao invalida")
                except OSError:
                    pass
        except OSError as exc:
            # accept sem cliente é normal; erros durante atendimento são registrados.
            if conn:
                print("Cliente interrompido:", exc)
            elif not exc.args or exc.args[0] not in (errno.EAGAIN, errno.ETIMEDOUT):
                raise  # Erro do servidor: sair e desativar o LED em finally
        finally:
            if conn:
                conn.close()
finally:
    atuador.value(0)
    led_wifi.value(0)
    if srv:
        srv.close()
