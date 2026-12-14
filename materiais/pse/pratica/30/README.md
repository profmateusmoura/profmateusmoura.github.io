# Aula 30 — Arquitetura Integrada: FSM, PID e Watchdog ( WDT )

Parte 3: Controle e Conectividade.

## Objetivo e domínio
Inicialize a saída PWM em zero antes de abrir o OLED e antes de armar o WDT. A alimentação do watchdog fica após as tarefas; ele detecta falta de progresso, mas não verifica se o resultado do cálculo está correto. Após reset, pinos podem flutuar antes do firmware: a saída física precisa de estado inativo imposto pelo circuito.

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
Parte 3 — Exercício Prático (Planta Integrada: FSM + PID + WDT + OLED + JSON) Este exercício é o modelo de arquitetura oficial para os projetos das oficinas complementares. Ele reúne em um único firmware não bloqueante: Potenciômetro ( GPIO 34 ): Setpoint SP (20 °C a 60 °C). NTC 10 kΩ ( GPIO 35 ): Temperatura real PV via read_uv() e Equação Beta. Chave Emergência ( GPIO 18 , PULL_UP ): ativa em 0 ; leva a FSM na próxima verificação do programa para EMERGENCIA . Botão Iniciar / Reset ( GPIO 19 , PULL_UP ): inicia o controle (em REPOUSO ) ou rearma o sistema (em EMERGENCIA , se a chave já estiver solta). Aquecedor PWM (LED Amarelo, GPIO 25 ) + LED Alarme (Vermelho, GPIO 26 ) + OLED SSD1306 ( GPIO 21/22 ) . Lembrete do OLED: mantenha o arquivo ssd1306.py (do Parte 2, Aula 28) salvo junto com o main.py no Wokwi/ESP32. Regras de operação FSM com 3 estados: REPOUSO (tudo desligado), CONTROLE_PID (PID ativo a cada 250 ms com anti-windup ) e EMERGENCIA (aquecedor em 0%, LED Vermelho aceso, integral zerada). Segurança: acionar a chave de emergência ou detectar falha no NTC ( None ) leva na próxima verificação do programa para EMERGENCIA . O rearme só ocorre ao pressionar INI/RST com a chave desativada. Multitarefa com ticks_ms() : PID a cada 250 ms , atualização do OLED a cada 500 ms e emissão de telemetria JSON no console a cada 1000 ms . Watchdog: arme WDT(timeout=8000) após 2 segundos de boot e chame wdt.feed() em todo ciclo do while True: . Verificação obrigatória ao final da aula: Inicie o controle com INI/RST e confirme no OLED o estado CONTROLE_PID , SP , PV e PWM % atualizando sem piscar. Acione a chave de emergência: o PWM vai na próxima verificação do programa a 0% , a integral zera e o JSON impresso muda para "estado": "EMERGENCIA" ? Confirme que não existe nenhum time.sleep() bloqueante dentro do loop principal e que o WDT é alimentado continuamente. Próxima etapa (Aulas 11 a 15): nas Aulas 11 e 12 entraremos nas Oficinas de Integração com os diagram.json de peças soltas das 6 plantas do Parte 3, seguidas de Code Freeze (Aula 13) e apresentações finais em banca (Aulas 14 e 15).

## Critério de conferência
A emergência é lida a cada passagem; a falha NTC é percebida na próxima amostragem. Teste sensor inválido, partida com emergência ativa e reset por WDT. O programa demonstra integração em bancada; medir latência e instalar proteção independente são etapas necessárias de um equipamento real.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
