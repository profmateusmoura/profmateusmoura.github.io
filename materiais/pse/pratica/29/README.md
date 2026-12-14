# Aula 29 — Temporização Não Bloqueante ( ticks_ms )

Parte 3: Controle e Conectividade.

## Objetivo e domínio
Guarde a marca anterior e teste ticks_diff(agora, anterior) contra o período. Não subtraia ticks diretamente: o contador dá a volta. Cada tarefa deve devolver o controle rapidamente para que outra tarefa possa executar.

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
Parte 3 — Exercício Prático (Painel Multitarefa com 3 Ritmos + Emergência) Uma estação de supervisão precisa executar quatro tarefas simultâneas sem usar nenhum time.sleep() bloqueante no loop principal: LED Verde ( GPIO 25 ): sinalizador de vida ( heartbeat ), pisca a cada 500 ms . LED Azul ( GPIO 26 ): ciclo de bomba auxiliar, pisca a cada 1200 ms . Potenciômetro ( GPIO 34 ): telemetria enviada ao console a cada 2000 ms ( ADC e tensão via read_uv() ). Botão Emergência ( GPIO 18 , PULL_UP ) + LED Vermelho ( GPIO 27 ): enquanto pressionado, apaga na próxima verificação do programa Verde e Azul, acende o Vermelho e pausa os piscas sem atraso. Regras de operação Proibido usar time.sleep() dentro do while True: principal. Mantenha três variáveis de tempo independentes: t_verde ( 500 ms ), t_azul ( 1200 ms ) e t_telemetria ( 2000 ms ). Quando o botão de Emergência estiver pressionado ( 0 ), apague na próxima verificação do programa os LEDs Verde e Azul e acenda o LED Vermelho. Ao soltar a Emergência, o LED Vermelho apaga e as tarefas periódicas retomam normalmente. Verificação obrigatória ao final da aula: Os LEDs Verde ( 500 ms ) e Azul ( 1200 ms ) piscam em ritmos claramente diferentes e independentes? A telemetria do potenciômetro aparece no console exatamente a cada 2 segundos sem afetar o ritmo dos LEDs? Ao clicar e segurar EMERG , a resposta do LED Vermelho e o corte dos outros LEDs são instantâneos?

## Critério de conferência
Se um laço demora 30 ms, um evento pode esperar esse tempo até ser lido. Não bloqueante não significa simultâneo nem prazo garantido. Meça o maior intervalo entre duas leituras de entrada.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
