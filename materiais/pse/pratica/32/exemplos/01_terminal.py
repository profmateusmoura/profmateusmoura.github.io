# Aula 32: Atuadores: Servo Motor e Ponte H
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
DUTY_MIN = 1638   # 0.5 ms em 50 Hz (0 graus)
DUTY_MAX = 8192   # 2.5 ms em 50 Hz (180 graus)

def angulo_para_duty(angulo):
    # Limita (clamp) o angulo entre 0 e 180 no modelo Wokwi; calibrar limites no servo real.
    angulo = max(0, min(180, angulo))
    return int(DUTY_MIN + (angulo / 180.0) * (DUTY_MAX - DUTY_MIN))

for ang in [-20, 0, 45, 90, 180, 210]:
    print(f"Angulo pedido: {ang:4d}° -> duty_u16: {angulo_para_duty(ang)}")
