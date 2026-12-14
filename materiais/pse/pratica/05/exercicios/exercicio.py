"""AULA 05 — Operadores, Conversão de Escala e Limites

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (Conferência de Área de Etiqueta) Uma estação de inspeção
dimensional usa dois potenciômetros para simular os sensores de largura e altura de etiquetas
industriais: Potenciômetro 1 ( GPIO 34 ): Largura de 0 a 20 cm (valor inteiro). Potenciômetro 2
( GPIO 35 ): Altura de 0 a 15 cm (valor inteiro). Área mínima exigida: 100 cm² . Regras de
operação Converta a leitura do GPIO 34 para 0 a 20 cm e a do GPIO 35 para 0 a 15 cm (usando
divisão inteira // 4095 ). Calcule area = largura * altura . Use operadores relacionais para
calcular três sinais booleanos: abaixo ( = 100 ). Imprima no console a largura, altura, área e o
resultado das três comparações. Verificação obrigatória ao final da aula: Ajuste os
potenciômetros para obter uma área abaixo de 100 cm² e confira os booleanos. Ajuste para obter
exatamente 100 cm² (ex.: 10 x 10 ou 20 x 5 ) e verifique que no_limite e aprovada ficam True
juntos. Ajuste para uma área acima de 100 cm² e confirme o resultado. Marco da Aula 05 —
Distribuição dos 6 Projetos do Parte 1: ao final desta aula, cada equipe recebe a ficha do seu
projeto ( Prensa Bi-Manual, Caixa d'Água 3 Boias, Esteira Reversível, Exaustor PWM, Contador de
Lote ou Iluminação com Histerese ). A primeira conferência de andamento ocorre na Aula 07 .

CONFERÊNCIA
Preveja a saída para 0, 2048 e 4095. Um valor fora da faixa deve ser rejeitado ou limitado de
maneira explícita; não suponha que o sensor sempre fornecerá uma entrada válida.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
