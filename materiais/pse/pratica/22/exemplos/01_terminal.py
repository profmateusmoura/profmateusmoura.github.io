# Aula 22: Máquina de Estados Finitos (FSM)
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
BLOQUEADA = "BLOQUEADA"
LIBERADA  = "LIBERADA"

estado = BLOQUEADA
eventos = ["EMPURRAR", "CARTAO", "CARTAO", "PASSAR", "EMPURRAR"]

for ev in eventos:
    anterior = estado

    if estado == BLOQUEADA:
        if ev == "CARTAO":
            estado = LIBERADA
    elif estado == LIBERADA:
        if ev == "PASSAR":
            estado = BLOQUEADA

    print(f"Evento: {ev:8s} | {anterior:9s} -> {estado}")
