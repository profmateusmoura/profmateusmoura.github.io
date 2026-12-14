# Aula 31: Interrupções de Hardware ( Pin.irq ) e Flags
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
# Simulando uma ISR que apenas levanta uma flag e soma pulsos
flag_evento = False
pulsos = 0

def isr_simulada():
    global flag_evento, pulsos
    pulsos += 1
    flag_evento = True

# O loop principal consome a flag e faz o trabalho pesado (print, calculo, OLED)
for ciclo in range(1, 5):
    if ciclo in (2, 4):
        isr_simulada()

    if flag_evento:
        flag_evento = False   # Limpa a flag logo apos consumir!
        print(f"Ciclo {ciclo}: Evento tratado no loop! Total de pulsos = {pulsos}")
    else:
        print(f"Ciclo {ciclo}: Nenhum evento pendente.")
