"""AULA 01 — Primeiro Programa e Saídas Digitais

OBJETIVO E ENUNCIADO
Parte 4 — Exercício Prático (Guia de Montagem Manual) Substitua o conteúdo da aba diagram.json
pelo circuito abaixo. Ele representa uma estação de montagem manual com dois LEDs : LED Peça A
(Verde): ligado ao GPIO 25 . LED Peça B (Amarelo): ligado ao GPIO 26 . Regras de operação Ao
ligar ou reiniciar o ESP32, os dois LEDs acendem juntos por 1 segundo (teste de lâmpadas) e
depois apagam por 0,5 segundo. No ciclo contínuo, acenda apenas o LED Peça A por 2 segundos
(imprimindo "Inserir Peca A" no terminal). Em seguida, apague A e acenda apenas o LED Peça B por
1,5 segundo (imprimindo "Inserir Peca B" no terminal). Apague ambos por 1 segundo (intervalo de
retirada do conjunto) e reinicie o ciclo. Verificação obrigatória ao final da aula: Reinicie a
simulação e confirme se o teste de lâmpadas ocorre apenas uma vez. Confirme que os dois LEDs
nunca ficam acesos juntos durante o ciclo de montagem. Aponte para o professor qual linha do seu
código garante que a Peça A acenda antes da Peça B.

CONFERÊNCIA
Desenhe uma linha do tempo: teste inicial → pausa → peça A → peça B → retirada. Ao reiniciar, a
primeira etapa reaparece; entre dois ciclos normais, ela não reaparece.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
