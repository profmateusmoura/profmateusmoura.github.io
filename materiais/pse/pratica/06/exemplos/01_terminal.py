# Aula 06: Condicionais ( if/elif/else ) e Histerese
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
ventilador = False
leituras = [1500, 2100, 2500, 2100, 1700, 2100]

for valor in leituras:
    if valor >= 2400:
        ventilador = True
    elif valor <= 1800:
        ventilador = False
    # Entre 1801 e 2399: nao entra em nenhum if (mantem o estado anterior!)

    print(f"Leitura: {valor:4d} -> Ventilador: {ventilador}")
