# Aula 07 — Repetições e o modelo configuração + laço

Um programa embarcado frequentemente configura recursos uma vez e depois repete leituras e decisões. Isso é um modelo de organização que construiremos em Python, não duas palavras mágicas obrigatórias da linguagem. Um script também pode terminar; em aplicações de monitoramento, escolhemos manter um laço ativo.


Enquanto a condição for verdadeira

while condicao: testa a condição antes de cada passagem. Se ela for falsa, o corpo não executa. Se for verdadeira, o corpo executa e o teste acontece novamente. O bloco precisa avançar o estado quando a intenção é terminar: esquecer a atualização pode criar uma repetição sem fim.


Começar com uma repetição finita

Use um contador de 1 até 3. Escreva numa tabela o valor antes do teste, a mensagem e o valor após a atualização. Ao chegar a 4, a condição contador <= 3 fica falsa. Esse rastreamento deixa visível por que ocorreram três passagens.


Depois repetir para sempre

True é sempre verdadeiro, portanto while True mantém o bloco repetindo. print de inicialização fica antes do laço. Mensagens de ciclo ficam dentro dele. Reiniciar a simulação começa novamente pelo início; terminar uma passagem do laço não reinicia a configuração.


Interromper faz parte do trabalho

No Wokwi, use Parar; no REPL, Ctrl+C solicita interrupção e pode mostrar KeyboardInterrupt. Isso pode ser esperado, e não um defeito do algoritmo. Um programa infinito precisa de uma forma de teste e de interrupção. Mais adiante, as pausas serão substituídas por temporização que permite vigiar outras entradas.

## Exemplos e saída esperada
Repetição que termina: Peça 1, Peça 2, Peça 3 e Lote concluído.
Configuração e vigilância: Sistema iniciado uma vez e Aguardar peça repetidamente. Interrompa após observar três mensagens.

## Exercícios
1. Simule no papel contador = 1; enquanto contador <= 3: mostrar e somar 1.
2. Transforme duas mensagens com pausa em um ciclo contínuo. Coloque “Sistema iniciado” antes do laço.
3. Explique o efeito de mover “Sistema iniciado” para dentro do laço. Teste e depois restaure.
