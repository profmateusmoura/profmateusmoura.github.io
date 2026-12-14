# Aula 02 — Algoritmo, fluxograma e pseudocódigo

Algoritmo é a solução organizada em passos; fluxograma representa esses passos com símbolos e setas; pseudocódigo os descreve por escrito sem exigir a sintaxe Python. São três formas de discutir a mesma lógica. Hoje não é preciso decorar comandos de programação.


Escolher o símbolo pela função

Use terminal arredondado para início/fim, paralelogramo para entrada ou saída, retângulo para processamento e losango para decisão. Identifique dentro do paralelogramo se é LER ou MOSTRAR. Cada seta deve indicar claramente qual etapa vem depois. No losango, escreva uma pergunta e nomeie as saídas Sim e Não.


Desenhar os dois caminhos

Para indicar peça presente, comece, leia a entrada, pergunte “Peça presente?”, acenda no Sim e apague no Não. Os caminhos voltam a um ponto comum. Teste o desenho com uma entrada de cada tipo; uma decisão não pode deixar um caso sem destino.


Repetir não é desenhar infinitas cópias

Um controlador precisa voltar a ler a entrada. Desenhe uma seta de retorno até LER, não até INÍCIO: voltar ao início pode confundir a repetição com a configuração da placa. Um enquanto repete um bloco enquanto sua condição for verdadeira; o aluno deve apontar a condição e o corpo da repetição.


Traduzir sem misturar linguagens

Escreva INÍCIO; CONFIGURAR indicador apagado; ENQUANTO sistema em funcionamento: LER presença; SE presente: ACENDER; SENÃO: APAGAR. Isso é pseudocódigo e não deve ser colado em main.py. No futuro, uma função terá seu próprio fluxo independente, com início/retorno e parâmetros, sem setas ligando seu desenho ao fluxo chamador.

## Exemplos e saída esperada
Pseudocódigo de referência: Linguagem de planejamento: não é um programa Python.

## Exercícios
1. Desenhe uma sequência para sinalizar início e fim de uma operação.
2. Desenhe um aviso que acende se a temperatura exceder 40. Teste 39, 40 e 41.
3. Acrescente repetição ao indicador de peça e execute cinco cartões. Marque no desenho o passo atual a cada cartão.
