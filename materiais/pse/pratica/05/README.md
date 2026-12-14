# Aula 05 — Operadores, Conversão de Escala e Limites

Parte 1: Base e Acionamentos.

## Objetivo e domínio
Para converter uma faixa, retire o mínimo de entrada, divida pela amplitude de entrada e multiplique pela amplitude de saída. A divisão // descarta a parte fracionária; / preserva decimais. Primeiro confira as unidades: largura × altura dá área, não comprimento.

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
Parte 3 — Exercício Prático (Conferência de Área de Etiqueta) Uma estação de inspeção dimensional usa dois potenciômetros para simular os sensores de largura e altura de etiquetas industriais: Potenciômetro 1 ( GPIO 34 ): Largura de 0 a 20 cm (valor inteiro). Potenciômetro 2 ( GPIO 35 ): Altura de 0 a 15 cm (valor inteiro). Área mínima exigida: 100 cm² . Regras de operação Converta a leitura do GPIO 34 para 0 a 20 cm e a do GPIO 35 para 0 a 15 cm (usando divisão inteira // 4095 ). Calcule area = largura * altura . Use operadores relacionais para calcular três sinais booleanos: abaixo ( = 100 ). Imprima no console a largura, altura, área e o resultado das três comparações. Verificação obrigatória ao final da aula: Ajuste os potenciômetros para obter uma área abaixo de 100 cm² e confira os booleanos. Ajuste para obter exatamente 100 cm² (ex.: 10 x 10 ou 20 x 5 ) e verifique que no_limite e aprovada ficam True juntos. Ajuste para uma área acima de 100 cm² e confirme o resultado. Marco da Aula 05 — Distribuição dos 6 Projetos do Parte 1: ao final desta aula, cada equipe recebe a ficha do seu projeto ( Prensa Bi-Manual, Caixa d'Água 3 Boias, Esteira Reversível, Exaustor PWM, Contador de Lote ou Iluminação com Histerese ). A primeira conferência de andamento ocorre na Aula 07 .

## Critério de conferência
Preveja a saída para 0, 2048 e 4095. Um valor fora da faixa deve ser rejeitado ou limitado de maneira explícita; não suponha que o sensor sempre fornecerá uma entrada válida.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
