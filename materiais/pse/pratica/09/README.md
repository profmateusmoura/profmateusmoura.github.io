# Aula 09 — Laço while e Saída PWM

Parte 1: Base e Acionamentos.

## Objetivo e domínio
PWM alterna nível alto e baixo. A frequência informa quantos ciclos existem por segundo; o duty informa a fração ligada. duty_u16 vai de 0 a 65535 e não depende de uma resolução ADC de 12 bits. O LED representa um driver, não deve ser substituído diretamente por um motor.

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
Parte 4 — Exercício Prático (Alimentador Vibratório com Zona Morta) Um alimentador vibratório industrial usa um potenciômetro ( GPIO 34 ) para ajustar a intensidade, uma chave de habilitação ( GPIO 18 , Pin.PULL_UP ) e uma saída PWM no GPIO 25 (LED verde simulando o driver MOSFET). Regras de operação Trava de segurança na partida (laço while ): se o sistema for ligado com o potenciômetro acima de 20% , o programa deve manter a saída zerada e ficar em um while imprimindo "REDUZA O POTENCIOMETRO PARA INICIAR" até o operador abaixar para <= 20% . Zona morta: com o sistema habilitado (chave em 0 ), qualquer ajuste abaixo de 20% mantém duty_u16(0) (saída zerada). Faixa proporcional: de 20% até 100% , a saída PWM cresce linearmente de 0 até 65535 . Desabilitação imediata: se a chave for desligada ( 1 ) mesmo com o potenciômetro no máximo, a saída deve ir na próxima verificação do programa para 0 . Verificação obrigatória ao final da aula: Deixe o potenciômetro em 80% e reinicie o ESP32: o laço while bloqueou a partida até você abaixar? Entre 0% e 19%, o duty_u16 permanece exatamente em 0 ? Com o potenciômetro em 100%, desligue a chave de habilitação e confirme que o LED apaga na próxima verificação do programa.

## Critério de conferência
Em 1000 Hz, cada período dura 1 ms. Em 25%, a saída fica alta por aproximadamente 0,25 ms. Confira zero, limite da zona morta e máximo; a desabilitação ocorre na próxima leitura do laço.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
