"""AULA 34 — Controle PI e PID Básico com Anti-Windup

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (Estufa Térmica com PID Completo e Anti-Windup ) Evolua a estufa da
Aula 33 para um controlador PID completo ( KP = 10.0 , KI = 1.5 , KD = 2.0 ) com período fixo Ts
= 250 ms ( dt = 0.25 s ): Potenciômetro ( GPIO 34 ): Setpoint SP de 20 °C a 60 °C . NTC 10 kΩ (
GPIO 35 ): Temperatura medida PV via adc.read_uv() e Equação Beta. Chave Habilitação ( GPIO 18 ,
PULL_UP ): quando desligada ( 1 ), zera o PWM e zera a integral e o erro anterior . Aquecedor
PWM (LED Amarelo, GPIO 25 ) + LED Verde Estável ( GPIO 26 , acende se abs(erro) <= 1.0 °C ) .
Regras de operação Calcule os três termos ( P , I e D ) dentro do laço não bloqueante de 250 ms
. Aplique anti-windup limitando o termo I entre -50.0% e +50.0% . Sature a saída total u = P + I
+ D entre 0.0% e 100.0% antes de aplicar em duty_u16() . Quando a chave de habilitação for
desligada (ou em falha do NTC), zere integral = 0.0 , erro_ant = 0.0 e aquecedor.duty_u16(0) .
Imprima no console: SP | PV | P | I | D | PWM % . Verificação obrigatória ao final da aula:
Deixe SP acima de PV por vários segundos: o termo I para exatamente em +50.0% ( anti-windup
funcionando)? Mude rapidamente a temperatura do NTC no Wokwi: o termo D dá um pulso imediato na
direção oposta à variação? Desligue e religue a chave de habilitação: o termo I reinicia limpo
em 0.0% sem dar tranco no atuador?

CONFERÊNCIA
A derivada sobre o erro produz um pico se SP mudar bruscamente. Compare com derivada sobre PV e
filtragem. Não conclua que limitar I garante estabilidade; verifique sinal dos ganhos,
saturação, período de amostragem e dinâmica da planta.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
