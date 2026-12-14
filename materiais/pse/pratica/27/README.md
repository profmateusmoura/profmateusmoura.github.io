# Aula 27 — Persistência em JSON na Memória Flash

Parte 3: Controle e Conectividade.

## Objetivo e domínio
Além de interpretar a sintaxe, confira campos, tipos e faixas antes de usar um arquivo. Os exemplos rejeitam listas no lugar de dicionários, valores não numéricos, NaN/infinito e históricos maiores que cinco registros, adotando os padrões em caso de falha.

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
Parte 3 — Exercício Prático (Registrador de Limiar e Logs Persistentes) Crie um sistema de monitoramento industrial que guarda tanto a configuração do limiar quanto os últimos 5 eventos de alarme dentro de um arquivo sistema.json : Potenciômetro ( GPIO 34 ): leitura do sensor ( 0 a 100% ). Botão SALVAR LIMIAR ( GPIO 18 , PULL_UP ): define o valor atual do potenciômetro como o novo limiar_alarme e grava na Flash. Botão RESET FÁBRICA ( GPIO 19 , PULL_UP ): apaga o histórico de logs, restaura limiar_alarme = 75 e grava na Flash. LED Verde ( GPIO 25 ): operação normal ( leitura = limiar_alarme ). Regras de operação Estrutura padrão de sistema.json : {"limiar": 75, "logs": []} . Detecção de borda de alarme: quando a leitura cruzar de normal para alarme ( >= limiar ), adicione o valor à lista dados["logs"] (mantendo no máximo os 5 últimos registros com pop(0) ) e salve na próxima verificação do programa na Flash — somente na transição , nunca repetidamente enquanto permanecer em alarme! Ao pressionar SALVAR , atualize dados["limiar"] com a leitura atual e grave na Flash. Ao pressionar FABRICA , restaure {"limiar": 75, "logs": []} e grave na Flash. Imprima o status no console a cada 1000 ms usando time.ticks_ms() . Verificação obrigatória ao final da aula: Ajuste o potenciômetro para 60% e clique em SALVAR — o limiar muda para 60% ? Cruze acima de 60% duas vezes (descendo abaixo de 60% entre elas) e confirme que logs registrou exatamente 2 eventos (sem gravar em loop). Clique em FABRICA e confirme que limiar volta para 75% e logs fica vazio ( [] ). Marco da Aula 27 — Conferência Rápida 1 dos Projetos do Parte 3: reserve os últimos 15 minutos da aula para mostrar ao professor a FSM básica e a malha de controle/temporização não bloqueante da sua equipe operando no Wokwi.

## Critério de conferência
A gravação direta pode perder o arquivo se a energia cair durante a escrita. O fallback permite reiniciar com padrões; ele não garante recuperar a última versão. Evolua para arquivo temporário, duas cópias/versionamento e recuperação, verificando o sistema de arquivos. Contabilize gravações; uma leitura oscilando no limiar pode gerar muitas bordas e exige histerese ou intervalo mínimo.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
