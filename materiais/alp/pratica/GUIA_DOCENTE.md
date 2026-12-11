# Guia docente - ALP

## Um ciclo de aula

Situação concreta; previsão individual; desenho no caderno; execução literal por uma colega; comparação com laboratório; implementação; teste; revisão justificada. Não entregue a solução antes da primeira tentativa de planejamento.

## Observar pensamento computacional

Confira se o aluno identifica dados e regras, decompõe a tarefa, reconhece um padrão aplicável, justifica a abstração e avalia seu procedimento. A presença de um desenho bonito não comprova esses comportamentos; peça explicações sobre cenários e revisões.

## Representações

Entrada manual e saída na tela têm símbolos específicos. Ler e converter ficam separados. Um losango escolhe um ramo por avaliação. O desenho de for explicita o funcionamento de range e não exige transformar o código em while. Chamadas de funções são passos conceituais com argumentos e retorno; subdiagramas permitem abrir o cálculo.

## Conferência por problema

### F01 - Um atendimento compreensível

Foco: Decomponha a comunicação em três ações observáveis. Avalie se inverter a ordem preserva o propósito.

Papel no capítulo 01; Python em 03.

Cenário Aviso inicial

```text
Lojas Blue
Atendimento aberto
Aguarde sua vez
```

Cenário Repetir a mesma tarefa

```text
Lojas Blue
Atendimento aberto
Aguarde sua vez
```

### F02 - Organizar a expedição

Foco: Abstração: representar a comunicação do procedimento sem fingir que o computador embalou o produto.

Papel no capítulo 01; Python em 03.

Cenário Roteiro completo

```text
Separar produto
Conferir etiqueta
Embalar produto
Encaminhar retirada
```

Cenário Nova execução

```text
Separar produto
Conferir etiqueta
Embalar produto
Encaminhar retirada
```

### F03 - Planejar o subtotal

Foco: Decomposição: separar o recebimento dos dois dados, o cálculo e a apresentação. O plano será implementado após estudar operações.

Papel no capítulo 02; Python em 05.

Cenário Três unidades

```text
Subtotal: 3600
```

Cenário Uma unidade

```text
Subtotal: 1200
```

Cenário Preço zero

```text
Subtotal: 0
```

### F04 - Planejar caixas e sobras

Foco: Reconhecimento de padrões: a mesma estrutura resolve caixas, pacotes e grupos, desde que as unidades e o domínio sejam compatíveis.

Papel no capítulo 02; Python em 05.

Cenário Com sobra

```text
Caixas: 3
Sobras: 2
```

Cenário Sem sobra

```text
Caixas: 3
Sobras: 0
```

Cenário Nenhuma unidade

```text
Caixas: 0
Sobras: 0
```

### F05 - Saldo atual e fotografia anterior

Foco: Rastreamento: registrar o valor de cada nome em cada instante, sem deduzir mudanças que nenhuma instrução realizou.

Papel no capítulo 03; Python em 03.

Cenário Reatribuição

```text
Saldo: 5
Anterior: 8
```

Cenário Recomeçar do início

```text
Saldo: 5
Anterior: 8
```

### F06 - Número e texto com a mesma aparência

Foco: Abstração de dados: distinguir significado, representação e aparência. Classificar apenas pela forma impressa pode levar a uma conclusão errada.

Papel no capítulo 03; Python em 03.

Cenário Tipos diferentes

```text
18 int
18 str
```

Cenário Mesmo roteiro

```text
18 int
18 str
```

### F07 - Atendimento pelo nome

Foco: Decomponha cada interação em pergunta, resposta e uso do dado. Identifique quem produziu cada texto visto no terminal.

Papel no capítulo 04; Python em 04.

Cenário Ana no Centro

```text
Cliente: Ana
Unidade: Centro
```

Cenário Nome com espaço

```text
Cliente: Ana Clara
Unidade: Norte
```

### F08 - Uma quantidade digitada

Foco: Abstração: caracteres recebidos e valor numérico convertido são representações diferentes; explicite a transformação.

Papel no capítulo 04; Python em 04.

Cenário Oito unidades

```text
Quantidade: 8
Tipo: int
```

Cenário Quantidade zero

```text
Quantidade: 0
Tipo: int
```

Cenário Espaços externos

```text
Quantidade: 12
Tipo: int
```

### F09 - O troco da compra

Foco: Decomposição em etapas dependentes: o cálculo de troco usa um resultado intermediário, o subtotal.

Papel no capítulo 05; Python em 05.

Cenário Com troco

```text
Subtotal: 3600
Troco: 400
```

Cenário Pagamento exato

```text
Subtotal: 3600
Troco: 0
```

### F10 - Do lote às caixas

Foco: Reconhecimento de padrão e verificação: reconstrua a quantidade inicial a partir dos resultados.

Papel no capítulo 05; Python em 05.

Cenário Dezessete em caixas de cinco

```text
Caixas: 3
Sobras: 2
Reconstruído: 17
```

Cenário Lote menor que uma caixa

```text
Caixas: 0
Sobras: 3
Reconstruído: 3
```

