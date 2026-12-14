"""AULA 33 — Controle em Malha Fechada (Proporcional P)

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (Estufa Térmica Proporcional com NTC 10 kΩ) Uma estufa de secagem
utiliza um NTC 10 kΩ ( GPIO 35 ) para medir a temperatura real ( PV ), um potenciômetro ( GPIO
34 ) para escolher a temperatura desejada ( SP entre 20 °C e 60 °C ) e uma chave de habilitação
( GPIO 18 , Pin.PULL_UP ). Resistência Aquecedora (LED Laranja/Amarelo PWM, GPIO 25 ): comandada
pelo controlador P com KP = 12.0 (12% de potência por °C de erro). LED Verde ( GPIO 26 ): acende
quando a temperatura está dentro da faixa de tolerância ( abs(erro) <= 1.5 °C ) e o sistema está
habilitado. Regras de operação Execute a malha de controle a cada 250 ms usando time.ticks_ms()
(sem time.sleep() ). Converta o potenciômetro ( GPIO 34 ) para SP entre 20.0 °C e 60.0 °C e leia
a temperatura PV do NTC ( GPIO 35 ) pela equação Beta com adc.read_uv() . Se a chave de
habilitação estiver desligada ( 1 ) ou o NTC retornar falha ( None ), zere na próxima
verificação do programa o PWM ( 0 ) e apague o LED Verde. Com o sistema habilitado, calcule erro
= SP - PV , aplique u = max(0.0, min(100.0, KP * erro)) com KP = 12.0 , acione o PWM e acenda o
LED Verde se abs(erro) <= 1.5 . Imprima no console: SP | PV | Erro | PWM % | Status .
Verificação obrigatória ao final da aula: Ajuste SP ≈ 40 °C e deixe o NTC em 25 °C (erro de +15
°C ): o PWM satura exatamente em 100.0% ? Suba o NTC para 36 °C (erro de +4 °C ): o PWM cai
suavemente para perto de 48% ? Aproxime o NTC de 40 °C (erro entre -1.5 e +1.5 °C ): o LED Verde
acende? Desligue a chave de habilitação e confirme o corte imediato do aquecedor. Marco da Aula
33 — Distribuição dos 6 Projetos do Parte 3 (Automação, Controle e Conectividade): ao final
desta aula, cada equipe recebe sua planta integradora (combinando FSM, ticks_ms , controle em
malha fechada e telemetria). A primeira conferência ocorre na Aula 35 .

CONFERÊNCIA
O potenciômetro e o NTC ajustáveis do Wokwi não respondem ao LED aquecedor. Aqui se inspeciona o
cálculo do controlador com PV manual; isso não comprova estabilidade de uma planta térmica. Para
estudar a malha, use uma planta simulada dinâmica ou uma bancada física supervisionada.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
