"""Aberturas, progressão e intervenções docentes da nova trilha de ALP."""
chapters=[]
def add(slug,title,goal,sections,legacy=(),thinking=''):
    chapters.append(dict(slug=slug,title=title,goal=goal,sections=sections,legacy=list(legacy),thinking=thinking))

add('01_problemas_e_pensamento_computacional','Problemas, algoritmos e pensamento computacional',
'Entender uma tarefa, selecionar dados relevantes e descrever uma solução verificável.',[
('Começar pela pergunta, não pelo comando', '''As Lojas Blue querem organizar um atendimento. “Fazer um sistema” ainda é um desejo amplo; “exibir três orientações nesta ordem” já é uma tarefa observável. Antes de abrir o editor, escreva o que deve acontecer e como alguém poderá conferir o resultado. O computador precisará de instruções suficientemente claras para executar o procedimento que foi descrito.

Uma solução pode estar incorreta mesmo que o programa rode sem mensagem de erro. Se as orientações aparecem em ordem inadequada, o objetivo de comunicação não foi atendido. Separe, portanto, a pergunta sobre a sintaxe da pergunta sobre o comportamento. Nesta abertura, o trabalho é entender e representar a tarefa; o Python começará depois.'''),
('Pensamento computacional em ações concretas', '''Vamos praticar quatro ações: decompor uma tarefa, reconhecer estruturas que se repetem, abstrair características relevantes e construir um procedimento. Usaremos também previsão, teste, avaliação e revisão. Esses nomes descrevem práticas que se complementam; não são quatro caixas que precisam aparecer rigidamente em toda solução.

Para um roteiro de expedição, decompor é separar orientação, conferência, embalagem e encaminhamento. Reconhecer padrão é perceber que vários atendimentos seguem uma sequência. Abstrair é selecionar os dados necessários à tarefa de comunicação, sem modelar todas as características de uma loja. Construir o algoritmo é ordenar ações e definir o que será observado.'''),
('Decompor antes de escrever funções', '''Decomposição começa no raciocínio e pode ser feita no papel. Pergunte quais partes têm resultados próprios e quais dependem das anteriores. Para fechar uma compra, podemos identificar recebimento dos itens, cálculo de subtotais, aplicação da regra de frete e apresentação do total. Mais adiante, algumas dessas responsabilidades poderão virar funções.

Por enquanto, não precisamos conhecer def para dividir o problema. Escreva cartões com ações e peça a outra pessoa para colocá-los em ordem. Se duas interpretações parecerem possíveis, refine o enunciado: o que exatamente se recebe, calcula ou apresenta? A revisão da linguagem já faz parte da construção da solução.'''),
('Entradas, processamento, saídas e regras', '''Entrada é a informação disponibilizada para resolver a tarefa. Processamento reúne transformações e escolhas. Saída é o resultado apresentado. Há também regras e precondições: um tamanho de caixa deve ser positivo, um preço pode estar em centavos e uma mensagem pode ter uma ordem obrigatória. Escreva essas informações separadamente.

Nem todo problema tem entrada pelo teclado. Um aviso fixo pode apenas apresentar textos. Também não basta listar entradas e saídas: precisamos descrever o caminho entre elas. Em cada atividade, identifique quais resultados intermediários ajudam a explicar esse caminho e quais informações realmente não participam da pergunta.'''),
('Algoritmo e programa são representações relacionadas', '''Um algoritmo descreve passos para realizar uma tarefa. Podemos representá-lo em linguagem comum, pseudocódigo ou fluxograma e depois implementá-lo em Python. A representação precisa permitir acompanhar a ordem das ações e as condições que escolhem caminhos ou controlam repetições.

Uma mesma ideia pode ter implementações diferentes. Ao comparar duas, confira se obedecem às mesmas regras para as entradas previstas. Não conclua que duas soluções são equivalentes só porque produziram uma resposta igual num único teste. A construção de exemplos e contraexemplos ajuda a investigar essa equivalência.'''),
('Executar no papel e encontrar a primeira divergência', '''Uma pessoa assume o papel de executor e segue somente as instruções escritas; outra observa o objetivo. O executor não deve completar silenciosamente o que ficou ambíguo. Ao surgir uma divergência, marquem a primeira instrução em que o entendimento mudou e reescrevam-na.

Esse exercício introduz o teste de mesa: registrar o que acontece a cada passo. No início, a tabela pode ter apenas etapa e mensagem. Quando surgirem variáveis, acrescentaremos seus valores; quando surgirem decisões, o resultado de cada condição. O registro cresce junto com o problema.'''),
('Usar o caderno de problemas ao longo da disciplina', '''Os problemas F01 a F32 acompanham esta trilha. Cada ficha tem situação, domínio das entradas, cenários e espaço para o seu desenho. Primeiro interprete e planeje no caderno. Depois compare com a explicação e com o laboratório. Ao chegar ao capítulo indicado, implemente o exercício Python com o mesmo identificador.

Guarde a primeira versão do seu plano. Após testar o programa, use outra cor para registrar correções e justificar mudanças. A comparação entre versões permitirá observar o desenvolvimento do raciocínio, inclusive quando uma primeira tentativa estiver incompleta.''')],thinking='Explique o objetivo e retire um detalhe irrelevante sem perder a capacidade de resolver a tarefa.')

