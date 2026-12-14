# Aula 08: Depurar e preparar a primeira bancada
# Objetivo: Mensagens de rastreamento.
# Entradas: valores literais do exemplo; comportamento esperado no README.
# Ambiente: terminal; Ctrl+C interrompe o exemplo infinito.
print("1: início")
temperatura = 39
print("2: leitura simulada", temperatura)
if temperatura >= 40:
    print("3: caminho de alarme")
else:
    print("3: caminho normal")
print("4: fim")
