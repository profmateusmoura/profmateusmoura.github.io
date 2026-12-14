# Aula 23 — Interrupções de Hardware ( Pin.irq ) e Flags

Parte 3: Controle e Conectividade.

## Objetivo e domínio
A ISR deve ser curta. Reserve o buffer de exceção, evite impressão/alocação na ISR e copie contadores compartilhados em uma seção crítica curta. Ler e depois zerar sem proteger pode perder um pulso entre as duas instruções.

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
Parte 3 — Exercício Prático (Tacômetro / Contador de Pulsos por IRQ) Um eixo de esteira possui um disco com 4 furos por volta lido por um sensor óptico (simulado pelo botão PULSO no GPIO 18 ). Um segundo botão RESET ( GPIO 19 ) zera o total acumulado. Botão PULSO ( GPIO 18 , PULL_UP ): configurado com Pin.irq(trigger=Pin.IRQ_FALLING) . Botão RESET ( GPIO 19 , PULL_UP ): zera o total acumulado de pulsos. LED Verde ( GPIO 25 ): indica velocidade normal ( = 60 RPM , ou seja, 4 ou mais pulsos em 1 segundo). Debounce dentro da ISR: como botões mecânicos vibram, compare time.ticks_diff(agora, ultimo_pulso) >= 40 dentro da ISR antes de somar +1 . Assim você elimina repiques sem usar time.sleep() ! Regras de operação Na ISR do botão PULSO , incremente pulsos_janela += 1 e pulsos_total += 1 (com debounce de 40 ms via ticks_ms() ). No loop principal, a cada 1000 ms (usando ticks_ms() , sem sleep ): Copie pulsos_janela para uma variável local e zere pulsos_janela = 0 . Calcule rpm = (pulsos_1s / 4) * 60 . Acenda o LED Vermelho se rpm >= 60 ; caso contrário, mantenha o LED Verde aceso. Imprima: Pulsos/s: X | Velocidade: Y RPM | Total: Z . Ao pressionar RESET , zere pulsos_total e imprima "Contador total zerado." . Verificação obrigatória ao final da aula: Sem clicar em PULSO , a velocidade cai para 0 RPM no segundo seguinte e o LED Verde fica aceso? Clique rapidamente 4 ou mais vezes em 1 segundo: a velocidade passa de 60 RPM e o LED Vermelho acende? Confirme que não há nenhum print() nem time.sleep() dentro da função ISR.

## Critério de conferência
O RPM usa a duração real da janela. O bloqueio de 40 ms foi escolhido para o botão: limita a cerca de 25 eventos/s, aproximadamente 375 RPM com quatro pulsos por volta. Remova ou redimensione esse filtro para um encoder real. O total do exemplo é limitado e volta a zero após um bilhão de pulsos.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
