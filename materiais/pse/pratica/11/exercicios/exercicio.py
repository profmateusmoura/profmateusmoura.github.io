"""AULA 11 — Entradas Digitais, Pull-down e Pin.PULL_UP

OBJETIVO E ENUNCIADO
Parte 4 — Exercício Prático (Diagnóstico de Pedal e Sensor de Presença) Uma bancada possui dois
dispositivos de entrada com ligações físicas diferentes: Pedal do Operador ( GPIO 18 ): ligado
com pull-down externo (pressionado = 1 ). Sensor de Presença de Peça ( GPIO 19 ): ligado com
Pin.PULL_UP interno (peça presente = 0 ). Regras de operação Programe o ESP32 para que o LED
Verde ( GPIO 25 ) acenda somente quando o Pedal estiver pressionado. Programe o LED Amarelo (
GPIO 26 ) para acender somente quando o Sensor de Presença estiver acionado (ou seja, você
precisará inverter a lógica do PULL_UP no código!). Imprima no terminal a leitura bruta dos
pinos e o estado lógico real de cada dispositivo. Teste as 4 combinações possíveis : (1) nenhum
acionado, (2) só pedal, (3) só sensor, (4) ambos acionados. Verificação obrigatória ao final da
aula: Com os dois botões soltos, ambos os LEDs permanecem apagados? Você conferiu no terminal
que, com ambos acionados, o GPIO 18 lê 1 enquanto o GPIO 19 lê 0 ? Você consegue explicar ao
professor por que dois acionamentos físicos produzem níveis elétricos diferentes?

CONFERÊNCIA
Monte a tabela de quatro combinações antes do código. Nunca configure pull interno nos GPIO
34–39 do ESP32 clássico: esses pinos são apenas entradas e não possuem esse recurso.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
