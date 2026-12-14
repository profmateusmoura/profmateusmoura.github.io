"""AULA 10 — Algoritmo, Pseudocódigo e Morse

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (Sinalizador de Resultado de Ensaio) Em uma bancada de testes de
qualidade, um sinalizador luminoso indica o resultado do ensaio emitindo uma letra em código
Morse: Programa 1 — Aprovado ( P de Pass ): código .--. (curto, longo, longo, curto) no LED
Verde ( GPIO 25 ). Programa 2 — Reprovado ( F de Fail ): código ..-. (curto, curto, longo,
curto) no LED Vermelho ( GPIO 26 ). Regras de operação Escreva primeiro o pseudocódigo da letra
sorteada para você ( P ou F ). Implemente o código em MicroPython usando constantes de tempo (
PONTO = 0.25 , TRACO = 0.75 , PAUSA_PULSO = 0.25 , PAUSA_LETRA = 1.5 ). Desafio em dupla:
esconda o código e rode a simulação. Um colega observa apenas os pulsos do LED e precisa
identificar se o ensaio deu P ou F . Verificação obrigatória ao final da aula: O colega
conseguiu identificar a letra ( P ou F ) observando apenas o ritmo dos pulsos? A pausa longa ao
final da letra permite saber claramente onde a sequência recomeça? Você consegue explicar qual
trecho do código diferencia um pulso curto de um pulso longo?

CONFERÊNCIA
Anote cada acender/apagar e some as durações. Um buzzer passivo do simulador precisa de PWM para
produzir um tom audível; apenas nível alto não equivale ao acionamento de um buzzer ativo
físico.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
