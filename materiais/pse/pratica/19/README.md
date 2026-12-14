# Aula 19 — Dicionários ( dict ), Busca e Buffer Circular

Parte 2: Sensores e Sinais.

## Objetivo e domínio
O índice de escrita avança com módulo N. Ao completar a volta, uma amostra nova substitui a mais antiga. A lista física e a ordem cronológica deixam de ser iguais; percorrer a partir de idx, ignorando None, recupera o histórico.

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
Parte 3 — Exercício Prático (Caixa-Preta de Anomalias com Busca por ID) Uma máquina industrial monitora vibração/corrente no GPIO 34 . O sistema precisa funcionar como uma caixa-preta : Potenciômetro ( GPIO 34 ): sinal do sensor ( 0 a 4095 ). Limiar de anomalia: >= 3200 . LED Vermelho ( GPIO 26 ) e Buzzer ( GPIO 27 ): sinalizam o disparo da anomalia. Botão Consulta ( GPIO 18 , PULL_UP ): pausa o monitoramento para buscar um registro pelo seu ID via terminal. Regras de operação A cada 0.4 s , grave no buffer circular de 5 posições um dicionário: {"id": seq, "valor": leitura, "status": "ALERTA" ou "OK"} . Se a leitura atingir >= 3200 , acenda o LED Vermelho, emita um pulso de 150 ms no Buzzer e imprima automaticamente as 5 amostras mais recentes em ordem cronológica (mostrando o que aconteceu na próxima verificação do programa antes da falha). Ao pressionar o botão BUSCAR ( GPIO 18 ), peça um número de ID via input() e use uma função buscar_registro(id_alvo) para exibir os dados daquele registro — ou "ID nao encontrado no buffer atual." caso já tenha sido sobrescrito. Verificação obrigatória ao final da aula: Deixe o programa rodar por mais de 10 leituras e depois gire o potenciômetro acima de 3200 : o relatório mostra exatamente as 5 últimas leituras em ordem crescente de ID ? Clique em BUSCAR e digite um ID que está entre os últimos 5 — o registro aparece completo? Digite um ID antigo (ex.: 1 ) que já foi sobrescrito — o programa informa que não foi encontrado sem gerar erro?

## Critério de conferência
Grave sete IDs em cinco posições e preveja quais ainda podem ser encontrados. O menu input pausa a aquisição nesta demonstração; explique essa limitação antes de chamá-la de registrador contínuo.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
