# Aula 27: Persistência em JSON na Memória Flash
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, ADC
import time, json

pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)
pot.width(ADC.WIDTH_12BIT)
btn_salvar = Pin(18, Pin.IN, Pin.PULL_UP)
led_ok = Pin(25, Pin.OUT, value=0)

ARQUIVO = "config.json"

def validar_config(dados):
    padrao = {"setpoint": 50, "gravacoes": 0}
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
        return {"setpoint": 50, "gravacoes": 0}

def salvar(dados):
    try:
        with open(ARQUIVO, "w") as f:
            json.dump(validar_config(dados), f)
        return True
    except OSError as exc:
        print("ERRO FLASH: alteracao em RAM, gravacao nao confirmada:", exc)
        return False

cfg = carregar()
print("Boot concluido! Configuracao recuperada da Flash:", cfg)

ant_btn = 1
t_log = time.ticks_ms()

while True:
    agora = time.ticks_ms()
    ajuste_atual = (pot.read() * 100) // 4095

    atual_btn = btn_salvar.value()
    if atual_btn == 0 and ant_btn == 1:
        cfg["setpoint"] = ajuste_atual
        cfg["gravacoes"] += 1
        if not salvar(cfg):
            continue
        print(f"[FLASH] Salvo! Novo SP = {cfg['setpoint']}% (gravacao #{cfg['gravacoes']})")
        led_ok.value(1)
        time.sleep_ms(300)
        led_ok.value(0)
    ant_btn = atual_btn

    if time.ticks_diff(agora, t_log) >= 1000:
        t_log = agora
        print(f"Potenciometro: {ajuste_atual:3d}% | SP salvo na Flash: {cfg['setpoint']:3d}%")
