"""AULA 20 — Divisor de Tensão e adc.read_uv()

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (Monitor de Bateria 12 V + Referência de Divisor Real) Vamos montar
dois canais no ADC1 do ESP32: Canal de Referência ( GPIO 35 ): um divisor de tensão físico real
formado por dois resistores de 10 kΩ entre 3V3 e GND (deve marcar ~ 1,65 V ). Canal da Bateria (
GPIO 34 ): um potenciômetro que simula a saída Vout de um divisor R1 = 22 kΩ / R2 = 3,3 kΩ
ligado a uma bateria automotiva (0 a 25,3 V no modelo ideal; para simular 14,7 V, ajuste Vout
até cerca de 1,917 V). Regras de operação Crie a função ler_volts(canal_adc) usando
canal_adc.read_uv() / 1_000_000 . Crie a função recuperar_vin(vout, r1, r2) para calcular a
tensão real da bateria a partir de GPIO 34 (com R1 = 10000 e R2 = 3300 ). Crie a função
status_bateria(vin) que retorna: "DESCARREGADA" se vin 13.0 Imprima no console a leitura do
divisor fixo ( GPIO 35 ), o Vout lido no GPIO 34 , a tensão Vin reconstruída e o status da
bateria. Verificação obrigatória ao final da aula: O divisor físico de dois resistores de 10 kΩ
no GPIO 35 marca próximo de 1.65 V ? Ao girar o potenciômetro do GPIO 34 até o máximo (3,3 V), o
Vin reconstruído chega próximo de 13.3 V ( SOBRETENSAO )? Na bancada física, meça o ponto médio
dos dois resistores de 10 kΩ com o multímetro e compare com o valor impresso por read_uv() .

CONFERÊNCIA
Calcule antes de montar, confira tolerâncias e meça com multímetro. read_uv utiliza a calibração
disponível no port/firmware; não elimina ruído, saturação nem incerteza. O limite de tensão do
pino não é sinônimo de faixa de medição do ADC.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
