# Aula 26: Controle PI e PID Básico com Anti-Windup
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
KP, KI = 8.0, 2.0
DT = 0.5          # 500 ms
I_MAX = 50.0      # Limite anti-windup para o acumulador integral

integral = 0.0
sp = 40.0
pv = 37.0         # Erro constante simulado de +3.0 C

for passo in range(1, 7):
    erro = sp - pv
    p = KP * erro

    integral += erro * DT
    integral = max(-I_MAX, min(I_MAX, integral))   # Anti-windup!
    i = KI * integral

    u = max(0.0, min(100.0, p + i))
    print(f"Passo {passo} | P={p:5.1f}% | I={i:5.1f}% (acc={integral:4.1f}) | PWM={u:5.1f}%")
