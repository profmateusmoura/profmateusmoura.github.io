"""AULA 11 — Funções, Parâmetros, Retorno e Escopo

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (Calculadora de Relação entre Polias) Em transmissões mecânicas por
correia, a relação de transmissão é dada por i = D2 / D1 (diâmetro da polia movida dividido pelo
diâmetro da polia motora): Potenciômetro 1 ( GPIO 34 ): Diâmetro da polia motora D1 (de 20 mm a
200 mm ). Potenciômetro 2 ( GPIO 35 ): Diâmetro da polia movida D2 (de 20 mm a 200 mm ). Por que
começar em 20 mm (e não 0 mm)? Além de não existir polia de diâmetro zero na mecânica, evitar D1
= 0 impede erro de divisão por zero ( ZeroDivisionError ) no MicroPython. Regras de operação
(Arquitetura modular obrigatória) Crie a função de aquisição ler_diametro_mm(canal_adc) que lê o
ADC e retorna o diâmetro inteiro entre 20 e 200 mm . Crie a função de cálculo
calcular_relacao(d1, d2) que recebe os dois diâmetros e retorna d2 / d1 . Crie a função de
classificação tipo_transmissao(relacao) que retorna: "MULTIPLICADORA (mais velocidade)" se
relacao 1.05 No while True: principal, apenas chame essas três funções e imprima o relatório
formatado no console. Verificação obrigatória ao final da aula: Ajuste D2 D1 e confirme que a
relação é maior que 1 ( REDUTORA ). Mostre ao professor que não há nenhuma conta matemática
solta dentro do while True: .

CONFERÊNCIA
Informe entradas permitidas, unidade e retorno de cada função. Teste um valor de fronteira e
explique por que uma variável local não altera automaticamente uma variável de mesmo nome fora
da função.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
