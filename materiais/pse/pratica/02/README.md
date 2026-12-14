# Aula 02 — Algoritmo, Pseudocódigo e Morse

Parte 1: Base e Acionamentos.

## Objetivo e domínio
Um algoritmo é a sequência de ações; o pseudocódigo é uma maneira de descrevê-la sem exigir sintaxe Python. No Morse internacional, ponto dura uma unidade, traço três, intervalo interno uma, intervalo entre letras três e entre palavras sete. Aqui a pausa final de 1,5 s é uma separação didática de sequências, com unidade de 0,25 s; não reproduz exatamente todos os espaçamentos internacionais.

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
Parte 3 — Exercício Prático (Sinalizador de Resultado de Ensaio) Em uma bancada de testes de qualidade, um sinalizador luminoso indica o resultado do ensaio emitindo uma letra em código Morse: Programa 1 — Aprovado ( P de Pass ): código .--. (curto, longo, longo, curto) no LED Verde ( GPIO 25 ). Programa 2 — Reprovado ( F de Fail ): código ..-. (curto, curto, longo, curto) no LED Vermelho ( GPIO 26 ). Regras de operação Escreva primeiro o pseudocódigo da letra sorteada para você ( P ou F ). Implemente o código em MicroPython usando constantes de tempo ( PONTO = 0.25 , TRACO = 0.75 , PAUSA_PULSO = 0.25 , PAUSA_LETRA = 1.5 ). Desafio em dupla: esconda o código e rode a simulação. Um colega observa apenas os pulsos do LED e precisa identificar se o ensaio deu P ou F . Verificação obrigatória ao final da aula: O colega conseguiu identificar a letra ( P ou F ) observando apenas o ritmo dos pulsos? A pausa longa ao final da letra permite saber claramente onde a sequência recomeça? Você consegue explicar qual trecho do código diferencia um pulso curto de um pulso longo?

## Critério de conferência
Anote cada acender/apagar e some as durações. Um buzzer passivo do simulador precisa de PWM para produzir um tom audível; apenas nível alto não equivale ao acionamento de um buzzer ativo físico.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_pseudocodigo.txt: text, pseudocodigo.
- 03_circuito_demonstracao.json: json, circuito_demonstracao.
- 04_demonstracao.py: python, demonstracao.
- 05_circuito_exercicio.json: json, circuito_exercicio.
- 06_gabarito.py: python, gabarito.
- 07_gabarito.py: python, gabarito.
