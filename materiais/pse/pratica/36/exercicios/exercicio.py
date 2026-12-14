"""AULA 36 — Conectividade Wi-Fi e Servidor Web / API JSON

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (Servidor Web + API JSON + Comando Remoto) Monte um mini-
supervisório embarcado no ESP32 que lê um NTC 10 kΩ no GPIO 34 (ADC1) e controla um atuador (LED
Verde no GPIO 26 ) via rotas HTTP, mantendo o servidor com espera limitada com
srv.settimeout(0.05) para não travar a leitura do sensor: GET / : devolve uma página HTML leve
com a temperatura atual e dois links clicáveis ( Ligar Atuador e Desligar Atuador ). GET
/api/status : devolve JSON puro: {"temp_c": 25.0, "atuador": 0, "ip": "..."} . POST /atuador/on
e POST /atuador/off : liga/desliga o LED Verde ( GPIO 26 ) e devolve o novo JSON de status. LED
Azul ( GPIO 25 ): indica Wi-Fi conectado. Regras de operação Configure o socket TCP na porta 80
com srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) e srv.settimeout(0.05) . A cada
2000 ms (usando time.ticks_ms() ), atualize a leitura da temperatura do NTC (Equação Beta +
read_uv() ) e imprima no console — provando que o loop continua rodando mesmo sem ninguém
acessar o site. Quando chegar uma conexão HTTP, extraia a rota, execute a ação correspondente,
envie a resposta e sempre feche o socket do cliente ( conn.close() ) para não vazar memória RAM!
Verificação obrigatória ao final da aula: Na bancada física, acesse http://IP_DO_ESP32/ e
http://IP_DO_ESP32/api/status pelo navegador do celular ou PC na mesma rede. Clique em Ligar e
Desligar na página HTML e confirme que o LED Verde responde na hora. Confirme no console que a
telemetria periódica de 2 segundos continua rodando sem travar enquanto aguarda requisições.

CONFERÊNCIA
Use a mesma rede local na bancada. O Wokwi normalmente precisa de uma configuração de
gateway/encaminhamento para receber conexões do navegador. Não espere acessar diretamente o IP
virtual em qualquer rede. Este servidor sem autenticação controla apenas o LED do exercício.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
