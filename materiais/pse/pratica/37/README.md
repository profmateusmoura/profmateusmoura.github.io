# Aula 37 — Protocolo MQTT e Telemetria IoT

Parte 3: Controle e Conectividade.

## Objetivo e domínio
Cada turma/equipe deve escolher um prefixo exclusivo de tópico e cada placa um client_id próprio. Um broker público não isola usuários nem autentica comandos; use apenas dados de teste e LEDs. JSON pode ser válido e conter tipos errados: valide o objeto inteiro antes de aplicar qualquer campo.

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
Parte 3 — Exercício Prático (Estação Bidirecional: Telemetria + Comando Remoto) Construa uma estação IoT completa que publica telemetria a cada 3 segundos e assina um tópico de comando para alterar o setpoint e ligar/desligar um atuador remotamente, observando os limites de espera da rede: NTC 10 kΩ ( GPIO 34 ): temperatura atual ( pv ). Potenciômetro ( GPIO 35 ): leitura auxiliar de carga/nível ( 0 a 100% ). LED Azul ( GPIO 25 ): indica conexão MQTT ativa. LED Verde ( GPIO 26 ): atuador controlado remotamente pelo comando JSON. Regras de operação Defina dois tópicos personalizados com o número da sua equipe: Publicação: b"pse/SUA_TURMA/SUA_EQUIPE/telemetria" Assinatura: b"pse/SUA_TURMA/SUA_EQUIPE/comando" Registre a função callback_mqtt(topico, msg) com client.set_callback(callback_mqtt) antes de chamar client.subscribe(TOPICO_SUB) . No callback , interprete o JSON recebido com try/except ValueError : Se vier "atuador": 1 ou 0 , acione na próxima verificação do programa o LED Verde ( GPIO 26 ). Se vier "sp": valor , atualize a variável global setpoint . No loop principal, chame client.check_msg() continuamente (ver limites de espera abaixo) e publique o JSON {"temp_c": ..., "carga_pct": ..., "sp": ..., "atuador": ...} a cada 3000 ms usando time.ticks_ms() . Verificação obrigatória ao final da aula: Assine o tópico de telemetria no cliente MQTT web e confirme a chegada do JSON a cada 3 segundos. Envie {"atuador": 1, "sp": 42.5} no tópico de comando: o LED Verde acende na próxima verificação do programa e a próxima telemetria já reflete "sp": 42.5 ? Envie um texto inválido (ex.: teste ) no tópico de comando e confirme que o ESP32 exibe aviso de erro sem desconectar nem travar.

## Critério de conferência
Teste lista JSON, sp fora de 20–60, booleano no lugar de número, string no comando e mensagem incompleta. Uma rejeição não deve aplicar parcialmente o comando. check_msg evita esperar uma mensagem inteira quando o socket está ocioso; a biblioteca e as operações de conexão/transmissão ainda podem bloquear. Não coloque uma malha crítica dependente desse atendimento.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
