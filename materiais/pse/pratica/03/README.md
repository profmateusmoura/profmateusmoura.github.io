# Aula 03 — Primeiro programa: ambiente, print e sequência

Agora vamos executar uma sequência pequena. O arquivo é o texto do programa; o interpretador MicroPython lê esse texto; o console apresenta mensagens. O código não deve ser escrito no desenho do circuito. Um programa curto pode terminar normalmente: terminar sem erro não significa travar.


Abrir o projeto certo

Abra o modelo ESP32 com MicroPython pelo botão desta página. Você deve ver main.py e diagram.json. main.py guarda Python; diagram.json descreve a montagem. Se a aba principal for sketch.ino, você abriu Arduino/C++: não tente corrigir import adicionando opções do compilador. Abra o modelo MicroPython.


Ler uma instrução

Em print("Bancada iniciada"), print é a função que apresenta uma mensagem; os parênteses delimitam o que ela recebe; as aspas indicam texto. As aspas não aparecem na saída. Maiúsculas e minúsculas importam: Print não é o mesmo nome que print.


Prever, executar e alterar

Antes de iniciar a simulação, escreva as três linhas de saída esperadas. Execute e compare. Depois troque duas instruções de lugar. A execução segue a ordem das instruções; não segue a ordem desejada pelo operador. Altere uma coisa por teste e anote a alteração.


Comentários e linha vazia

Um comentário começa com # e explica o programa para pessoas. Ele não é uma ordem executada. Linhas vazias organizam a leitura. Não apague parênteses ou aspas para mudar uma mensagem: substitua somente o texto entre as aspas.

## Exemplos e saída esperada
Três instruções: Bancada iniciada; Inserir peça; Retirar peça, uma mensagem por linha.
Comentário não é saída: Somente a segunda frase aparece.

## Exercícios
1. Troque a mensagem de boas-vindas por uma que identifique sua bancada.
2. Complete uma sequência com “Receber peça”, “Conferir peça” e “Liberar peça”, nessa ordem.
3. Escreva quatro instruções para orientar uma montagem fictícia. Troque as duas centrais e explique por que a orientação mudou.
