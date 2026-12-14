# Aula 12 — Entrada Analógica (ADC1) e Console

Parte 1: Base e Acionamentos.

## Objetivo e domínio
A resolução de 12 bits produz 4096 códigos: 0 até 4095. Os exemplos fixam WIDTH_12BIT. A conversão bruto × 3,3 / 4095 é um modelo ideal do exercício, não uma calibração da placa. ATTN_11DB amplia a faixa de medição, mas o ESP32 clássico não mede linearmente toda a faixa de 0–3,3 V.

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
Parte 4 — Exercício Prático (Diagnóstico dos Canais de um Joystick) Um joystick analógico ( KY-023 ) reúne dois potenciômetros (eixos horizontal e vertical) e um botão central ( SEL ): Eixo X ( HORZ ): ligado ao GPIO 34 (ADC1). Eixo Y ( VERT ): ligado ao GPIO 35 (ADC1). Botão central ( SEL ): ligado ao GPIO 18 (configurar com Pin.PULL_UP ). Regras de operação Configure os dois canais analógicos com ADC.ATTN_11DB e o botão central com Pin.PULL_UP . Exiba no console, a cada 0.2 s , os valores de X , Y e o estado do Botão formatados em uma única linha com f-string . Mova um eixo por vez e anote na tabela abaixo os valores observados em repouso (centro) e nos dois extremos. Canal Pino (ADC1) Centro (repouso) Extremo 1 (esq / baixo) Extremo 2 (dir / cima) Eixo X GPIO 34 ~2048 Eixo Y GPIO 35 ~2048 Verificação obrigatória ao final da aula: Ao mover o joystick apenas para cima/baixo, somente o valor de Y varia? Os extremos atingem 0 e 4095 (confirmando que ATTN_11DB foi configurado)? Ao clicar no botão central do joystick, o valor de SEL muda de 1 para 0 ?

## Critério de conferência
Registre mínimo, centro e máximo observados. Não conclua que uma configuração está correta somente porque chegou a 4095: esse valor também pode significar saturação. Use ADC1 nos exercícios com Wi-Fi.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
