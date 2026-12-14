# Aula 25: Controle em Malha Fechada (Proporcional P)
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
def controlador_p(sp, pv, kp):
    erro = sp - pv
    u_bruto = kp * erro
    u_saturado = max(0.0, min(100.0, u_bruto))   # Saturacao entre 0% e 100%
    return erro, u_bruto, u_saturado

SP = 40.0
KP = 10.0   # 10% de potencia para cada 1 °C de erro

for pv in [20.0, 35.0, 38.5, 40.0, 43.0]:
    e, ub, us = controlador_p(SP, pv, KP)
    print(f"PV: {pv:4.1f}C | Erro: {e:+5.1f}C | u_bruto: {ub:+6.1f}% | PWM final: {us:5.1f}%")
