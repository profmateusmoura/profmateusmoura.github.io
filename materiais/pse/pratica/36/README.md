# Aula 36 — Conectividade Wi-Fi e Servidor Web / API JSON

Parte 3: Controle e Conectividade.

## Objetivo e domínio
GET consulta; POST altera o LED. O exemplo fecha o cliente em finally, informa Content-Length em bytes UTF-8 e limita o cabeçalho a 2048 bytes e 200 ms de recepção. Ainda há espera em rede: é um servidor didático síncrono, não um escalonador de tempo real.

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
Parte 3 — Exercício Prático (Servidor Web + API JSON + Comando Remoto) Monte um mini-supervisório embarcado no ESP32 que lê um NTC 10 kΩ no GPIO 34 (ADC1) e controla um atuador (LED Verde no GPIO 26 ) via rotas HTTP, mantendo o servidor com espera limitada com srv.settimeout(0.05) para não travar a leitura do sensor: GET / : devolve uma página HTML leve com a temperatura atual e dois links clicáveis ( Ligar Atuador e Desligar Atuador ). GET /api/status : devolve JSON puro: {"temp_c": 25.0, "atuador": 0, "ip": "..."} . POST /atuador/on e POST /atuador/off : liga/desliga o LED Verde ( GPIO 26 ) e devolve o novo JSON de status. LED Azul ( GPIO 25 ): indica Wi-Fi conectado. Regras de operação Configure o socket TCP na porta 80 com srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) e srv.settimeout(0.05) . A cada 2000 ms (usando time.ticks_ms() ), atualize a leitura da temperatura do NTC (Equação Beta + read_uv() ) e imprima no console — provando que o loop continua rodando mesmo sem ninguém acessar o site. Quando chegar uma conexão HTTP, extraia a rota, execute a ação correspondente, envie a resposta e sempre feche o socket do cliente ( conn.close() ) para não vazar memória RAM! Verificação obrigatória ao final da aula: Na bancada física, acesse http://IP_DO_ESP32/ e http://IP_DO_ESP32/api/status pelo navegador do celular ou PC na mesma rede. Clique em Ligar e Desligar na página HTML e confirme que o LED Verde responde na hora. Confirme no console que a telemetria periódica de 2 segundos continua rodando sem travar enquanto aguarda requisições.

## Critério de conferência
Use a mesma rede local na bancada. O Wokwi normalmente precisa de uma configuração de gateway/encaminhamento para receber conexões do navegador. Não espere acessar diretamente o IP virtual em qualquer rede. Este servidor sem autenticação controla apenas o LED do exercício.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
