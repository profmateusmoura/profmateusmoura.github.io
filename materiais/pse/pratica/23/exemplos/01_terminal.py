# Aula 23: Filtro de Mediana e Rejeição de Outliers
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
def calcular_media(lista):
    return sum(lista) / len(lista)

def calcular_mediana(lista):
    ordenada = sorted(lista)          # Cria copia ordenada sem alterar a original
    meio = len(ordenada) // 2
    return ordenada[meio]

amostras = [400, 400, 900, 400, 400]

print("Amostras originais:", amostras)
print("Media:  ", calcular_media(amostras))
print("Mediana:", calcular_mediana(amostras))
