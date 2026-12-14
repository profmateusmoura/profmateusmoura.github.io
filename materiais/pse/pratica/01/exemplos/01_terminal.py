# Aula 01: Primeiro Programa e Saídas Digitais
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
import time

maquina = "Prensa_01"
tempo_ciclo = 1.5

print("Sistema iniciado:", maquina)   # Executa apenas 1 vez ao ligar

while True:                           # Repete continuamente
    print("Etapa 1: Avancar")
    time.sleep(tempo_ciclo)
    print("Etapa 2: Recuar")
    time.sleep(tempo_ciclo)
