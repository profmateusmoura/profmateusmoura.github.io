# Aula 17: Matrizes e Teclado 4×4 sem Biblioteca
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
TECLAS = [
    ["1", "2", "3", "A"],
    ["4", "5", "6", "B"],
    ["7", "8", "9", "C"],
    ["*", "0", "#", "D"]
]

print("Linha 0, Coluna 2:", TECLAS[0][2])
print("Linha 3, Coluna 1:", TECLAS[3][1])

for l in range(4):
    for c in range(4):
        print(f"[{l},{c}]={TECLAS[l][c]}", end="  ")
    print()
