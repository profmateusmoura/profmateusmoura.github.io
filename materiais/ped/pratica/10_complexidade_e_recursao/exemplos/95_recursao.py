# Objetivo: separar a descida de chamadas da volta de retornos.
# Domínio: inteiro n entre 0 e 10; não lê nem grava arquivos.
# Confira: soma(3) = 6; soma(0) = 0. Pilha máxima: n + 1 chamadas.
def soma(n, nivel=0):
    if not 0 <= n <= 10:
        raise ValueError("Use n entre 0 e 10")
    print("  " * nivel + f"entra soma({n})")
    if n == 0:
        print("  " * nivel + "retorna 0")
        return 0
    resultado = n + soma(n - 1, nivel + 1)
    print("  " * nivel + f"retorna {resultado}")
    return resultado


if __name__ == "__main__":
    print("Resultado:", soma(3))
