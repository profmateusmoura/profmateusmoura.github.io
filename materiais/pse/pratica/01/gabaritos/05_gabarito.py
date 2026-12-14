# Aula 01: Primeiro Programa e Saídas Digitais
# Objetivo: acompanhar o bloco gabarito da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
import time

bancada = "Bancada_04"
operador = "Ana"

print("Pronto:", bancada, "- Operador:", operador)

while True:
    print("MOTOR LIGADO")
    time.sleep(2)
    print("MOTOR DESLIGADO")
    time.sleep(1)
