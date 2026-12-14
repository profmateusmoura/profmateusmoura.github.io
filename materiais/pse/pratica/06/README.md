# Aula 06 — Comparações e decisões: se e senão

Uma decisão escolhe um caminho a partir de uma condição. True e False representam verdadeiro e falso. Primeiro vamos trabalhar com leituras simuladas em variáveis: assim conseguimos conferir a lógica sem depender de sensores ou de uma montagem.


Comparar não é atribuir

temperatura = 40 guarda um valor. temperatura == 40 compara esse valor e produz um booleano. > significa maior; >= significa maior ou igual. A diferença no limite pode mudar um alarme. Antes de programar, explique com palavras se o valor exato do limite deve acionar a saída.


Um bloco pertence à condição

Escreva if condicao: e, abaixo, indente as instruções do caminho verdadeiro com quatro espaços. else: fica alinhado ao if e inicia o caminho falso. Os dois-pontos abrem o bloco. A indentação faz parte da linguagem, não é apenas decoração.


Uma decisão por execução

Com uma variável fixa, o programa escolhe um caminho e termina. Ele não se transforma automaticamente em um controlador contínuo. Para conferir outro caso, altere a entrada e execute novamente. Não mude a regra para fazer cada teste passar.


Testar fronteiras

Para “acender se temperatura for maior ou igual a 40”, teste 39, 40 e 41. Os resultados devem ser apagado, aceso e aceso. Uma tabela preparada antes do teste ajuda a distinguir erro na regra de erro na escrita do código.

## Exemplos e saída esperada
Uma pergunta lógica: True.
Dois caminhos: NORMAL e Teste concluído. A última linha está fora dos dois blocos.

## Exercícios
1. Preveja o resultado de 40 > 40 e de 40 >= 40.
2. Faça um indicador por mensagem: se peca_presente for True, mostrar “Conferir”; caso contrário, “Aguardar”. Teste os dois valores.
3. Crie alarme de temperatura com limite 40 e teste 39, 40 e 41. Depois explique como seria mudar a regra para “exceder 40”.
