# Aula 05: Operadores, Conversão de Escala e Limites
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
leitura_adc = 2048
porcentagem = (leitura_adc * 100) / 4095

print(f"Leitura: {leitura_adc} -> {porcentagem:.1f}%")
print("Abaixo de 50%?", porcentagem < 50.0)
print("Pelo menos 50%?", porcentagem >= 50.0)
