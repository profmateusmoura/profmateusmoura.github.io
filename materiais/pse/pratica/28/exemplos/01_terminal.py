# Aula 28: Conectividade Wi-Fi e Servidor Web / API JSON
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
import json

def montar_resposta_json(dados_dict):
    corpo = json.dumps(dados_dict)
    cabecalho = (
        "HTTP/1.1 200 OK\r\n"
        "Content-Type: application/json\r\n"
        "Connection: close\r\n\r\n"
    )
    return cabecalho + corpo

telemetria = {"equipamento": "Estufa-01", "temp_c": 38.4, "bomba": True}
pacote = montar_resposta_json(telemetria)
print(pacote)
