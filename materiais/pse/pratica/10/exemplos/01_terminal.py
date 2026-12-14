# Aula 10: Intertravamento e Prioridade de Emergência
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
cenarios = [
    (False, True,  False),  # So avanca
    (False, False, True),   # So recua
    (False, True,  True),   # Conflito!
    (True,  True,  False),  # Emergencia durante avanco!
]

for emerg, avanca, recua in cenarios:
    if emerg:
        estado = "EMERGENCIA -> Tudo desligado + Alarme"
    elif avanca and recua:
        estado = "CONFLITO -> Intertravado (desligado)"
    elif avanca:
        estado = "AVANCANDO"
    elif recua:
        estado = "RECUANDO"
    else:
        estado = "PARADO"

    print(f"E={emerg} A={avanca} R={recua}  =>  {estado}")
