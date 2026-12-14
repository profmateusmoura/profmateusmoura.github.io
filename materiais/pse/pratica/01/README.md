# Aula 01 — Pensar um sistema no papel: entrada, processamento e saída

Um programa é uma sequência de instruções que uma máquina consegue executar. A máquina não conhece a intenção de quem escreveu: uma etapa omitida não será adivinhada. Antes do teclado, vamos aprender a descrever um comportamento observável. Uma entrada pode ser um botão; o processamento interpreta o botão; uma saída pode ser um LED. O movimento da mão é uma ação do operador, não uma instrução executada pelo ESP32.


Leia a situação antes de escolher componentes

Uma estação deve indicar quando há uma peça. Liste o que ela precisa saber: existe peça? Liste o que deve mostrar: indicador aceso ou apagado. Só depois associe um sensor à entrada e um LED à saída. Essa ordem evita começar escolhendo um pino sem saber qual problema será resolvido.


Separar dado, regra e ação

“Há uma peça” é um dado. “Se há peça, acender o indicador” é uma regra. “Acender o LED” é a ação. Uma regra precisa dizer também o que fazer quando a peça não está presente. Sem esse segundo caso, a saída pode conservar um estado antigo.


Executar com pessoas

Em trio, uma pessoa apresenta cartões PEÇA/Sem PEÇA, outra aplica a regra escrita e outra levanta um cartão ACESO/APAGADO. O executor só pode seguir o papel. Registrem onde foi necessário pedir esclarecimento e reescrevam a instrução.


Conferir com uma tabela

Prepare duas linhas: peça ausente → indicador apagado; peça presente → indicador aceso. Teste também a retirada após a inserção. Não basta funcionar na primeira entrada: o sistema precisa atualizar a saída quando a situação muda.

## Exemplos e saída esperada
Um relatório simples: Três mensagens na ordem escrita; nesta aula elas podem ser lidas no papel.

## Exercícios
1. Classifique “botão pressionado”, “comparar com o limite” e “acender LED” em EPS.
2. Escreva EPS de um aviso de reservatório cheio, usando cartões no lugar de água e sensores. Inclua a condição de aviso apagado.
3. Crie quatro cartões de teste para uma bancada de peça: ausente, presente, presente, ausente. Um colega executará somente seu algoritmo.