Cenário Lote exato

```text
Caixas: 4
Sobras: 0
Reconstruído: 20
```

### F11 - Uma retirada seria permitida?

Foco: Abstração de uma regra: transformar uma frase com duas exigências numa expressão cujo resultado possa ser verificado.

Papel no capítulo 06; Python em 06.

Cenário Dentro do saldo

```text
Permitida: True
Saldo preservado: 8
```

Cenário Quantidade zero

```text
Permitida: False
Saldo preservado: 8
```

Cenário Acima do saldo

```text
Permitida: False
Saldo preservado: 8
```

### F12 - Investigar a regra de frete

Foco: Generalização: a regra combina alternativas; teste cada motivo isoladamente e o caso em que nenhum vale.

Papel no capítulo 06; Python em 06.

Cenário Abaixo do limite

```text
Frete grátis: False
```

Cenário No limite

```text
Frete grátis: True
```

Cenário Retirada na loja

```text
Frete grátis: True
```

### F13 - Retirar sem tornar o saldo negativo

Foco: Refinamento: a condição de F11 passa a escolher entre atualizar e preservar estado.

Papel no capítulo 07; Python em 07.

Cenário Retirada comum

```text
Retirada realizada
Saldo final: 5
```

Cenário Retirada total

```text
Retirada realizada
Saldo final: 0
```

Cenário Recusa

```text
Retirada recusada
Saldo final: 8
```

### F14 - Separar lotes pares e ímpares

Foco: Reconhecer padrão: a propriedade depende do resto, não de enumerar todos os números pares.

Papel no capítulo 07; Python em 07.

Cenário Par

```text
Par
```

Cenário Ímpar

```text
Ímpar
```

Cenário Zero

```text
Par
```

### F15 - Três situações de estoque

Foco: Decomposição de uma classificação: construir faixas exclusivas e conferir seus limites.

Papel no capítulo 08; Python em 08.

Cenário Zerado

```text
Sem estoque
```

Cenário Último valor baixo

```text
Estoque baixo
```

Cenário Fronteira suficiente

```text
Estoque suficiente
```

### F16 - Frete por região

Foco: Abstração e representação: o mesmo conjunto de alternativas pode ter mais de uma escrita, preservando o contrato.

Papel no capítulo 08; Python em 08.

Cenário Centro

```text
Frete: 500
```

Cenário Retirada

```text
Frete: 0
```

Cenário Outra região

```text
Região desconhecida
```

### F17 - Etiquetas com while

Foco: Reconhecimento de repetição e prova de progresso: cada volta aproxima o estado da condição de saída.

Papel no capítulo 09; Python em 09.

Cenário Três etiquetas

```text
Etiqueta: 1
Etiqueta: 2
Etiqueta: 3
```

Cenário Uma etiqueta

```text
Etiqueta: 1
```

Cenário Nenhuma etiqueta

```text

```

### F18 - Reposição por pequenas entregas

Foco: Avaliação: atingir uma meta mínima não exige igualdade exata; a condição precisa refletir essa regra.

Papel no capítulo 09; Python em 09.

Cenário Três entregas

```text
Após entrega: 4
Após entrega: 6
Após entrega: 8
Saldo final: 8
```

Cenário Já suficiente

```text
Saldo final: 8
```

Cenário Ultrapassar o mínimo

```text
Após entrega: 5
Após entrega: 7
Após entrega: 9
Saldo final: 9
```

### F19 - Etiquetas com for

Foco: Generalização: duas estruturas podem representar o mesmo percurso; justifique início e limite exclusivo.

Papel no capítulo 10; Python em 10.

Cenário Três etiquetas

```text
Etiqueta: 1
Etiqueta: 2
Etiqueta: 3
```

Cenário Uma etiqueta

```text
Etiqueta: 1
```

Cenário Nenhuma etiqueta

```text

```

### F20 - Conferência em contagem regressiva

Foco: Reconhecimento de padrão: contagem tem direção; adapte início, comparação implícita e passo.

Papel no capítulo 10; Python em 10.

Cenário Três volumes

```text
Restam: 3
Restam: 2
Restam: 1
Conferência encerrada
```

Cenário Um volume

```text
Restam: 1
Conferência encerrada
```

Cenário Sem volumes

```text
Conferência encerrada
```

### F21 - Um lote terminado por sentinela

Foco: Abstração: distinguir dado de controle e dado a acumular. O teste anterior à soma impede incluir a sentinela.

Papel no capítulo 11; Python em 11.

Cenário Duas leituras úteis

```text
Total: 12
Contagem: 2
Média: 6.0
```

Cenário Somente sentinela

```text
Total: 0
Contagem: 0
Nenhum item
```

Cenário Uma leitura útil

```text
Total: 5
Contagem: 1
Média: 5.0
```

### F22 - O maior lote observado

Foco: Padrão de seleção: manter apenas o melhor valor visto, sem guardar toda a sequência em uma coleção.

Papel no capítulo 11; Python em 11.

Cenário Recorde no meio

```text
Maior: 8
```

Cenário Um lote zero

