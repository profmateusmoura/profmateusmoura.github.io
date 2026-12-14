# Aula 15 — Filtro de Mediana e Rejeição de Outliers

Parte 2: Sensores e Sinais.

## Objetivo e domínio
Para uma janela ímpar, ordene uma cópia e escolha o elemento central. Ela resiste a poucos valores extremos, mas pode atrasar uma mudança verdadeira. Durante o preenchimento inicial, a janela pode ter tamanho par: os exemplos adotam a mediana superior para simplificar; a mediana estatística usual faz a média dos dois centrais.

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
Parte 3 — Exercício Prático (Proteção Contra Alarme Falso) Um sensor de nível de vibração/distância ( GPIO 34 ) dispara um alarme quando a leitura ultrapassa o limiar de 2500 . Porém, o acionamento de um motor próximo gera picos isolados de 4095 (simulados pelo botão PICO no GPIO 18 ). LED Vermelho ( GPIO 26 ): Alarme controlado pela Média Móvel ( N = 5 ). LED Verde ( GPIO 25 ): Alarme controlado pela Mediana ( N = 5 ). Regras de operação Ajuste o potenciômetro para um valor seguro próximo de 2100 (abaixo do limiar de 2500 ). Mantenha uma janela deslizante de 5 amostras e calcule tanto a media quanto a mediana por meio de funções separadas. Acenda o LED Vermelho se media >= 2500 e acenda o LED Verde se mediana >= 2500 . Dê um clique rápido no botão PICO (injetando 1 amostra de 4095 ) e observe qual LED dispara alarme falso. Depois, gire o potenciômetro de verdade acima de 2500 e confirme que ambos os alarmes disparam diante de uma falha real sustentada. Verificação obrigatória ao final da aula: Com o potenciômetro em ~ 2100 , um clique rápido em PICO acende o LED Vermelho (Média), mas mantém o LED Verde (Mediana) apagado? Ao girar o potenciômetro acima de 2500 de forma contínua, o LED Verde (Mediana) acende corretamente? Você consegue explicar ao professor em que tipo de sensor (ex.: ultrassônico, IR Sharp) o filtro de mediana é indispensável? Marco da Aula 15 — Distribuição dos 6 Projetos do Parte 2 (Raiz vs. Digital): ao final desta aula, cada equipe recebe seu par de sensores ( NTC vs. DS18B20, LDR vs. BH1750, Divisor vs. INA219, Potenciômetro vs. AS5600, IR Sharp vs. VL53L0X ou Piezo vs. MPU-6050 ). A primeira conferência ocorre na Aula 17 .

## Critério de conferência
Com cinco valores, compare dois picos com três picos. Não trate toda mudança abrupta como defeito do sensor: um alarme real também pode começar com um degrau.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
