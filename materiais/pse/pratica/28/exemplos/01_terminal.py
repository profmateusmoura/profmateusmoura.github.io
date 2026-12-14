# Aula 28: Menu de Operação e Relatório Padronizado
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
def formatar_relatorio(bruta, filtrada, digital, unidade="C"):
    erro = abs(filtrada - digital) / (digital + 273.15) * 100.0
    return (f"Raiz Bruta: {bruta:6.2f}{unidade} | "
            f"Raiz Filtrada: {filtrada:6.2f}{unidade} | "
            f"Digital: {digital:6.2f}{unidade} | "
            f"Dif.K: {erro:5.2f}%")

filtro_atual = "MEDIA"
janela_n = 5

print(formatar_relatorio(26.40, 25.35, 25.00))

cmd = input("Comando (F=Filtro, N=Janela): ").strip().upper()
if cmd == "F":
    filtro_atual = "MEDIANA" if filtro_atual == "MEDIA" else "MEDIA"
    print("Filtro alterado para:", filtro_atual)
elif cmd == "N":
    try:
        novo_n = int(input("Novo tamanho impar (3, 5 ou 7): "))
        if novo_n in (3, 5, 7):
            janela_n = novo_n
            print("Janela atualizada para:", janela_n)
        else:
            print("ERRO: Escolha apenas 3, 5 ou 7.")
    except ValueError:
        print("ERRO: Digite um numero inteiro valido!")
else:
    print("ERRO: Comando desconhecido.")
