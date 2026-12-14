# Aula 11 — Entradas Digitais, Pull-down e Pin.PULL_UP

Parte 1: Base e Acionamentos.

## Objetivo e domínio
Com PULL_UP, o pino solto lê 1 e pressionado lê 0. A expressão acionado = pino.value() == 0 traduz o nível elétrico em significado. Um resistor de pull não fornece potência à carga: ele evita uma entrada indefinida.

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
Parte 4 — Exercício Prático (Diagnóstico de Pedal e Sensor de Presença) Uma bancada possui dois dispositivos de entrada com ligações físicas diferentes: Pedal do Operador ( GPIO 18 ): ligado com pull-down externo (pressionado = 1 ). Sensor de Presença de Peça ( GPIO 19 ): ligado com Pin.PULL_UP interno (peça presente = 0 ). Regras de operação Programe o ESP32 para que o LED Verde ( GPIO 25 ) acenda somente quando o Pedal estiver pressionado. Programe o LED Amarelo ( GPIO 26 ) para acender somente quando o Sensor de Presença estiver acionado (ou seja, você precisará inverter a lógica do PULL_UP no código!). Imprima no terminal a leitura bruta dos pinos e o estado lógico real de cada dispositivo. Teste as 4 combinações possíveis : (1) nenhum acionado, (2) só pedal, (3) só sensor, (4) ambos acionados. Verificação obrigatória ao final da aula: Com os dois botões soltos, ambos os LEDs permanecem apagados? Você conferiu no terminal que, com ambos acionados, o GPIO 18 lê 1 enquanto o GPIO 19 lê 0 ? Você consegue explicar ao professor por que dois acionamentos físicos produzem níveis elétricos diferentes?

## Critério de conferência
Monte a tabela de quatro combinações antes do código. Nunca configure pull interno nos GPIO 34–39 do ESP32 clássico: esses pinos são apenas entradas e não possuem esse recurso.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
