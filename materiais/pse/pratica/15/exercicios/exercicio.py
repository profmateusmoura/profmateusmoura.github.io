"""AULA 15 — Filtro de Mediana e Rejeição de Outliers

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (Proteção Contra Alarme Falso) Um sensor de nível de
vibração/distância ( GPIO 34 ) dispara um alarme quando a leitura ultrapassa o limiar de 2500 .
Porém, o acionamento de um motor próximo gera picos isolados de 4095 (simulados pelo botão PICO
no GPIO 18 ). LED Vermelho ( GPIO 26 ): Alarme controlado pela Média Móvel ( N = 5 ). LED Verde
( GPIO 25 ): Alarme controlado pela Mediana ( N = 5 ). Regras de operação Ajuste o potenciômetro
para um valor seguro próximo de 2100 (abaixo do limiar de 2500 ). Mantenha uma janela deslizante
de 5 amostras e calcule tanto a media quanto a mediana por meio de funções separadas. Acenda o
LED Vermelho se media >= 2500 e acenda o LED Verde se mediana >= 2500 . Dê um clique rápido no
botão PICO (injetando 1 amostra de 4095 ) e observe qual LED dispara alarme falso. Depois, gire
o potenciômetro de verdade acima de 2500 e confirme que ambos os alarmes disparam diante de uma
falha real sustentada. Verificação obrigatória ao final da aula: Com o potenciômetro em ~ 2100 ,
um clique rápido em PICO acende o LED Vermelho (Média), mas mantém o LED Verde (Mediana)
apagado? Ao girar o potenciômetro acima de 2500 de forma contínua, o LED Verde (Mediana) acende
corretamente? Você consegue explicar ao professor em que tipo de sensor (ex.: ultrassônico, IR
Sharp) o filtro de mediana é indispensável? Marco da Aula 15 — Distribuição dos 6 Projetos do
Parte 2 (Raiz vs. Digital): ao final desta aula, cada equipe recebe seu par de sensores ( NTC
vs. DS18B20, LDR vs. BH1750, Divisor vs. INA219, Potenciômetro vs. AS5600, IR Sharp vs. VL53L0X
ou Piezo vs. MPU-6050 ). A primeira conferência ocorre na Aula 17 .

CONFERÊNCIA
Com cinco valores, compare dois picos com três picos. Não trate toda mudança abrupta como
defeito do sensor: um alarme real também pode começar com um degrau.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
