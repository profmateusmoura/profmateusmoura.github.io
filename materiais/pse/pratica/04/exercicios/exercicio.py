"""AULA 04 — Entrada Analógica (ADC1) e Console

OBJETIVO E ENUNCIADO
Parte 4 — Exercício Prático (Diagnóstico dos Canais de um Joystick) Um joystick analógico (
KY-023 ) reúne dois potenciômetros (eixos horizontal e vertical) e um botão central ( SEL ):
Eixo X ( HORZ ): ligado ao GPIO 34 (ADC1). Eixo Y ( VERT ): ligado ao GPIO 35 (ADC1). Botão
central ( SEL ): ligado ao GPIO 18 (configurar com Pin.PULL_UP ). Regras de operação Configure
os dois canais analógicos com ADC.ATTN_11DB e o botão central com Pin.PULL_UP . Exiba no
console, a cada 0.2 s , os valores de X , Y e o estado do Botão formatados em uma única linha
com f-string . Mova um eixo por vez e anote na tabela abaixo os valores observados em repouso
(centro) e nos dois extremos. Canal Pino (ADC1) Centro (repouso) Extremo 1 (esq / baixo) Extremo
2 (dir / cima) Eixo X GPIO 34 ~2048 Eixo Y GPIO 35 ~2048 Verificação obrigatória ao final da
aula: Ao mover o joystick apenas para cima/baixo, somente o valor de Y varia? Os extremos
atingem 0 e 4095 (confirmando que ATTN_11DB foi configurado)? Ao clicar no botão central do
joystick, o valor de SEL muda de 1 para 0 ?

CONFERÊNCIA
Registre mínimo, centro e máximo observados. Não conclua que uma configuração está correta
somente porque chegou a 4095: esse valor também pode significar saturação. Use ADC1 nos
exercícios com Wi-Fi.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
