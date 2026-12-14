# Aula 29: Protocolo MQTT e Telemetria IoT
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
import json

setpoint = 40.0
atuador_ativo = False

def validar_comando(dados, campo):
    if not isinstance(dados, dict) or not dados or any(k not in ("sp", campo) for k in dados):
        raise ValueError("Objeto/campos invalidos")
    if "sp" in dados and (type(dados["sp"]) not in (int, float) or not 20 <= dados["sp"] <= 60):
        raise ValueError("SP deve ser numero entre 20 e 60")
    if campo in dados and (type(dados[campo]) not in (bool, int) or dados[campo] not in (0, 1)):
        raise ValueError("Comando deve ser booleano ou inteiro 0/1")
    return dados

def processar_mensagem(topico_bytes, msg_bytes):
    global setpoint, atuador_ativo
    try:
        dados = validar_comando(json.loads(msg_bytes.decode()), "ligar")
        if "sp" in dados:
            setpoint = float(dados["sp"])
        if "ligar" in dados:
            atuador_ativo = bool(dados["ligar"])
        print("Atualizado:", setpoint, atuador_ativo)
    except (ValueError, TypeError, UnicodeError) as exc:
        print("Comando rejeitado:", exc)

# Simulando mensagens chegando do Broker
processar_mensagem(b"pse/turma2026/equipe01/cmd", b'{"sp": 45.5, "ligar": true}')
processar_mensagem(b"pse/turma2026/equipe01/cmd", b'comando_quebrado')
