# Aula 21: Temporização Não Bloqueante ( ticks_ms )
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
import time

ultimo_a = time.ticks_ms()
ultimo_b = time.ticks_ms()
inicio = time.ticks_ms()

while time.ticks_diff(time.ticks_ms(), inicio) < 4000:
    agora = time.ticks_ms()

    if time.ticks_diff(agora, ultimo_a) >= 500:
        ultimo_a = agora
        print(f"[{time.ticks_diff(agora, inicio):4d} ms] Tarefa A (a cada 500 ms)")

    if time.ticks_diff(agora, ultimo_b) >= 1200:
        ultimo_b = agora
        print(f"[{time.ticks_diff(agora, inicio):4d} ms] ---> Tarefa B (a cada 1200 ms)")
