# Aula 06 — Condicionais ( if/elif/else ) e Histerese

Parte 1: Base e Acionamentos.

## Objetivo e domínio
Uma comparação com um único limiar não tem memória: perto dele, ruído pode alternar a saída a cada leitura. Com dois limiares, a região intermediária conserva o estado anterior. Isso difere de uma zona morta que simplesmente impõe saída zero.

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
Parte 3 — Exercício Prático (Controle de Iluminação com LDR e Histerese) Um galpão utiliza um módulo LDR (sensor de luminosidade) no GPIO 34 , uma chave Manual / Automático no GPIO 18 ( Pin.PULL_UP ) e uma lâmpada (LED amarelo) no GPIO 25 . Atenção ao módulo LDR no Wokwi: no componente wokwi-photoresistor-sensor , a saída analógica AO funciona de forma inversa à luz: quanto mais escuro, maior o valor do ADC (próximo de 4095 ); quanto mais claro, menor o valor (próximo de 0 ). Clique sobre o sensor durante a simulação para ajustar o nível de lux . Regras de operação Modo Manual (chave em 0 ): a lâmpada fica sempre acesa , ignorando o LDR. Modo Automático (chave em 1 ): Quando escurecer ( ADC >= 2500 ), acender a lâmpada. Quando clarear ( ADC <= 1500 ), apagar a lâmpada. Entre 1501 e 2499 , manter o estado atual (faixa de histerese). Imprima no console o modo atual ( MANUAL ou AUTO ), a leitura do LDR e o estado da lâmpada. Verificação obrigatória ao final da aula: No modo AUTO , ajuste o LDR para o escuro até a lâmpada acender e depois leve o valor para perto de 2000 — ela permanece acesa? Agora clareie até apagar e volte o valor para perto de 2000 — ela permanece apagada? Mude a chave para MANUAL com o ambiente bem claro e confirme se a lâmpada acende na próxima verificação do programa.

## Critério de conferência
Visite a região intermediária primeiro vindo do escuro e depois vindo do claro. A mesma leitura deve permitir dois estados diferentes, porque o histórico é diferente.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
