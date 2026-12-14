# Aula 30: Arquitetura Integrada: FSM, PID e Watchdog ( WDT )
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
import json

def montar_telemetria(estado, sp, pv, pwm_pct, wdt_ok=True):
    pacote = {
        "estado": estado,
        "sp": round(sp, 1),
        "pv": round(pv, 1) if pv is not None else None,
        "pwm_pct": round(pwm_pct, 1),
        "wdt": "OK" if wdt_ok else "FAIL"
    }
    return json.dumps(pacote)

print(montar_telemetria("CONTROLE_PID", 42.0, 39.4, 38.5))
print(montar_telemetria("EMERGENCIA", 42.0, 39.4, 0.0))
