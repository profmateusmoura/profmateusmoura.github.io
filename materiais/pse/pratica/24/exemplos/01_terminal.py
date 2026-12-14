# Aula 24: Linearização de NTC 10k e Comparação de Medidas
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
import math

BETA = 3950
R0 = 10000.0
T0 = 298.15   # 25 °C em Kelvin

def resistencia_para_celsius(r_ntc):
    inv_t = (1.0 / T0) + (math.log(r_ntc / R0) / BETA)
    return (1.0 / inv_t) - 273.15

def erro_percentual(medido, referencia):
    if referencia <= -273.15:
        raise ValueError("Referencia abaixo do zero absoluto")
    # Diferenca relativa a temperatura absoluta da referencia (kelvin).
    return abs(medido - referencia) / (referencia + 273.15) * 100.0

for r in [27200, 10000, 3600]:
    temp = resistencia_para_celsius(r)
    print(f"R_ntc = {r:5d} ohm -> {temp:5.1f} °C")

print(f"Erro (25.6 vs 25.0): {erro_percentual(25.6, 25.0):.2f}%")
