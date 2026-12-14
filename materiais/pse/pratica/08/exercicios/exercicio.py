"""AULA 08 — Seleção de Modos e Laço for

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (Teste de Canais de Válvulas) Uma bancada pneumática possui dois
canais de válvulas (representados por LEDs) e um indicador de erro de comando: Válvula A (LED
Verde): GPIO 25 . Válvula B (LED Amarelo): GPIO 26 . Indicador de Erro (LED Vermelho): GPIO 27 .
Regras de operação Exiba um menu contínuo no terminal aceitando os comandos: "A" : aciona apenas
a Válvula A exatamente 3 vezes ( 0.4 s ligada, 0.3 s desligada), imprimindo o número do
acionamento. "B" : aciona apenas a Válvula B exatamente 3 vezes ( 0.4 s ligada, 0.3 s
desligada). "C" (Teste Completo): alterna A depois B por 4 ciclos completos (garantindo que A e
B nunca fiquem ligadas ao mesmo tempo). Qualquer outra entrada: imprime "Comando invalido" e
pisca o LED Vermelho 2 vezes . Aceite tanto letras minúsculas quanto maiúsculas usando op =
input(...).upper() . Verificação obrigatória ao final da aula: No modo A e no modo B , cada
válvula aciona exatamente 3 vezes e para sozinha? No modo C (Teste Completo), a ordem é sempre A
→ B por 4 ciclos, sem acenderem juntas? Ao digitar um comando desconhecido (ex.: X ), apenas o
LED Vermelho pisca 2 vezes?

CONFERÊNCIA
Anote as três passagens e o estado das duas saídas em cada uma. Não use esse menu bloqueante
como supervisão de uma máquina que precisa detectar eventos continuamente.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
