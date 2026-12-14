# Aula 01 — Primeiro Programa e Saídas Digitais

Parte 1: Base e Acionamentos.

## Objetivo e domínio
Imagine um indicador de prontidão de uma bancada. A configuração dos pinos e o teste de lâmpadas acontecem uma vez. O corpo de while True repete enquanto a placa estiver executando. Desligar a simulação encerra essa execução; reiniciar começa novamente pela configuração.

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
Parte 4 — Exercício Prático (Guia de Montagem Manual) Substitua o conteúdo da aba diagram.json pelo circuito abaixo. Ele representa uma estação de montagem manual com dois LEDs : LED Peça A (Verde): ligado ao GPIO 25 . LED Peça B (Amarelo): ligado ao GPIO 26 . Regras de operação Ao ligar ou reiniciar o ESP32, os dois LEDs acendem juntos por 1 segundo (teste de lâmpadas) e depois apagam por 0,5 segundo. No ciclo contínuo, acenda apenas o LED Peça A por 2 segundos (imprimindo "Inserir Peca A" no terminal). Em seguida, apague A e acenda apenas o LED Peça B por 1,5 segundo (imprimindo "Inserir Peca B" no terminal). Apague ambos por 1 segundo (intervalo de retirada do conjunto) e reinicie o ciclo. Verificação obrigatória ao final da aula: Reinicie a simulação e confirme se o teste de lâmpadas ocorre apenas uma vez. Confirme que os dois LEDs nunca ficam acesos juntos durante o ciclo de montagem. Aponte para o professor qual linha do seu código garante que a Peça A acenda antes da Peça B.

## Critério de conferência
Desenhe uma linha do tempo: teste inicial → pausa → peça A → peça B → retirada. Ao reiniciar, a primeira etapa reaparece; entre dois ciclos normais, ela não reaparece.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
- 06_gabarito.py: python, gabarito.
