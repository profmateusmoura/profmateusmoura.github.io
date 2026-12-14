# Aula 25 — Matrizes e Teclado 4×4 sem Biblioteca

Parte 2: Sensores e Sinais.

## Objetivo e domínio
Cada linha selecionada vai a zero; as demais ficam liberadas em alta impedância por OPEN_DRAIN. As colunas usam pull-up. Isso evita ligar diretamente uma saída alta a uma saída baixa ao pressionar duas teclas da mesma coluna.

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
Parte 4 — Exercício Prático (Painel de Acesso por Código Multi-Dígito) Uma bancada de ensaios exige a digitação de um código de operador no teclado 4×4 antes de liberar a máquina: Código válido: "2026" . Tecla # : confirma e valida o código digitado. Tecla * : cancela e apaga o que foi digitado até o momento. LED Verde ( GPIO 19 ): acende por 2 segundos quando o código for aceito. LED Vermelho ( GPIO 21 ): acende por 2 segundos quando o código for inválido. Regras de operação Reaproveite a função ler_tecla() da demonstração. A cada dígito pressionado (exceto * e # ), concatene na variável digitado (limitando a no máximo 6 caracteres) e imprima o valor atual no console. Se pressionar * , limpe digitado = "" e imprima "Entrada cancelada." . Se pressionar # , compare digitado == "2026" , acione o LED correspondente por 2 segundos e zere digitado para a próxima tentativa. Verificação obrigatória ao final da aula: Digite 2026# e confirme que o LED Verde acende por 2 segundos. Digite 1234# e confirme que o LED Vermelho acende por 2 segundos. Digite 99*2026# e confirme que o * apagou o erro anterior e permitiu o acesso. Nota do Plano + Marco da Aula 25: o teclado 4×4 sem biblioteca é exigido somente nesta aula (não é obrigatório nos projetos do Parte 2). Reserve os últimos 15 minutos para a Conferência Rápida 1 dos Projetos : mostre ao professor a leitura inicial do seu sensor analógico "raiz".

## Critério de conferência
A rotina didática espera a tecla ser solta, portanto bloqueia o restante do fluxo. Trabalhe com uma tecla de cada vez: sem diodos por tecla pode ocorrer ghosting. Um teclado de senha não torna este exemplo um sistema de controle de acesso seguro.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
