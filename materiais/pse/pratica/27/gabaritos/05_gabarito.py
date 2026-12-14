# Aula 27: Persistência em JSON na Memória Flash
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time, json

pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)
pot.width(ADC.WIDTH_12BIT)

btn_cfg = Pin(18, Pin.IN, Pin.PULL_UP)
btn_rst = Pin(19, Pin.IN, Pin.PULL_UP)
led_ok  = Pin(25, Pin.OUT, value=0)
led_alm = Pin(26, Pin.OUT, value=0)

ARQUIVO = "sistema.json"

def validar_config(dados):
    padrao = {"limiar": 75, "logs": []}
    if not isinstance(dados, dict) or set(dados) != set(padrao):
        raise ValueError("Campos de configuracao invalidos")
    for chave, valor in dados.items():
        if chave == "logs":
            if not isinstance(valor, list) or len(valor) > 5:
                raise ValueError("Historico invalido")
            if any(type(v) not in (int, float) or not 0 <= v <= 100 for v in valor):
                raise ValueError("Amostra invalida")
        elif type(valor) not in (int, float) or not 0 <= valor <= (1000000000 if chave in ("boots", "gravacoes") else 100):
            raise ValueError("Parametro fora da faixa")
        elif chave in ("boots", "gravacoes") and type(valor) is not int:
            raise ValueError("Contador deve ser inteiro")
    return dados

def carregar():
    try:
        with open(ARQUIVO, "r") as f:
            return validar_config(json.load(f))
    except (OSError, ValueError):
        return {"limiar": 75, "logs": []}

def salvar(dados):
    try:
        with open(ARQUIVO, "w") as f:
            json.dump(validar_config(dados), f)
        return True
    except OSError as exc:
        print("ERRO FLASH: alteracao em RAM, gravacao nao confirmada:", exc)
        return False

dados = carregar()
print("Sistema iniciado. Estado recuperado da Flash:", dados)

ant_cfg = 1
ant_rst = 1
em_alarme = False
t_print = time.ticks_ms()

while True:
    agora = time.ticks_ms()
    leitura = (pot.read() * 100) // 4095

    # 1. Monitoramento de alarme (grava na Flash apenas na borda de entrada!)
    if leitura >= dados["limiar"]:
        led_ok.value(0)
        led_alm.value(1)
        if not em_alarme:
            em_alarme = True
            dados["logs"].append(leitura)
            if len(dados["logs"]) > 5:
                dados["logs"].pop(0)
            if not salvar(dados):
                continue
            print(f"[FLASH] Alarme registrado ({leitura}%)! Logs: {dados['logs']}")
    else:
        led_ok.value(1)
        led_alm.value(0)
        em_alarme = False

    # 2. Botao SALVAR novo limiar
    ac = btn_cfg.value()
    if ac == 0 and ant_cfg == 1:
        dados["limiar"] = leitura
        salvar(dados)
        print(f"[FLASH] Novo limiar salvo: {dados['limiar']}%")
        time.sleep_ms(50)
    ant_cfg = ac

    # 3. Botao RESET DE FABRICA
    ar = btn_rst.value()
    if ar == 0 and ant_rst == 1:
        dados = {"limiar": 75, "logs": []}
        salvar(dados)
        print("[FLASH] Reset de fabrica concluido!", dados)
        time.sleep_ms(50)
    ant_rst = ar

    # 4. Telemetria periodica nao bloqueante
    if time.ticks_diff(agora, t_print) >= 1000:
        t_print = agora
        print(f"Leitura: {leitura:3d}% | Limiar: {dados['limiar']:3d}% | Logs: {dados['logs']}")
