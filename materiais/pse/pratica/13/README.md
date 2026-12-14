# Aula 13 — Listas ( list ), Índices e Extremos

Parte 2: Sensores e Sinais.

## Objetivo e domínio
Uma lista permite guardar amostras e percorrê-las por índice. O índice inicial é 0; o último é len(lista) - 1. Mínimo e máximo resumem os dados, mas não revelam necessariamente quando ocorreram.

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
Parte 3 — Exercício Prático (Histórico de 6 Leituras de Tensão com Proteção) Um registrador de bancada armazena até 6 leituras de tensão (em Volts, usando adc.read_uv() ) no GPIO 34 : Botão Gravar ( GPIO 18 , PULL_UP ): registra a tensão atual na próxima posição livre. Botão Limpar ( GPIO 19 , PULL_UP ): zera o contador e libera a lista para um novo lote. LED Verde ( GPIO 25 ): aceso enquanto houver espaço disponível ( contador < 6 ). LED Vermelho ( GPIO 26 ): acende quando a memória atingir 6 leituras (cheia). Regras de operação Crie uma lista de tamanho fixo CAPACIDADE = 6 e use uma função ler_volts() baseada em adc.read_uv() / 1_000_000 . A cada clique em Gravar (detecção de borda + debounce ), armazene a leitura arredondada para 2 casas decimais e imprima [X/6] Gravado: Y.YY V . Ao tentar gravar a 7ª leitura (ou mais), o programa não pode travar nem sobrescrever os dados anteriores: deve imprimir "MEMORIA CHEIA! Nenhum dado alterado." e mostrar novamente a lista intacta com Mínimo , Máximo e Amplitude . Ao clicar em Limpar , zere o índice, limpe a lista, acenda o LED Verde e apague o Vermelho. Verificação obrigatória ao final da aula: Grave 6 valores diferentes girando o potenciômetro entre cada clique — o LED muda de Verde para Vermelho na 6ª gravação? Clique em Gravar uma 7ª vez e confirme no console que os 6 valores originais permaneceram idênticos e sem erro de índice. Clique em Limpar e confirme que o registrador aceita um novo lote de 6 leituras normalmente.

## Critério de conferência
Experimente lista vazia e apenas uma amostra antes de aplicar min, max ou média. Defina se a função deve rejeitar a entrada ou retornar um resultado especial.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