add('02_sequencias_e_fluxogramas','Sequência e primeiros fluxogramas',
'Ler e construir diagramas, distinguindo entrada manual, processamento e saída na tela.',[
('Transformar uma sequência em percurso visível', '''Um fluxograma representa o caminho de execução com símbolos e setas. Comece pelo terminal Início, siga cada conexão e procure como o percurso chega ao Fim. Em um algoritmo sequencial, cada ação conduz à seguinte. O desenho não substitui o enunciado: ele expressa uma solução para as regras que você identificou.

No problema de subtotal, os dados entram antes de o cálculo usá-los. Exibir uma variável antes de determinar seu valor seria uma falha de ordem. Desenhe inicialmente os blocos em cartões soltos e só depois trace as setas. Isso facilita revisar o procedimento sem apagar uma página inteira.'''),
('Uma legenda estável para o curso', '''Usaremos terminal arredondado para início e fim; retângulo para processamento; losango para decisão; quadrilátero com a parte superior inclinada para entrada manual pelo teclado; símbolo de exibição com lateral curva para saída na tela; retângulo com duas linhas verticais para chamada de subprograma. O paralelogramo ficará reservado a entrada ou saída genérica, quando o dispositivo não for especificado.

Os rótulos também importam: Ler quantidade, Calcular subtotal e Exibir resultado são ações com significados diferentes. Cor será um apoio adicional, mas o formato e o texto permitirão compreender o desenho também numa impressão sem cores. Decisões terão saídas explicitamente identificadas como Sim e Não.'''),
('Ler um dado não é calcular com ele', '''A entrada manual representa o recebimento de uma resposta. Uma conversão de texto para número é uma transformação e aparece em um bloco de processamento separado. Ao estudar Python, veremos que input recebe texto e int tenta interpretá-lo como inteiro. Separar esses blocos torna visível uma operação que costuma ficar escondida numa expressão curta.

No caderno, registre a pergunta feita, um exemplo de resposta e o valor disponível depois da conversão. Não coloque uma soma no símbolo de teclado apenas porque seus operandos foram digitados. O dispositivo informa de onde veio o dado; o processamento informa o que fizemos com ele.'''),
('Setas, decisões e repetição: uma primeira leitura', '''Leia as setas como instruções de percurso, não como decoração. Um losango faz uma pergunta cujo resultado escolhe uma saída. Uma seta que retorna pode fazer parte de uma repetição; precisaremos verificar o que muda para que essa repetição termine. Esses mecanismos serão desenvolvidos nos capítulos correspondentes.

Para começar, construa os fluxogramas sequenciais de F03 e F04. Depois observe um exemplo de decisão apenas para localizar a pergunta e os ramos. Você não precisa programar uma repetição nesta etapa. A progressão partirá de sequência, passará por escolhas e então chegará a retornos controlados.'''),
('Um teste de mesa para acompanhar o desenho', '''Monte uma tabela com bloco visitado, dados conhecidos e saída produzida. Antes de um cálculo, confira se seus operandos já foram recebidos. Depois do cálculo, registre o resultado com sua unidade. No exemplo de caixas, caixas completas e unidades restantes não representam a mesma grandeza.

Siga um único cenário por vez. Ao trocar a entrada, recomece o estado inicial; não carregue por acidente uma resposta da execução anterior. Isso prepara a comparação com o laboratório, que também reinicia ao selecionar outro cenário.'''),
('Construir, comparar e revisar', '''Uma atividade pode pedir que você desenhe a partir de um texto; outra pode fornecer o desenho e pedir uma explicação. Praticaremos também blocos fora de ordem, setas ausentes, condições incompletas e comparação com código. Cada modalidade exige observar o mesmo algoritmo por outro ângulo.

Quando corrigir um fluxograma, explique a causa do erro. “Troquei a seta” é uma descrição da edição; “o cálculo precisava acontecer antes de exibir seu resultado” é uma justificativa. O objetivo é conseguir defender o percurso e verificar seu comportamento.'''),
('Do desenho à implementação futura', '''F03 e F04 começam aqui como planejamento e serão implementados no capítulo de expressões e cálculos. A ficha informa esse reencontro. Isso permite discutir o raciocínio antes da linguagem e, depois, verificar se o programa corresponde ao plano original.

Guarde os nomes dos dados e as unidades que escolheu. Ao implementar, eles ajudarão a nomear variáveis e interpretar as saídas. Se descobrir uma regra ausente, atualize enunciado, desenho e programa; a consistência entre essas representações é parte da aprendizagem.''')],thinking='Explique o significado de cada forma e justifique a ordem de dois blocos dependentes.')

