# Aula 22 — Filtro de Média Móvel e Filtro RC

Parte 2: Sensores e Sinais.

## Objetivo e domínio
A média móvel de N amostras suaviza e introduz atraso. Um filtro RC também possui dinâmica: τ = R × C e fc = 1 / (2πRC). Um capacitor isolado não define uma frequência de corte conhecida; a resistência da fonte faz parte do circuito.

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
Parte 3 — Exercício Prático (LDR Estabilizado: Janela Curta vs. Janela Longa) Um sensor de luminosidade LDR ( GPIO 34 ) controla uma luminária (LED amarelo no GPIO 25 ) em um galpão com interferência elétrica. Vamos comparar duas médias móveis ao mesmo tempo sobre o mesmo sinal ruidoso: uma rápida ( N = 3 ) e uma suave ( N = 10 ). Regras de operação Crie a função ler_ldr_ruidoso() somando random.randint(-120, 120) à leitura de ldr.read() (limitado entre 0 e 4095 ). Crie uma única função atualizar_media(janela, valor, tamanho) e use-a para manter duas listas separadas: janela_3 ( N = 3 ) e janela_10 ( N = 10 ). Acione o LED ( GPIO 25 ) usando a saída da janela de 10 amostras com histerese (acende se >= 2500 , apaga se <= 2000 ). Exiba no console, a cada 0.2 s : Bruto | Media(3) | Media(10) | LED . Verificação obrigatória ao final da aula: Com o LDR parado, observe que Media(10) oscila bem menos que Bruto e Media(3) . Mude a luminosidade do LDR bruscamente (degrau de claro para escuro) e observe que Media(3) acompanha rápido, enquanto Media(10) leva cerca de 2 segundos para estabilizar. Explique ao professor por que usar N = 100 seria ruim para um sensor de segurança ou fim de curso.

## Critério de conferência
Para R = 1 kΩ e C = 100 nF, τ = 100 µs e fc ≈ 1592 Hz. Isso não equivale à média móvel de cinco amostras de 100 ms. Antes de digitalizar sinais rápidos, considere aliasing e filtragem analógica.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
