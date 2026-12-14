"""AULA 06 — Condicionais ( if/elif/else ) e Histerese

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (Controle de Iluminação com LDR e Histerese) Um galpão utiliza um
módulo LDR (sensor de luminosidade) no GPIO 34 , uma chave Manual / Automático no GPIO 18 (
Pin.PULL_UP ) e uma lâmpada (LED amarelo) no GPIO 25 . Atenção ao módulo LDR no Wokwi: no
componente wokwi-photoresistor-sensor , a saída analógica AO funciona de forma inversa à luz:
quanto mais escuro, maior o valor do ADC (próximo de 4095 ); quanto mais claro, menor o valor
(próximo de 0 ). Clique sobre o sensor durante a simulação para ajustar o nível de lux . Regras
de operação Modo Manual (chave em 0 ): a lâmpada fica sempre acesa , ignorando o LDR. Modo
Automático (chave em 1 ): Quando escurecer ( ADC >= 2500 ), acender a lâmpada. Quando clarear (
ADC <= 1500 ), apagar a lâmpada. Entre 1501 e 2499 , manter o estado atual (faixa de histerese).
Imprima no console o modo atual ( MANUAL ou AUTO ), a leitura do LDR e o estado da lâmpada.
Verificação obrigatória ao final da aula: No modo AUTO , ajuste o LDR para o escuro até a
lâmpada acender e depois leve o valor para perto de 2000 — ela permanece acesa? Agora clareie
até apagar e volte o valor para perto de 2000 — ela permanece apagada? Mude a chave para MANUAL
com o ambiente bem claro e confirme se a lâmpada acende na próxima verificação do programa.

CONFERÊNCIA
Visite a região intermediária primeiro vindo do escuro e depois vindo do claro. A mesma leitura
deve permitir dois estados diferentes, porque o histórico é diferente.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