add('03_primeiros_programas_variaveis_e_estado','Primeiros programas, variáveis e estado',
'Relacionar sequência, saída, atribuição, tipos e evolução dos valores.',[
('Executar uma instrução de cada vez', '''Agora vamos implementar mensagens e acompanhar dados em Python. O editor contém o texto do programa; o terminal apresenta a interação da execução. Salve um arquivo .py e execute-o desde o início. Alterar o texto no editor não muda retroativamente uma execução já terminada.

Compare os primeiros exemplos com F01 e F02. Cada símbolo de exibição corresponde a uma ação de saída. Depois observe F05: além da ordem das mensagens, precisamos acompanhar associações entre nomes e valores. A tabela de estado será nossa memória externa durante a análise.'''),
('Atribuição registra o valor daquele instante', '''Em saldo = 8, o lado direito fornece um valor e o nome do lado esquerdo passa a referir-se a ele. Em anterior = saldo, usamos o valor atual de saldo. Uma atribuição posterior a saldo não reexecuta a anterior nem cria uma fórmula viva como a de uma planilha.

Use cartões de valor e etiquetas de nome para representar o processo. Essa imagem é um recurso didático; os nomes não são caixas físicas de memória que você controla diretamente. Para os valores escalares deste início, acompanhe primeiro qual valor cada nome permite consultar.'''),
('Tipos e apresentação não são a mesma pergunta', '''O número 18 e o texto 18 podem parecer iguais quando impressos. O tipo distingue operações e significados. int representa inteiros, float números de ponto flutuante, str texto e bool valores booleanos. A simples declaração de uma variável não exige escrever seu tipo antes do nome.

Faça F06 com uma coluna para valor e outra para tipo. Ao explicar uma execução, diga se uma diferença veio de reatribuição, de conversão ou apenas de apresentação. Conversões de entradas serão retomadas no próximo capítulo.''')],legacy=[('01_output',None),('03_variaveis_e_tipos',[1,2,3,6])],thinking='Preveja o estado após cada atribuição e identifique uma informação que a saída sozinha não revela.')
add('04_entrada_tipos_e_conversoes','Entrada, tipos e conversões',
'Receber respostas, armazenar textos e convertê-los segundo um contrato de entrada.',[
('Separar a pergunta da resposta', '''O programa mostra um convite, aguarda uma linha e recebe o texto confirmado com Enter. O convite foi produzido pelo código; os caracteres digitados vieram da pessoa; a saída posterior pode reapresentar esse dado. Registre as três origens ao observar o terminal.

Nos fluxogramas, a leitura usa a forma de entrada manual. Nos exemplos numéricos, um retângulo seguinte faz a conversão. Essa separação também aparece no Python acompanhado: primeiro texto_saldo = input(...), depois saldo = int(texto_saldo).'''),
('Contrato antes do tratamento de erro', '''Nesta etapa, os exercícios numéricos indicam formatos válidos. Um texto que não representa inteiro pode provocar ValueError; o tratamento dessa falha será construído no capítulo de validação. Declarar uma precondição é diferente de implementar uma validação.

Não acrescente silenciosamente regras que o programa ainda não verifica. Ao testar, use as entradas previstas e descreva o limite da conclusão. F23 retomará a leitura numérica e acrescentará tentativas, mensagens e tratamento de erro.'''),
('Reutilizar uma informação recebida', '''Guardar a resposta em uma variável permite utilizá-la em mais de uma instrução sem pedir novamente. Uma segunda chamada a input, por outro lado, representa outra interação e pode receber outro texto. Conte as leituras antes de preparar os dados de teste.

No laboratório, as respostas são fornecidas previamente para podermos acompanhar o percurso. Isso é uma simulação de entrada, não a execução de Python no navegador. Nos arquivos .py, as perguntas são respondidas no terminal.''')],legacy=[('02_input',[1,2,3,4,5]),('03_variaveis_e_tipos',[4,5])],thinking='Decomponha receber, converter e usar; explique qual etapa pode falhar para um texto malformado.')
add('05_expressoes_e_calculos','Expressões e cálculos',
'Construir fórmulas com unidades claras e interpretar seus resultados.',[
('Da pergunta à fórmula', '''Antes de escolher um operador, diga o que o resultado representa. Preço em centavos multiplicado por quantidade produz subtotal em centavos. No cálculo de troco, o subtotal precisa existir antes da diferença entre pagamento e compra. Nomeie esses resultados intermediários para facilitar a leitura.

F03 reaparece agora como programa. Confira os valores do seu fluxograma original e explique cada correspondência: leituras, conversões, cálculo e exibição. O fato de uma expressão caber numa linha não elimina as etapas do raciocínio.'''),
('Divisão real, caixas completas e sobras', '''A divisão real informa uma razão; a divisão inteira e o resto respondem às perguntas de F04. Para quantidades não negativas e capacidade positiva, caixas × capacidade + sobras deve reconstruir o lote inicial. Esse relacionamento ajuda a avaliar os resultados.

Com números negativos, divisão inteira usa arredondamento para baixo. Não transporte automaticamente a interpretação física de caixas para um domínio em que quantidades negativas não fazem sentido. Declare o domínio e escolha testes compatíveis com ele.'''),
('Revisar por relações, não só por uma resposta', '''Um exemplo correto é evidência sobre aquele cenário. Para investigar a regra, varie quantidade, use pagamento exato e teste lotes menores que uma caixa. Registre a previsão antes de executar. A comparação ajuda a descobrir se a fórmula representa a pergunta ou apenas coincidiu com um número esperado.

Trabalharemos com centavos inteiros nos problemas novos para manter as unidades explícitas. Os exemplos complementares também discutem float e formatação: exibir duas casas controla a apresentação, não transforma uma aproximação binária em um valor monetário exato.''')],legacy=[('04_operadores',[1,2,3,6])],thinking='Explique as unidades de cada expressão e use uma relação para conferir o cálculo.')
add('06_comparacoes_e_logica','Comparações e lógica booleana',
'Traduzir regras em expressões e investigar condições de fronteira.',[
('Uma pergunta também produz um valor', '''Uma comparação devolve uma resposta booleana e não modifica os operandos. Em F11, a quantidade pode ser positiva e caber no saldo; a resposta permitida é armazenada, mas o saldo permanece igual. Calcular uma condição e executar uma mudança são responsabilidades diferentes.

Leia >= e > com cuidado. O primeiro inclui igualdade; o segundo não. Para cada limite importante, escolha um valor abaixo, um igual e um acima. A investigação de fronteiras começa aqui e continuará quando as condições passarem a escolher caminhos.'''),
('Combinar exigências e alternativas', '''and representa exigências simultâneas; or combina alternativas; not nega a resposta de uma condição. Escreva a frase completa antes da expressão. Para retirar, quantidade positiva e saldo suficiente precisam valer juntos. Para frete gratuito em F12, uma das alternativas pode bastar.

Monte uma tabela com as respostas das condições componentes antes da resposta combinada. Isso permite localizar um equívoco no operador ou numa comparação específica. Uma expressão composta não deve ser decorada como um desenho sem significado.'''),
('Curto-circuito e domínio das operações', '''Em and, uma primeira parte falsa pode dispensar a segunda; em or, uma primeira parte verdadeira pode dispensá-la. A ordem pode proteger uma operação, como verificar divisor diferente de zero antes de dividir. Essa proteção precisa fazer parte da expressão, e não de uma suposição externa.

Neste capítulo usamos expressões lógicas com resultados booleanos. Python também permite usos de and e or que devolvem operandos; esse detalhe não altera o contrato das condições construídas aqui. Concentre-se em comparar, combinar e justificar a resposta para os dados previstos.''')],legacy=[('04_operadores',[4,5])],thinking='Crie um caso que diferencie and de or e outro que diferencie > de >=.')
add('07_decisao_simples_e_alternativa','Decisão simples e alternativa',
'Escolher caminhos e distinguir alteração permitida de estado preservado.',[
('A expressão passa a escolher o percurso', '''F11 calculava uma resposta; F13 usa essa resposta para autorizar uma retirada. O losango tem duas saídas rotuladas. Siga somente a correspondente ao cenário atual. No caminho recusado, a subtração não acontece e o saldo permanece como antes.

Em Python, if e else delimitam esses blocos pela indentação. O que volta ao alinhamento externo aparece depois da decisão. Por isso exibir saldo final fora dos dois blocos permite observá-lo tanto no sucesso quanto na recusa.'''),
('Decisão simples e alternativa têm desenhos diferentes', '''Uma decisão simples pode executar um bloco ou apenas seguir adiante. Uma decisão alternativa escolhe um de dois blocos. Em ambos os casos, os caminhos podem se reunir numa etapa posterior. O ponto de encontro não significa executar o ramo que foi ignorado.

Faça primeiro o percurso com cartões. Marque quais instruções realmente executaram e quais ficaram fora daquela execução. Depois varie a entrada e compare. O desenho mostra possibilidades; o teste de mesa registra uma execução específica.'''),
('Testar a fronteira e a preservação', '''Uma retirada igual ao saldo é aceita e deixa zero; uma acima é recusada. Nos dois casos, confira a mensagem e o saldo posterior. Uma mensagem de erro não prova sozinha que o estado permaneceu correto.

Em F14, o resto da divisão decide paridade. Zero é par dentro do domínio adotado. Evite listas de números conhecidos: o algoritmo deve representar a propriedade e permitir justificar novas entradas.''')],legacy=[('05_if_elif_else',[1,2])],thinking='Marque o bloco que fica sem executar em cada cenário e explique por que isso protege a regra.')
add('08_multiplas_decisoes','Múltiplas decisões e seleção',
'Construir alternativas exclusivas, ordenar regras e investigar valores de fronteira.',[
('Uma classificação precisa cobrir suas faixas', '''F15 distingue estoque zero, baixo e suficiente. Escreva as faixas antes do código e confira se algum valor ficou sem classificação ou recebeu duas categorias. Numa cadeia if/elif/else, a primeira condição verdadeira determina o bloco escolhido.

O fluxograma pode representar essa cadeia por losangos sucessivos. A saída Não de uma pergunta conduz à próxima; uma saída Sim conduz ao bloco correspondente. Testar a regra geral primeiro pode impedir alcançar uma regra específica que você pretendia priorizar.'''),
('Testes independentes e alternativas exclusivas', '''Dois if independentes podem executar dois blocos. Uma cadeia de alternativas escolhe no máximo um. A diferença é importante quando dois avisos podem coexistir ou quando as categorias devem ser exclusivas. Escolha a estrutura pela regra do problema.

Use cartões de condição e de mensagem para construir as duas versões. Para uma mesma entrada, registre quantos testes foram realizados e quantas mensagens apareceram. O experimento ajuda a explicar o efeito da organização do controle.'''),
('Aprofundamento: seleção por valores com match/case', '''Depois de dominar if/elif, compare F16 com uma seleção por textos conhecidos. match/case pode representar escolhas por valores discretos; não o usaremos como substituto genérico de testes de faixa. O recurso exige Python 3.10 ou superior.

O caso curinga _ recebe valores não previstos quando colocado como alternativa final. Os textos Centro e centro continuam diferentes neste contrato. A escrita alternativa deve preservar entradas aceitas, saídas e tratamento de opções desconhecidas. Este aprofundamento não é pré-requisito para começar os laços.''')],legacy=[('05_if_elif_else',[3,4,5,6]),('06_match_case',None)],thinking='Desenhe um caso em que trocar a ordem das condições muda o resultado e explique a causa.')
add('09_repeticao_com_condicao','Repetição com condição: while',
'Explicar início, teste, atualização, retorno e encerramento de uma repetição.',[
('Por que a seta retorna?', '''Em F17, uma etiqueta é exibida e o contador avança antes de voltar à condição. O caminho de retorno representa outra avaliação, usando o estado atualizado. O losango não conserva para sempre a resposta da primeira passagem.

Antes de executar, identifique três partes: estado inicial, pergunta que permite continuar e alteração que aproxima a saída. Se a atualização for omitida ou seguir na direção errada, a repetição pode não terminar para certas entradas.'''),
('Zero voltas é uma execução válida', '''while testa antes do corpo. Com limite zero e contador inicial 1, a condição já começa falsa. Nenhuma etiqueta é exibida. Não acrescente uma primeira execução por intuição: siga o desenho e registre o resultado do primeiro teste.

Esse cenário ajuda a distinguir laços com teste anterior de outros modelos de repetição. Nosso fluxograma mostrará explicitamente por onde o percurso passa quando o corpo não executa. Use um teste vazio para conferir se a posição das setas corresponde ao algoritmo.'''),
('Progresso e significado da meta', '''Em F18, a meta é atingir ou ultrapassar o mínimo. A condição saldo < minimo e a reposição de duas unidades representam essa regra. Exigir igualdade poderia impedir o encerramento para alguns pares de valores.

Compare saldo inicial suficiente, uma entrega necessária e uma meta ultrapassada. Em cada caso, explique o número de voltas a partir dos estados, sem apenas decorar o resultado final. A avaliação do algoritmo inclui comportamento e condição de parada.''')],legacy=[('07_while',[1,2])],thinking='Identifique uma medida de progresso e um cenário em que o corpo não executa.')
add('10_repeticao_contada','Repetição contada: for e range',
'Construir percursos numéricos, compreender limite exclusivo e comparar formas de repetição.',[
('O mesmo problema com outra estrutura', '''F19 retoma as etiquetas de F17. Com for, o programa obtém valores de um percurso definido por range, em vez de escrever explicitamente a atualização de um contador no corpo. O laboratório mostra preparação do percurso, existência de próximo valor e atribuição ao nome da volta.

Essas etapas são uma explicação do mecanismo, não novas instruções obrigatórias no arquivo Python. Compare a saída dos dois algoritmos e justifique por que range(1, limite + 1) inclui a etiqueta final desejada.'''),
('Início, fim e direção precisam combinar', '''O fim de range é exclusivo. Com passo positivo, avançamos em direção a valores maiores; com passo negativo, a valores menores. Um percurso incompatível com a direção pode ser vazio. O passo zero é inválido.

F20 usa contagem regressiva até 1 e depois apresenta uma mensagem final. Com zero volumes, o percurso é vazio e apenas a mensagem final aparece. Marque no desenho a reunião entre terminar a repetição e continuar a execução do programa.'''),
('Somar dentro da repetição', '''Um acumulador começa antes do laço e recebe atualizações a cada volta. Um filtro pode decidir quais valores entram nele. Não inicialize o total dentro do corpo se a intenção é preservar o que foi somado nas voltas anteriores.

Neste capítulo teremos exemplos curtos de soma para compreender o efeito da repetição. O próximo organizará contadores, acumuladores e outras estruturas como padrões reutilizáveis de solução.''')],legacy=[('08_for_e_range',None)],thinking='Justifique os parâmetros de range e compare um percurso completo, um de uma volta e um vazio.')
add('11_padroes_de_repeticao','Padrões de repetição e processamento de lotes',
'Reconhecer contadores, acumuladores, sentinelas, médias e seleção de maior valor.',[
('Reconhecer uma estrutura para reutilizá-la', '''Muitos problemas percorrem dados, fazem uma pergunta e atualizam um resultado parcial. Contar ocorrências e somar quantidades têm desenhos parecidos, mas atualizações diferentes. Nomeie o papel de cada variável e a operação que a modifica.

Reutilizar um padrão não significa copiar nomes sem compreender o contrato. Um contador de itens e um acumulador de unidades podem ter valores diferentes após o mesmo lote. A tabela deve permitir explicar o que cada número representa.'''),
('Sentinela não é mais um item', '''F21 usa zero para encerrar. A leitura acontece antes do teste e volta a acontecer ao final do corpo. Como a soma e a contagem só ocorrem dentro do corpo autorizado, o zero não entra nos resultados.

Teste uma sequência com dois dados, outra com um e outra em que o primeiro valor é a sentinela. Calcular média exige contagem positiva; o caso vazio segue um caminho próprio, evitando uma divisão sem significado.'''),
('Guardar o melhor valor visto', '''F22 mantém um recorde e o compara com cada quantidade recebida. Se a nova for maior, substitui; se não, preserva. O algoritmo não precisa guardar todos os dados numa lista para responder à pergunta do maior.

O valor inicial escolhido depende do domínio. Zero funciona aqui porque as quantidades são não negativas e há pelo menos um lote. Se ampliar o domínio para números negativos, precisará rever essa escolha. Esse é um exemplo de como uma precondição participa do algoritmo.''')],legacy=[('07_while',[3,4,5,6])],thinking='Compare contagem e soma e explique por que o caso vazio exige um tratamento explícito.')
add('12_validacao_e_controle','Validação e controle do fluxo',
'Tratar dados recusados, conversões e novas tentativas sem confundir causas de falha.',[
('Da precondição à verificação', '''Antes, um exercício podia garantir que o texto representava um inteiro. Em F23, o programa assume a responsabilidade de verificar. Há duas perguntas: a conversão foi possível? O inteiro atende à faixa exigida? Texto malformado e zero não são a mesma causa de recusa.

O desenho identifica a falha de conversão com uma conexão ValueError, enquanto um losango verifica positividade depois da conversão. O estado só passa a válido no caminho aceito. Cada recusa retorna a uma nova leitura, não à repetição do mesmo dado incorreto.'''),
('Escolher uma ação e repetir o atendimento', '''F24 reúne um laço que mantém o menu e decisões que escolhem uma ação. Encerrar significa fazer a condição do laço deixar de permitir outra volta. Uma opção desconhecida informa erro e preserva o atendimento aberto.

Acompanhe a opção como texto e teste uma saída imediata. É fácil construir um menu que exige uma consulta antes de permitir sair por colocar a leitura ou a condição no lugar errado. O fluxograma torna essa diferença visível.'''),
('break e continue com percurso explícito', '''break encerra o laço mais próximo; continue passa à próxima volta desse laço. Use setas para mostrar o destino de cada um. Um continue colocado antes da única atualização de um while pode impedir progresso; um break numa repetição interna não encerra automaticamente a externa.

Compare versões com condição explícita e com interrupção. A melhor escolha para um exercício é a que permite explicar as regras e testar os caminhos com clareza. Não acrescente interrupções apenas para economizar uma linha de código.''')],legacy=[('10_validacao_e_controle_de_fluxo',None)],thinking='Separe erro de formato, violação da regra e escolha de encerrar; proponha um teste para cada caminho.')
add('13_funcoes_e_subprogramas','Funções e subprogramas',
'Separar chamada, parâmetros, estado local e retorno, distinguindo cálculo de apresentação.',[
('Dar nome a uma responsabilidade', '''F25 retoma o subtotal como uma função que recebe preço e quantidade e devolve um valor. A leitura e a impressão permanecem no programa que a chama. Assim podemos reutilizar o cálculo com dados diferentes sem repetir a fórmula nem simular teclado em cada teste.

No fluxograma principal, a chamada usa o símbolo de subprograma. Um desenho separado mostra parâmetros recebidos, expressão calculada e retorno. A chamada volta ao ponto de continuação; não representa terminar todo o programa.'''),
('Parâmetro recebe argumento naquele instante', '''Os nomes usados dentro da função pertencem ao contexto da chamada. O argumento fornece um valor ao parâmetro; o chamador pode ter nomes diferentes. Uma segunda chamada começa outra execução da função com seus próprios valores locais.

F26 devolve uma resposta booleana sem modificar o saldo. Use o retorno para responder à regra ou escolher um caminho no chamador. Não substitua return por print esperando que uma mensagem impressa se transforme automaticamente num valor utilizável.'''),
('Testar a função pelo contrato', '''Escreva quais argumentos aceita, o que devolve e quais efeitos produz. Para uma função de subtotal, compare valores conhecidos, incluindo preço zero. Para um predicado, teste quantidade positiva, zero e acima do saldo.

Os laboratórios mostram argumentos e retorno da chamada como uma colaboração. Trata-se de um passo conceitual de chamada; o desenho separado permite abrir seu cálculo. Os exemplos completos no pacote mostram a execução real em Python.''')],legacy=[('11_funcoes',None)],thinking='Mostre o que o chamador precisa saber e o que pode permanecer dentro da função.')
add('14_decomposicao_e_coordenacao','Decomposição de problemas e coordenação',
'Distribuir responsabilidades e acompanhar como os resultados passam entre funções.',[
('Voltar à decomposição da primeira aula', '''Na abertura, dividimos uma tarefa sem conhecer def. Agora podemos representar parte dessa divisão em funções. F27 separa subtotal, total com frete e mensagem. Cada parte recebe o que necessita e devolve um resultado usado pela seguinte.

O programa principal coordena. Uma função pequena não precisa saber como todas as outras funcionam. O desenho do conjunto deve mostrar tanto a ordem das chamadas quanto os dados enviados e devolvidos.'''),
('Reutilizar cálculo num lote', '''F28 aplica a mesma função a vários itens e acumula seus resultados. A repetição fica no coordenador; a função de subtotal continua resolvendo um item. Isso permite testar separadamente a multiplicação e o processamento do lote.

Compare um lote vazio, um de um item e outro de dois. O total começa em zero antes da repetição. Ao rastrear, mantenha valores do coordenador separados dos parâmetros locais da função, mesmo quando os nomes coincidirem.'''),
('Revisar o desenho por uma mudança de requisito', '''Imagine alterar a apresentação da mensagem sem mudar o cálculo. Se tudo estiver misturado, a edição exigirá localizar responsabilidades no mesmo bloco. Se os contratos estiverem claros, a parte correspondente pode mudar enquanto as demais mantêm seu comportamento.

Dividir em muitas funções não é um objetivo por si só. Pergunte se o nome ajuda a compreender a responsabilidade e se parâmetros e retorno tornam a colaboração explícita. Depois teste o conjunto para conferir se a divisão preservou a solução.''')],legacy=[('12_decomposicao_de_problemas',None)],thinking='Desenhe o fluxo de dados entre funções e indique qual parte mudaria para alterar somente a apresentação.')
add('15_construcao_de_algoritmos','Construção e investigação de algoritmos',
'Combinar padrões estudados para construir, justificar e verificar procedimentos numéricos.',[
('Construir a solução em vez de decorar o programa', '''F29 e F30 apresentam novos objetivos, mas usam operações e estruturas já conhecidas. Na soma de dígitos, resto e divisão inteira se repetem sobre um número que diminui. No MDC, substituições preservam uma pergunta enquanto simplificam os valores.

Comece com um exemplo pequeno no papel e procure o que se repete. Dê nomes ao estado necessário e escreva a condição de parada. O fluxograma registra essa descoberta; o código vem depois, como implementação do procedimento explicado.'''),
('Preservar o dado original quando ele ainda é necessário', '''Em F29, restante muda para permitir o processamento, enquanto codigo preserva a entrada que será exibida ao final. A escolha retoma F05: uma cópia de valor pode registrar um instante importante, sem acompanhar as alterações posteriores.

Confira o caso zero, um dígito e um número com zeros internos. Não transforme a soma de dígitos numa soma de caracteres: o contrato deste exercício pede operações numéricas. Uma solução alternativa pode ser discutida depois, explicitando a mudança de representação.'''),
('Uma justificativa para continuar e para terminar', '''Em cada volta, explique o que já foi processado e o que ainda falta. Para os dígitos, o restante perde uma casa decimal; para Euclides, o resto orienta a próxima dupla. Registre estados intermediários e confira a condição final.

Uma bateria de testes não substitui a explicação do procedimento, mas ajuda a investigar erros e limites. Compare casos comuns, iguais, mínimos e vazios quando o domínio permitir. Se um caso estiver fora do domínio, trate-o como extensão de requisito, não como teste obrigatório de uma regra que ainda não foi definida.''')],legacy=[('09_algoritmos_basicos',None)],thinking='Identifique o padrão reutilizado, uma propriedade preservada e uma medida de progresso.')
add('16_projeto_integrado_e_revisao','Projeto integrado e investigação de erros',
'Integrar o planejamento no papel, os fluxogramas, os testes de mesa e a implementação.',[
('Reunir o que foi construído', '''F31 conecta menu, repetição, regra de retirada e estado do estoque. F32 conecta lote, subtotal, frete e total. Os problemas retomam identificadores anteriores para que você localize quais ideias está reutilizando e quais regras foram acrescentadas.

Antes de implementar, desenhe o fluxo principal e separe os subprogramas. Faça uma tabela de cenários obrigatórios. Um projeto pronto precisa ser explicável por um percurso válido, um recusado, um vazio e um de fronteira, conforme seu contrato.'''),
('Comparar três representações da mesma solução', '''Escolha um cenário e percorra o fluxograma, o teste de mesa e o Python. A cada passo, indique a correspondência entre bloco, instrução e estado. Um erro pode estar no plano, na tradução para código ou na expectativa do teste.

Guarde a primeira versão do desenho e registre a revisão. Se a implementação acrescentou uma decisão importante que não estava no fluxo, atualize o fluxo e explique a necessidade. O objetivo final é manter as representações coerentes.'''),
('Avaliar o raciocínio e não apenas o resultado', '''Uma apresentação deve explicar dados, regras, decomposição, padrões reconhecidos e escolhas de representação. Mostre também um caso que revelou um erro e como localizou a primeira divergência. O desenvolvimento do raciocínio pode ser observado nessas justificativas.

Use o caderno de papel como portfólio do percurso. Revise uma solução antiga com os recursos atuais e compare. Uma função pode tornar reutilizável um cálculo que antes aparecia em sequência; uma validação pode transformar uma precondição inicial em comportamento implementado.'''),
('Extensões com limites declarados', '''Os projetos novos trabalham com dados escalares e lotes lidos em sequência, sem exigir listas ou dicionários. Essa escolha mantém o foco em ALP e prepara a transição para PED. Acrescentar armazenamento de vários produtos será uma próxima mudança de modelo.

Declare também o que o programa ainda não garante. Se uma entrada numérica tem formato válido por precondição, não anuncie tratamento de qualquer texto. Se quiser ampliar o domínio, revise os caminhos de erro, as mensagens e os testes antes de considerar a extensão concluída.''')],legacy=[('13_teste_de_mesa',None)],thinking='Apresente um caso que provocou revisão do algoritmo e justifique a mudança nas três representações.')

assert len(chapters)==16
legacy_map={'01_output':3,'02_input':4,'03_variaveis_e_tipos':4,'04_operadores':6,'05_if_elif_else':8,'06_match_case':8,'07_while':11,'08_for_e_range':10,'09_algoritmos_basicos':15,'10_validacao_e_controle_de_fluxo':12,'11_funcoes':13,'12_decomposicao_de_problemas':14,'13_teste_de_mesa':16}
