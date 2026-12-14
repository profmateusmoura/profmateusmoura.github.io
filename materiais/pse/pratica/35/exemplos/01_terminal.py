# Aula 35: Persistência em JSON na Memória Flash
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
import json

ARQUIVO = "config.json"
PADRAO = {"setpoint": 40.0, "kp": 10.0, "boots": 0}

def validar_config(dados):
    padrao = {"setpoint": 40.0, "kp": 10.0, "boots": 0}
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

def carregar_config():
    try:
        with open(ARQUIVO, "r") as f:
            return validar_config(json.load(f))
    except (OSError, ValueError):
        print("Arquivo nao encontrado. Usando padrao de fabrica!")
        return PADRAO.copy()

def salvar_config(dados):
    try:
        with open(ARQUIVO, "w") as f:
            json.dump(validar_config(dados), f)
        return True
    except OSError as exc:
        print("ERRO FLASH: alteracao em RAM, gravacao nao confirmada:", exc)
        return False

cfg = carregar_config()
cfg["boots"] += 1
salvar_config(cfg)
print("Configuracao atual salva na Flash:", cfg)
