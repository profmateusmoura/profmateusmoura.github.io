# Aula 26 — Controle PI e PID Básico com Anti-Windup

Parte 3: Controle e Conectividade.

## Objetivo e domínio
Os exemplos usam limitação do acumulador/termo I, uma forma simples de anti-windup por clamping. Ela não equivale à integração condicional que congela o crescimento durante saturação da saída. O dt do firmware é o tempo efetivamente decorrido, em segundos.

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
Parte 3 — Exercício Prático (Estufa Térmica com PID Completo e Anti-Windup ) Evolua a estufa da Aula 25 para um controlador PID completo ( KP = 10.0 , KI = 1.5 , KD = 2.0 ) com período fixo Ts = 250 ms ( dt = 0.25 s ): Potenciômetro ( GPIO 34 ): Setpoint SP de 20 °C a 60 °C . NTC 10 kΩ ( GPIO 35 ): Temperatura medida PV via adc.read_uv() e Equação Beta. Chave Habilitação ( GPIO 18 , PULL_UP ): quando desligada ( 1 ), zera o PWM e zera a integral e o erro anterior . Aquecedor PWM (LED Amarelo, GPIO 25 ) + LED Verde Estável ( GPIO 26 , acende se abs(erro) <= 1.0 °C ) . Regras de operação Calcule os três termos ( P , I e D ) dentro do laço não bloqueante de 250 ms . Aplique anti-windup limitando o termo I entre -50.0% e +50.0% . Sature a saída total u = P + I + D entre 0.0% e 100.0% antes de aplicar em duty_u16() . Quando a chave de habilitação for desligada (ou em falha do NTC), zere integral = 0.0 , erro_ant = 0.0 e aquecedor.duty_u16(0) . Imprima no console: SP | PV | P | I | D | PWM % . Verificação obrigatória ao final da aula: Deixe SP acima de PV por vários segundos: o termo I para exatamente em +50.0% ( anti-windup funcionando)? Mude rapidamente a temperatura do NTC no Wokwi: o termo D dá um pulso imediato na direção oposta à variação? Desligue e religue a chave de habilitação: o termo I reinicia limpo em 0.0% sem dar tranco no atuador?

## Critério de conferência
A derivada sobre o erro produz um pico se SP mudar bruscamente. Compare com derivada sobre PV e filtragem. Não conclua que limitar I garante estabilidade; verifique sinal dos ganhos, saturação, período de amostragem e dinâmica da planta.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
