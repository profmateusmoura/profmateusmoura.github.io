# Aula 05 — Sequência temporal: import e pausas

Um programa pode executar as instruções muito mais rápido do que conseguimos observá-las. Uma pausa permite separar etapas no tempo. Nesta aula, ainda não há sensores a vigiar: vamos usar mensagens para perceber a sequência antes de acrescentar fios.


Importar uma ferramenta

import time disponibiliza o módulo time neste programa. Depois usamos time.sleep(1) para pedir uma pausa de aproximadamente um segundo. time é o módulo; sleep é uma função desse módulo; o valor entre parênteses é a duração solicitada. Sem importar time, esse nome não está disponível.


A pausa vem na posição em que foi escrita

Se você imprime A, espera dois segundos e imprime B, A aparece primeiro e B aparece depois da espera. Uma pausa antes de A atrasaria também a primeira mensagem. Desenhe a linha do tempo e marque cada impressão no instante em que acontece.


Somar tempos e observar limites

Duas pausas de 1 e 2 segundos somam cerca de 3 segundos, além do tempo de execução das outras instruções. sleep não é um cronômetro de precisão. Ao chegar à pausa, este fluxo fica esperando; ele não continua lendo um botão nesse mesmo trecho.


Preparar sem repetir

Use variáveis para definir durações e substitua só seus valores. Um mesmo algoritmo pode operar com tempos diferentes. Aqui o programa termina depois da última mensagem; na próxima aula aprenderemos a repetir sem copiar todas as instruções.

## Exemplos e saída esperada
Uma espera: Início aparece; há uma pausa aproximada de 1 segundo; depois aparece Fim.
Tempos configuráveis: A, pausa de 2 s, B, pausa de 1,5 s e retirada. O programa termina.

## Exercícios
1. Escreva duas mensagens separadas por um segundo.
2. Crie três etapas com pausas de 1, 2 e 1 segundo. Desenhe os instantes e calcule o tempo solicitado.
3. Faça um ciclo de montagem só com mensagens, usando variáveis para os tempos de peça A, peça B e retirada.
