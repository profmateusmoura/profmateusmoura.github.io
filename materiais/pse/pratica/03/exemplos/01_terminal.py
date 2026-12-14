# Aula 03: Entradas Digitais, Pull-down e Pin.PULL_UP
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
sinal_sensor = int(input("Digite 0 ou 1 para o sensor: "))

acionado_direto = (sinal_sensor == 1)
acionado_invertido = (sinal_sensor == 0)

print("Se for pull-down, esta acionado?", acionado_direto)
print("Se for PULL_UP, esta acionado?", acionado_invertido)
print("Valor invertido com not:", int(not sinal_sensor))
