# Aula 32 — Atuadores: Servo Motor e Ponte H

Parte 3: Controle e Conectividade.

## Objetivo e domínio
O pulso PWM pede um ângulo ao servo; a variável impressa indica o ângulo comandado, não o ângulo efetivamente medido. 0,5–2,5 ms é a faixa do modelo Wokwi, não uma especificação universal. Alimente o servo físico por fonte apropriada, com GND comum e sem exigir corrente do GPIO.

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
Parte 3 — Exercício Prático (Estação Combinada: Comporta Servo + Esteira Ponte H) Uma estação de triagem possui dois atuadores simultâneos controlados sem time.sleep() : Comporta Desviadora (Servo no GPIO 25 ): controlada pelo Potenciômetro 1 ( GPIO 34 ) , com limite de segurança entre 30° e 150° . Esteira DC com Ponte H (simulada pelos 3 sinais reais do driver L298N): IN1 (LED Verde, GPIO 26 ) = Sentido Horário (Botão HOR no GPIO 18 ). IN2 (LED Amarelo, GPIO 27 ) = Sentido Anti-horário (Botão ANTI no GPIO 19 ). ENA (LED Azul em PWM 1000 Hz, GPIO 14 ) = Velocidade ajustada pelo Potenciômetro 2 ( GPIO 35 ) . Regras de operação Servo ( GPIO 25 ): mapeie o Potenciômetro 1 para a faixa segura de 38° a 150° (nunca ultrapassando esses limites). Ponte H ( IN1, IN2, ENA ): Se HOR e ANTI forem pressionados juntos: intertravamento ( IN1=0, IN2=0, ENA=0 ). Se apenas HOR : IN1=1, IN2=0 e ENA recebe o PWM proporcional do Potenciômetro 2. Se apenas ANTI : IN1=0, IN2=1 e ENA recebe o PWM proporcional do Potenciômetro 2. Se nenhum botão: IN1=0, IN2=0, ENA=0 . Envie o resumo no console a cada 500 ms usando time.ticks_ms() : Servo: XX° | Esteira: [ESTADO] | Vel: YY% . Verificação obrigatória ao final da aula: Gire o Potenciômetro 1 de ponta a ponta e confirme que o servo para exatamente em 30° e 150° . Segure HOR e gire o Potenciômetro 2: o brilho do LED Azul ( ENA ) varia suavemente junto com o LED Verde ( IN1 ) aceso? Pressione HOR e ANTI ao mesmo tempo: todos os 3 LEDs da Ponte H apagam na próxima verificação do programa?

## Critério de conferência
Para inverter a ponte H, primeiro zere ENA e ambas as entradas, aguarde o intervalo exigido pelo driver e só então habilite o novo sentido. O exercício usa LEDs: o intervalo de 10 ms é didático. A função de frenagem/roda livre depende do driver real.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