```text
Maior: 0
```

Cenário Empate

```text
Maior: 5
```

### F23 - Insistir até receber um inteiro positivo

Foco: Refinamento: a precondição de F08 passa a ser verificada por um algoritmo com novas tentativas e causas distintas de recusa.

Papel no capítulo 12; Python em 12.

Cenário Texto, zero e acerto

```text
Digite um inteiro
Use valor positivo
Quantidade: 3
```

Cenário Acerto na primeira

```text
Quantidade: 2
```

Cenário Negativo e acerto

```text
Use valor positivo
Quantidade: 4
```

### F24 - Um menu que permanece aberto

Foco: Decomposição: uma estrutura mantém o menu; outra seleciona a ação. São responsabilidades diferentes.

Papel no capítulo 12; Python em 12.

Cenário Erro, consulta e saída

```text
Opção inválida
Saldo: 8
Atendimento encerrado
```

Cenário Sair imediatamente

```text
Atendimento encerrado
```

Cenário Duas consultas

```text
Saldo: 8
Saldo: 8
Atendimento encerrado
```

### F25 - Uma função para subtotal

Foco: Decomposição e generalização: separar cálculo puro de interação e reutilizar a mesma função com outros argumentos.

Papel no capítulo 13; Python em 13.

Cenário Três unidades

```text
Subtotal: 3600
```

Cenário Uma unidade

```text
Subtotal: 800
```

Cenário Preço zero

```text
Subtotal: 0
```

### F26 - Uma função responde à regra de retirada

Foco: Abstração de contrato: o chamador conhece entradas e resposta, sem duplicar a expressão em vários lugares.

Papel no capítulo 13; Python em 13.

Cenário Solicitação aceita

```text
Solicitada: True
Acima do saldo: False
Saldo: 8
```

Cenário Solicitação zero

```text
Solicitada: False
Acima do saldo: False
Saldo: 8
```

Cenário Saldo zerado

```text
Solicitada: False
Acima do saldo: False
Saldo: 0
```

### F27 - Coordenar uma cotação

Foco: Decomposição: cada retorno alimenta a próxima etapa; o fluxo de dados conecta responsabilidades pequenas.

Papel no capítulo 14; Python em 14.

Cenário Compra com frete

```text
Total: 4100
```

Cenário Sem frete

```text
Total: 3600
```

### F28 - Relatório de vários itens

Foco: Reconhecer padrão: repetir uma transformação já testada e acumular seus resultados, sem duplicar a fórmula.

Papel no capítulo 14; Python em 14.

Cenário Dois itens

```text
Item: 2000
Item: 1500
Total: 3500
```

Cenário Sem itens

```text
Total: 0
```

Cenário Um item

```text
Item: 800
Total: 800
```

### F29 - Somar os dígitos de uma etiqueta

Foco: Abstração e padrão: cada volta resolve o mesmo subproblema para uma parte menor do número.

Papel no capítulo 15; Python em 15.

Cenário Código 1203

```text
Código: 1203
Soma: 6
```

Cenário Zero

```text
Código: 0
Soma: 0
```

Cenário Um dígito

```text
Código: 7
Soma: 7
```

### F30 - Agrupar dois lotes por uma medida comum

Foco: Avaliação e progresso: explicar por que as substituições preservam a pergunta e reduzem o problema.

Papel no capítulo 15; Python em 15.

Cenário Dezoito e doze

```text
Estado: 12 6
Estado: 6 0
MDC: 6
```

Cenário Coprimos

```text
Estado: 5 2
Estado: 2 1
Estado: 1 0
MDC: 1
```

Cenário Valores iguais

```text
Estado: 8 0
MDC: 8
```

### F31 - Atendimento com várias retiradas

Foco: Integrar: separar repetição do atendimento, decisão da opção, regra da retirada e mudança de estado.

Papel no capítulo 16; Python em 16.

Cenário Aceita, recusa, encerra

```text
Retirada realizada
Saldo: 5
Retirada recusada
Saldo: 5
Encerrando
Saldo final: 5
```

Cenário Sair sem retirar

```text
Encerrando
Saldo final: 8
```

Cenário Retirada total

```text
Retirada realizada
Saldo: 0
Encerrando
Saldo final: 0
```

### F32 - Fechar a compra e conferir a regra

Foco: Verificar o modelo completo: casos comuns, vazios e de fronteira precisam produzir resultados coerentes em papel, simulação e Python.

Papel no capítulo 16; Python em 16.

Cenário No limite grátis

```text
Subtotal: 10000
Frete: 0
Total: 10000
```

Cenário Abaixo do limite

```text
Subtotal: 3600
Frete: 500
Total: 4100
```

Cenário Compra vazia

```text
Subtotal: 0
Frete: 0
Total: 0
```

## Limites da simulação

Os roteiros novos e os programas Python são gerados de uma mesma definição e comparados por cenários. O navegador não executa Python arbitrário. O domínio indicado em cada problema continua necessário; o limite de etapas protege a demonstração de entradas sem encerramento. Os dados das Lojas Blue são sintéticos.
