# Aula 04 — Variáveis, valores e nomes

Uma variável associa um nome a um valor. Pense numa etiqueta que permite consultar uma informação: bancada pode guardar o texto Bancada_01 e tempo pode guardar o número 2. A etiqueta não é o próprio texto. Não coloque aspas no nome quando quiser consultar seu valor.


Atribuição e leitura

O sinal = faz uma atribuição: nome = valor. Primeiro Python avalia o lado direito, depois associa o resultado ao nome da esquerda. Isso não é uma pergunta de igualdade. Ao executar print(nome), você consulta a associação atual. A variável precisa existir antes dessa consulta.


Texto e número não são iguais

"2" é texto e 2 é número inteiro; 1.5 é número com parte fracionária. No código Python, use ponto decimal. A vírgula separa argumentos de print, por exemplo print("Tempo:", tempo). Não escreva 1,5 querendo representar um segundo e meio.


Trocar um valor muda consultas futuras

Se tempo começa em 2 e depois recebe 3, uma impressão feita antes da mudança mostra 2 e uma impressão feita depois mostra 3. A mensagem anterior não é reescrita. Execute o programa de cima para baixo e registre a variável depois de cada atribuição.


Nomes legíveis ajudam a encontrar erros

Use nomes como tempo_montagem e quantidade_pecas. Não comece com número, não use espaço e mantenha a mesma grafia em todas as referências. Tempo e tempo são nomes diferentes. Prefira valores com unidade indicada no nome quando isso evitar ambiguidade, como tempo_segundos.

## Exemplos e saída esperada
Etiquetas e valores: Local: Bancada_01 e Tempo: 1.5 em duas linhas.
Atualizar uma contagem: Primeiro 1, depois 2.

## Exercícios
1. Crie bancada e operador, depois imprima os dois valores.
2. Antes de executar, preveja as duas saídas: tempo = 2; imprimir tempo; tempo = 4; imprimir tempo.
3. Defina quantidade = 3 e acrescente duas peças com quantidade = quantidade + 2. Mostre o resultado e explique o lado direito.
