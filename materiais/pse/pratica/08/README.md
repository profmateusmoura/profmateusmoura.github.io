# Aula 08 — Depurar e preparar a primeira bancada

Depurar é investigar a diferença entre o que foi previsto e o que foi observado. Um erro é uma informação sobre a execução. Não apague o programa inteiro e não troque vários fios ao mesmo tempo: faça uma hipótese, altere uma coisa e registre o resultado.


Ler o traceback de baixo para cima

A última linha normalmente informa o tipo de erro e uma descrição. As linhas acima mostram arquivos, números de linha e chamadas. Comece pelo erro e encontre a linha indicada no seu arquivo; a causa também pode estar na linha anterior, por exemplo uma aspa que não foi fechada.


Reconhecer quatro famílias

SyntaxError indica escrita inválida, como dois-pontos ou parêntese ausente. IndentationError indica estrutura de espaços inválida. NameError indica um nome não definido naquele ponto. OSError costuma envolver uma operação de entrada/saída que falhou; sensor desconectado é uma hipótese, mas endereço, alimentação, driver e barramento também devem ser investigados.


Separar lógica, ambiente e circuito

Primeiro execute print("Programa chegou aqui"). Se a mensagem não aparece, confira arquivo, execução e interpretador. Se aparece, acrescente uma etapa por vez. Se não há erro, mas o resultado é errado, compare com a tabela de testes: isso pode ser um erro de lógica. Se aparece OSError no OLED, confirme alimentação, GND, SDA/SCL e endereço com scan antes de acusar defeito do sensor.


Passar do console para o pino

Até aqui as mensagens representaram ações. A próxima aula configura Pin.OUT e escreve níveis no GPIO para um LED com resistor. Leia o guia de bancada antes de montar. No Wokwi a primeira montagem já vem descrita no JSON; na placa física, o professor confere as ligações com a alimentação desligada.

## Exemplos e saída esperada
Mensagens de rastreamento: Mensagens 1, 2, caminho normal e 4, nessa ordem.

## Exercícios
1. No papel, diagnostique print("Olá) e indique o que falta.
2. No papel, compare tempo = 2 com print(Tempo). Proponha a menor correção.
3. Crie um registro de depuração com sintoma, hipótese, um teste, resultado observado e conclusão. Use uma decisão de temperatura como caso.
