# Aula 11: Funções, Parâmetros, Retorno e Escopo
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
def adc_para_escala(leitura, valor_min, valor_max):
    # Variavel 'escala' existe apenas dentro desta funcao (escopo local)
    escala = valor_min + (leitura * (valor_max - valor_min)) / 4095
    return escala

angulo = adc_para_escala(2048, 0, 90)
pressao = adc_para_escala(4095, 0, 10)

print(f"Angulo: {angulo:.1f} graus | Pressao: {pressao:.1f} bar")
