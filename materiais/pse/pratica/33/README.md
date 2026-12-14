# Aula 33 — Controle em Malha Fechada (Proporcional P)

Parte 3: Controle e Conectividade.

## Objetivo e domínio
SP é o alvo, PV a variável medida e erro = SP − PV. Em um aquecedor, ganho positivo aumenta o comando quando está frio. O sinal seria diferente em um resfriador. Um controlador P pode ter erro permanente quando precisa de esforço de equilíbrio; isso depende da planta.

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
Parte 3 — Exercício Prático (Estufa Térmica Proporcional com NTC 10 kΩ) Uma estufa de secagem utiliza um NTC 10 kΩ ( GPIO 35 ) para medir a temperatura real ( PV ), um potenciômetro ( GPIO 34 ) para escolher a temperatura desejada ( SP entre 20 °C e 60 °C ) e uma chave de habilitação ( GPIO 18 , Pin.PULL_UP ). Resistência Aquecedora (LED Laranja/Amarelo PWM, GPIO 25 ): comandada pelo controlador P com KP = 12.0 (12% de potência por °C de erro). LED Verde ( GPIO 26 ): acende quando a temperatura está dentro da faixa de tolerância ( abs(erro) <= 1.5 °C ) e o sistema está habilitado. Regras de operação Execute a malha de controle a cada 250 ms usando time.ticks_ms() (sem time.sleep() ). Converta o potenciômetro ( GPIO 34 ) para SP entre 20.0 °C e 60.0 °C e leia a temperatura PV do NTC ( GPIO 35 ) pela equação Beta com adc.read_uv() . Se a chave de habilitação estiver desligada ( 1 ) ou o NTC retornar falha ( None ), zere na próxima verificação do programa o PWM ( 0 ) e apague o LED Verde. Com o sistema habilitado, calcule erro = SP - PV , aplique u = max(0.0, min(100.0, KP * erro)) com KP = 12.0 , acione o PWM e acenda o LED Verde se abs(erro) <= 1.5 . Imprima no console: SP | PV | Erro | PWM % | Status . Verificação obrigatória ao final da aula: Ajuste SP ≈ 40 °C e deixe o NTC em 25 °C (erro de +15 °C ): o PWM satura exatamente em 100.0% ? Suba o NTC para 36 °C (erro de +4 °C ): o PWM cai suavemente para perto de 48% ? Aproxime o NTC de 40 °C (erro entre -1.5 e +1.5 °C ): o LED Verde acende? Desligue a chave de habilitação e confirme o corte imediato do aquecedor. Marco da Aula 33 — Distribuição dos 6 Projetos do Parte 3 (Automação, Controle e Conectividade): ao final desta aula, cada equipe recebe sua planta integradora (combinando FSM, ticks_ms , controle em malha fechada e telemetria). A primeira conferência ocorre na Aula 35 .

## Critério de conferência
O potenciômetro e o NTC ajustáveis do Wokwi não respondem ao LED aquecedor. Aqui se inspeciona o cálculo do controlador com PV manual; isso não comprova estabilidade de uma planta térmica. Para estudar a malha, use uma planta simulada dinâmica ou uma bancada física supervisionada.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
