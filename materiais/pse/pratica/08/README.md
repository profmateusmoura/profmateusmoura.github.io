# Aula 08 — Seleção de Modos e Laço for

Parte 1: Base e Acionamentos.

## Objetivo e domínio
range(3) produz 0, 1 e 2: são três passagens, não quatro. Em cada passagem, uma rotina pode acender, esperar, apagar e esperar. input e sleep bloqueiam outras decisões desse fluxo; são adequados para esta bancada guiada.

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
Parte 3 — Exercício Prático (Teste de Canais de Válvulas) Uma bancada pneumática possui dois canais de válvulas (representados por LEDs) e um indicador de erro de comando: Válvula A (LED Verde): GPIO 25 . Válvula B (LED Amarelo): GPIO 26 . Indicador de Erro (LED Vermelho): GPIO 27 . Regras de operação Exiba um menu contínuo no terminal aceitando os comandos: "A" : aciona apenas a Válvula A exatamente 3 vezes ( 0.4 s ligada, 0.3 s desligada), imprimindo o número do acionamento. "B" : aciona apenas a Válvula B exatamente 3 vezes ( 0.4 s ligada, 0.3 s desligada). "C" (Teste Completo): alterna A depois B por 4 ciclos completos (garantindo que A e B nunca fiquem ligadas ao mesmo tempo). Qualquer outra entrada: imprime "Comando invalido" e pisca o LED Vermelho 2 vezes . Aceite tanto letras minúsculas quanto maiúsculas usando op = input(...).upper() . Verificação obrigatória ao final da aula: No modo A e no modo B , cada válvula aciona exatamente 3 vezes e para sozinha? No modo C (Teste Completo), a ordem é sempre A → B por 4 ciclos, sem acenderem juntas? Ao digitar um comando desconhecido (ex.: X ), apenas o LED Vermelho pisca 2 vezes?

## Critério de conferência
Anote as três passagens e o estado das duas saídas em cada uma. Não use esse menu bloqueante como supervisão de uma máquina que precisa detectar eventos continuamente.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
