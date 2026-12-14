# Aula 12 — Divisor de Tensão e adc.read_uv()

Parte 2: Sensores e Sinais.

## Objetivo e domínio
Use R1 = 22 kΩ entre Vin e Vout e R2 = 3,3 kΩ entre Vout e GND. Em 14,7 V, Vout ≈ 1,917 V. No circuito Wokwi da bateria, o potenciômetro substitui Vout: os dois resistores de 10 kΩ pertencem a outro canal, a referência de 1,65 V. Nunca conecte a bateria diretamente ao potenciômetro ou ao GPIO.

## Montagem e execução
ESP32 DevKitC clássico (WROOM), MicroPython. Os exemplos que importam machine,
network, framebuf, dht ou micropython não executam em CPython comum.
No Wokwi, crie um projeto ESP32 MicroPython. Use SOMENTE o circuito do exemplo
ou exercício escolhido. Copie o respectivo programa para main.py.
Os JSON de circuito são diagram.json, não arquivos de configuração do programa.
Não concatene os programas: eles são alternativas independentes, alguns com laço infinito.
No terminal, Ctrl+C interrompe o programa. Pare a simulação antes de alterar fios.
As entradas permitidas, pinos, tempos e saídas esperadas estão no enunciado abaixo.
Para OLED, copie bibliotecas/ssd1306.py para a raiz do projeto.
Para MQTT, instale umqtt.simple conforme instruções do README geral.

## Exercício
Parte 3 — Exercício Prático (Monitor de Bateria 12 V + Referência de Divisor Real) Vamos montar dois canais no ADC1 do ESP32: Canal de Referência ( GPIO 35 ): um divisor de tensão físico real formado por dois resistores de 10 kΩ entre 3V3 e GND (deve marcar ~ 1,65 V ). Canal da Bateria ( GPIO 34 ): um potenciômetro que simula a saída Vout de um divisor R1 = 22 kΩ / R2 = 3,3 kΩ ligado a uma bateria automotiva (0 a 25,3 V no modelo ideal; para simular 14,7 V, ajuste Vout até cerca de 1,917 V). Regras de operação Crie a função ler_volts(canal_adc) usando canal_adc.read_uv() / 1_000_000 . Crie a função recuperar_vin(vout, r1, r2) para calcular a tensão real da bateria a partir de GPIO 34 (com R1 = 10000 e R2 = 3300 ). Crie a função status_bateria(vin) que retorna: "DESCARREGADA" se vin 13.0 Imprima no console a leitura do divisor fixo ( GPIO 35 ), o Vout lido no GPIO 34 , a tensão Vin reconstruída e o status da bateria. Verificação obrigatória ao final da aula: O divisor físico de dois resistores de 10 kΩ no GPIO 35 marca próximo de 1.65 V ? Ao girar o potenciômetro do GPIO 34 até o máximo (3,3 V), o Vin reconstruído chega próximo de 13.3 V ( SOBRETENSAO )? Na bancada física, meça o ponto médio dos dois resistores de 10 kΩ com o multímetro e compare com o valor impresso por read_uv() .

## Critério de conferência
Calcule antes de montar, confira tolerâncias e meça com multímetro. read_uv utiliza a calibração disponível no port/firmware; não elimina ruído, saturação nem incerteza. O limite de tensão do pino não é sinônimo de faixa de medição do ADC.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
