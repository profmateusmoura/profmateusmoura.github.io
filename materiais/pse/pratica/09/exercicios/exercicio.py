"""AULA 09 — Laço while e Saída PWM

OBJETIVO E ENUNCIADO
Parte 4 — Exercício Prático (Alimentador Vibratório com Zona Morta) Um alimentador vibratório
industrial usa um potenciômetro ( GPIO 34 ) para ajustar a intensidade, uma chave de habilitação
( GPIO 18 , Pin.PULL_UP ) e uma saída PWM no GPIO 25 (LED verde simulando o driver MOSFET).
Regras de operação Trava de segurança na partida (laço while ): se o sistema for ligado com o
potenciômetro acima de 20% , o programa deve manter a saída zerada e ficar em um while
imprimindo "REDUZA O POTENCIOMETRO PARA INICIAR" até o operador abaixar para <= 20% . Zona
morta: com o sistema habilitado (chave em 0 ), qualquer ajuste abaixo de 20% mantém duty_u16(0)
(saída zerada). Faixa proporcional: de 20% até 100% , a saída PWM cresce linearmente de 0 até
65535 . Desabilitação imediata: se a chave for desligada ( 1 ) mesmo com o potenciômetro no
máximo, a saída deve ir na próxima verificação do programa para 0 . Verificação obrigatória ao
final da aula: Deixe o potenciômetro em 80% e reinicie o ESP32: o laço while bloqueou a partida
até você abaixar? Entre 0% e 19%, o duty_u16 permanece exatamente em 0 ? Com o potenciômetro em
100%, desligue a chave de habilitação e confirme que o LED apaga na próxima verificação do
programa.

CONFERÊNCIA
Em 1000 Hz, cada período dura 1 ms. Em 25%, a saída fica alta por aproximadamente 0,25 ms.
Confira zero, limite da zona morta e máximo; a desabilitação ocorre na próxima leitura do laço.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
