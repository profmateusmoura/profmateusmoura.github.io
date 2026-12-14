# Aula 22: Filtro de Média Móvel e Filtro RC
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
sinal = [100, 104, 97, 102, 99, 200, 203, 198, 201, 200]
TAMANHO_JANELA = 5
janela = []

for amostra in sinal:
    janela.append(amostra)
    if len(janela) > TAMANHO_JANELA:
        janela.pop(0)  # Remove a amostra mais antiga

    media = sum(janela) / len(janela)
    print(f"Bruto: {amostra:3d} | Media({TAMANHO_JANELA}): {media:6.1f} | Janela: {janela}")
