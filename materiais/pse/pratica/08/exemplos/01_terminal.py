# Aula 08: Seleção de Modos e Laço for
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
import time

modo = input("Escolha o modo (1=Curto, 2=Longo): ")

if modo == "1":
    for i in range(1, 4):
        print(f"Pulso curto #{i}")
        time.sleep(0.3)
elif modo == "2":
    for i in range(1, 3):
        print(f"Pulso longo #{i}")
        time.sleep(0.8)
else:
    print("ERRO: Modo desconhecido!")
