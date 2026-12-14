# Aula 12: Divisor de Tensão e adc.read_uv()
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
def calcular_vout(vin, r1, r2):
    return vin * (r2 / (r1 + r2))

def recuperar_vin(vout, r1, r2):
    return vout * ((r1 + r2) / r2)

vout = calcular_vout(12.0, 22000, 3300)   # R1 = 22k, R2 = 3.3k
vin_medido = recuperar_vin(vout, 22000, 3300)

print(f"Vout no pino do ESP32: {vout:.2f} V")
print(f"Vin reconstruido:      {vin_medido:.2f} V")
