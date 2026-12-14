# Aula 11 — Funções, Parâmetros, Retorno e Escopo

Parte 2: Sensores e Sinais.

## Objetivo e domínio
Parâmetros recebem dados, variáveis locais guardam o trabalho interno e return entrega um resultado. Uma função de conversão pode ser testada no terminal sem configurar nenhum pino. Separe cálculo de leitura e escrita em hardware.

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
Parte 3 — Exercício Prático (Calculadora de Relação entre Polias) Em transmissões mecânicas por correia, a relação de transmissão é dada por i = D2 / D1 (diâmetro da polia movida dividido pelo diâmetro da polia motora): Potenciômetro 1 ( GPIO 34 ): Diâmetro da polia motora D1 (de 20 mm a 200 mm ). Potenciômetro 2 ( GPIO 35 ): Diâmetro da polia movida D2 (de 20 mm a 200 mm ). Por que começar em 20 mm (e não 0 mm)? Além de não existir polia de diâmetro zero na mecânica, evitar D1 = 0 impede erro de divisão por zero ( ZeroDivisionError ) no MicroPython. Regras de operação (Arquitetura modular obrigatória) Crie a função de aquisição ler_diametro_mm(canal_adc) que lê o ADC e retorna o diâmetro inteiro entre 20 e 200 mm . Crie a função de cálculo calcular_relacao(d1, d2) que recebe os dois diâmetros e retorna d2 / d1 . Crie a função de classificação tipo_transmissao(relacao) que retorna: "MULTIPLICADORA (mais velocidade)" se relacao 1.05 No while True: principal, apenas chame essas três funções e imprima o relatório formatado no console. Verificação obrigatória ao final da aula: Ajuste D2 D1 e confirme que a relação é maior que 1 ( REDUTORA ). Mostre ao professor que não há nenhuma conta matemática solta dentro do while True: .

## Critério de conferência
Informe entradas permitidas, unidade e retorno de cada função. Teste um valor de fronteira e explique por que uma variável local não altera automaticamente uma variável de mesmo nome fora da função.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
