"""Leituras comentadas das seis execuções de cada caderno."""
notes = [
[
'A quantidade 3 é positiva e não excede o saldo 8. As verificações terminam antes da atribuição; só então o saldo passa a 5. A função não precisa imprimir para realizar a retirada.',
'O pedido excede o saldo 2. ValueError interrompe a função antes da escrita, o bloco except apresenta a mensagem e a leitura seguinte confirma que o saldo continua 2.',
'O saldo é suficiente inclusive no limite de igualdade. Retirar todo o saldo é permitido; zero é um saldo válido, embora uma retirada de quantidade zero seja recusada.',
'O assert confere o efeito da operação, não a presença de uma mensagem no terminal. Se o contrato deixar de permitir retirada total, esse caso revela a regressão.',
'outra_ficha e p são dois nomes para o mesmo dicionário. A operação recebida por um nome modifica o objeto que também é observado pelo outro.',
'Cada entrada é recusada antes da escrita. True precisa de atenção porque bool é subtipo de int em Python; o contrato usa type(...) is int para recusar esse caso.'
],
[
'A chamada à classe cria uma instância e __init__ guarda dois atributos nela. O nome Produto designa a classe; produto designa o objeto que pode ser consultado.',
'Cada chamada à classe cria uma instância. A atribuição a.estoque alcança somente o objeto apontado por a; o estoque de b continua 3.',
'Os argumentos coincidem, mas o construtor foi chamado duas vezes. is pergunta se os nomes apontam à mesma instância e, por isso, devolve False.',
'b = a não chama o construtor. Há uma só instância com duas referências; a alteração por b também é visível por a.',
'A atribuição a.categoria cria um atributo na instância a. A classe e b continuam oferecendo cosmético, enquanto a passa a oferecer cuidados.',
'A lista é criada dentro de __init__, uma por chamada. append modifica a lista do primeiro pedido; b.itens permanece vazia. O assert protege essa independência.'
],
[
'A consulta responde False porque 4 não atende a 5. A segunda linha é importante: mostra que responder à pergunta não consumiu nem repôs estoque.',
'repor recebe self como referência ao objeto e acrescenta 3 ao saldo 4. O efeito é observado depois da chamada, pela leitura de saldo.',
'O mesmo pedido de duas unidades tem respostas diferentes antes e depois da reposição. O código não mudou; o estado mudou entre as consultas.',
'Ao chamar o método pela classe, fornecemos explicitamente a instância. É uma forma de observar a ligação automática que a chamada e.repor normalmente faz.',
'Sem return explícito, o comando devolve None. Isso não desfaz o efeito: o objeto passa a guardar 5. Retorno e alteração são resultados diferentes da chamada.',
'vazia recebe a classe Posicao em cls e constrói essa classe com saldo zero. A validação estática não recebe objeto e recusa True pelo teste de tipo exato.'
],
[
'O nome é normalizado com strip e o saldo é validado antes de ser guardado. A instância entregue ao chamador já tem os campos esperados pelos métodos.',
'A chamada não devolve normalmente um produto pronto: a inicialização levanta ValueError. O tratamento apresenta uma causa de domínio, saldo negativo.',
'del a remove um nome. b mantém uma referência e permite consultar o mesmo objeto. A observação não depende de supor quando um finalizador será executado.',
'Dentro do with, o fluxo está aberto e contém texto. Fora do bloco, closed é True; o nome fluxo continua existindo, mas o recurso está fechado.',
'A exceção interrompe o bloco e a saída do gerenciador fecha o fluxo. O except externo trata o erro; o assert verifica o fechamento garantido pelo with.',
'A criação em __new__ ocorre antes de __init__. O terceiro print só acontece depois que a chamada à classe termina. Não é necessário repetir __new__ nas classes comuns.'
],
[
'Retirar exatamente quatro unidades é permitido. O saldo observado por consultar é zero; o método mantém a invariante de não negatividade.',
'A validação detecta quantidade acima do saldo antes da subtração. Depois da mensagem, consultar ainda devolve 4: a recusa preservou o estado.',
'True poderia passar por um teste genérico isinstance(..., int). A decisão de contrato deste estoque o recusa, mantendo o saldo original.',
'A leitura p.preco_centavos chama o getter e devolve o valor interno. A sintaxe parece uma leitura de atributo, mas a implementação permanece controlada.',
'A atribuição usa o setter, que valida o inteiro antes de substituir _preco_centavos. O novo preço 1990 é aceito e passa a ser observado pelo getter.',
'O setter recusa -1 e não executa a atribuição interna. O preço anterior 2490 permanece, evidenciando validação tanto na criação quanto em alterações.'
],
[
'A linha captura o preço de catálogo e multiplica pela quantidade. Produto fornece os dados; LinhaPedido é responsável pelo subtotal daquela inclusão.',
'Alterar o catálogo não reescreve preco_aplicado. A linha conserva a fotografia de 1000 centavos e, com quantidade 2, continua produzindo 2000.',
'A segunda linha nasce depois da mudança de preço e captura o novo valor. Linhas de momentos diferentes podem guardar preços diferentes para o mesmo produto.',
'Os itens são instâncias distintas, mas podem referir-se ao mesmo produto. O total soma os subtotais de quantidade 2 e quantidade 1, ambos ao preço de 1000.',
'is confirma a referência compartilhada ao produto. A quantidade e o preço capturado pertencem à linha; a referência não torna essas informações atributos do catálogo.',
'O teste registra a decisão de preservar o preço aplicado. Se subtotal passar a consultar o catálogo vivo, a asserção deixará de passar e mostrará a mudança de regra.'
],
[
'A dataclass gera igualdade por campos: os valores coincidem. As duas construções, entretanto, produzem instâncias distintas, por isso is devolve False.',
'Não houve segunda construção. As duas referências chegam à mesma instância, o que é uma pergunta diferente de comparar seus campos.',
'A representação gerada mostra o nome da classe e os campos, facilitando a inspeção. Ela não deve ser tratada automaticamente como documento JSON.',
'A igualdade gerada considera código e nome. Mesmo código com nomes diferentes não atende à equivalência escolhida por essa dataclass.',
'frozen impede a atribuição normal de um novo nome e levanta FrozenInstanceError. O campo permanece Creme; essa proteção não seria imutabilidade profunda de coleções internas.',
'Duas etiquetas imutáveis iguais podem localizar a mesma entrada no dicionário. A consulta usa hash e igualdade, sem exigir que a chave consultada seja a mesma instância.'
],
[
'A classe base fornece o prazo padrão de cinco dias. A consulta não depende de estado adicional e mantém uma interface pequena.',
'A subclasse sobrescreve prazo_dias. A mesma chamada passa a produzir dois dias, preservando tipo, unidade e significado esperados.',
'O laço faz a mesma pergunta a dois objetos e recebe respostas diferentes. Isso já permite observar substituição sem if para cada tipo.',
'super inicializa destino pelo caminho da base; a subclasse acrescenta prioridade. A instância final reúne ambos, sem duplicar a atribuição da base.',
'O teste aplica a mesma exigência às duas entregas: inteiro positivo. Ele ajuda a registrar o contrato que a especialização precisa preservar.',
'isinstance expressa a relação de tipo; prazo_dias mostra o comportamento especializado. A relação sintática não dispensaria testes do contrato.'
],
[
'Orcamento delega o frete e soma o retorno 500 ao subtotal 2000. Ele conhece a operação necessária, sem calcular a regra fixa por conta própria.',
'RetiradaNaLoja atende à mesma operação, mas devolve zero. O cliente não precisa de um desvio especial para retirada gratuita.',
'Cada colaborador é entregue ao mesmo cliente. A linha que chama total permanece igual, tornando visível a substituição por capacidade.',
'A nova classe fornece a operação esperada sem herdar de uma base comum. O orçamento continua usando seu contrato e produz 2200.',
'O mesmo teste confere retorno inteiro não negativo em cada implementação. Nome de método igual não garantiria, sozinho, unidade e significado compatíveis.',
'object() não oferece calcular_centavos. A falha aparece quando o cliente tenta usar a capacidade, mostrando o limite de um contrato informal sem verificação prévia.'
],
[
'FreteFixo implementa a operação marcada na base e pode ser instanciado. O retorno 500 ainda precisa respeitar o contrato semântico em centavos.',
'A base continua abstrata e a infraestrutura recusa sua instanciação. Não é necessário chamar calcular_centavos para descobrir a implementação ausente.',
'Herdar sem preencher a operação mantém a subclasse abstrata. A mensagem é controlada pelo except, sem depender do texto exato da exceção de cada versão de Python.',
'Promocional possui a capacidade descrita pelo Protocol, sem herdar dele. As anotações permitem análise estática, mas esta execução não realiza uma checagem estática automática.',
'FreteErrado implementa o método e pode ser criado, mas devolve -1. A expressão de contrato detecta a violação de domínio: forma e significado são verificações distintas.',
'A mesma conferência é aplicada a duas implementações concretas. A infraestrutura abstrata e os testes de valores se complementam.'
],
[
'O ponto de entrada constrói o frete e o entrega ao orçamento. A regra usa a capacidade recebida, sem precisar criar uma implementação concreta.',
'O objeto de teste devolve 123 e o orçamento deve produzir 2123. Isso testa a combinação sem arquivo, rede ou cálculo real de logística.',
'A implementação alternativa muda o resultado delegado para zero. O código da regra não precisa conhecer a classe Retirada para funcionar.',
'Protocol não executa validação de valor por si só. O cliente recusa a string antes de combinar unidades e devolve uma falha de contrato compreensível.',
'O espião registra uma chamada e devolve 50. O teste observa o resultado e a colaboração escolhida para estudo; não depende de infraestrutura externa.',
'unittest organiza preparação, chamada e asserções. TestResult permite verificar o sucesso de forma determinística, enquanto uma falha interromperia a asserção final.'
],
[
'O contexto combina subtotal com a resposta da estratégia parametrizada. O valor 500 é estado da estratégia; a regra de composição continua no orçamento.',
'Retirada representa uma alternativa válida que devolve zero. Isso evita um caso especial de ausência de estratégia no cliente.',
'Os três objetos são da mesma classe, com parâmetros diferentes. A variação de número não exige uma nova classe por tarifa.',
'A cotação recebe outra peça e passa a delegar para ela. O exemplo representa orçamento ainda recalculável, não uma alteração automática de pedido confirmado.',
'Uma função também pode cumprir o papel de estratégia quando o contrato é uma chamada sem estado próprio. O padrão organiza a variação, não exige uma quantidade mínima de classes.',
'Subtotal zero e retirada produzem total zero, um limite válido. Frete negativo é recusado na construção da estratégia, antes do cálculo.'
],
[
'A fábrica simples escolhe a implementação com base na opção. O cliente recebe um objeto e usa a operação, sem precisar conhecer os argumentos de construção.',
'A opção retirada produz outro tipo compatível e devolve zero. A decisão de criação fica na fábrica, não no código que pede o cálculo.',
'Uma opção desconhecida é recusada imediatamente. Retornar None faria o erro aparecer mais tarde, numa chamada distante da escolha inválida.',
'cotar é herdado do criador e chama o método criar_frete especializado. Esse ponto de extensão por subclasses caracteriza o Factory Method do exemplo.',
'A nova subclasse altera somente a criação e reutiliza cotar. Compare esse uso de herança com receber uma estratégia pronta por composição.',
'Duas chamadas à fábrica produzem duas instâncias. Resultados iguais não implicam uma política de instância única.'
],
[
'A retirada gera uma fotografia antes/depois e a entrega a ambos os callbacks. Cada lista guarda sua própria notificação; não houve duas retiradas.',
'A primeira notificação continua no histórico. Cancelar remove a inscrição para eventos futuros, por isso a segunda retirada muda saldo sem aumentar essa lista.',
'O contrato evita duplicar a mesma inscrição. Um evento provoca somente uma chamada ao callback, mesmo que assinar tenha sido chamado duas vezes.',
'A tela falha depois da atualização. A política adotada registra RuntimeError e continua até o histórico; o saldo 5 permanece e um observador recebe com sucesso.',
'Retirar 9 de 8 é recusado antes da mudança e antes da publicação. O assert confere simultaneamente saldo preservado e ausência de evento de sucesso.',
'Cada callback recebe uma cópia simples do registro. Como os campos são escalares, alterar o dicionário de um observador não adultera os dados do seguinte.'
],
[
'__new__ guarda a primeira instância e a devolve na chamada seguinte. is torna a unicidade observável neste processo e neste exemplo sem concorrência.',
'A segunda chamada volta a passar por __init__, mas a marca impede reinicializar o estado. O primeiro tema continua valendo para as duas referências.',
'A alteração é feita em um único objeto compartilhado. Não houve uma notificação ou cópia de tema entre a e b; ambos leem a mesma instância.',
'A classe comum permite dois objetos com temas independentes. Isso pode ser útil para isolar testes e manter configurações de lojas diferentes.',
'A montagem entrega o mesmo dicionário aos dois serviços. Compartilhar uma instância não exige que a classe proíba todas as outras instâncias.',
'A tentativa de inicializar de novo não apaga a mudança já realizada. O teste confere identidade e a política de inicialização, duas promessas distintas.'
],
[
'O adaptador transforma Produto em campos simples antes de json.dumps produzir texto. O texto representa os valores, não a identidade da instância Python.',
'json.loads produz um dicionário; do_registro chama o construtor e valida os campos. A entidade reconstruída nasce pelas mesmas regras da criada manualmente.',
'A sintaxe de um registro pode estar correta e seu preço ainda ser inválido. A falha vem da validação do domínio, não do decodificador JSON.',
'O arquivo fica em diretório temporário isolado, com UTF-8 e fechamento por with. Depois da leitura, a reconstrução volta a passar pelo adaptador e pelo domínio.',
'A falha acontece antes de existir um registro válido, pois as chaves e textos não estão escritos na sintaxe JSON exigida. É uma causa diferente de preço negativo.',
'Os campos atravessam a ida e volta; a identidade não. O teste confere ambos os valores e a existência de uma nova instância.'
],
[
'Todas as condições conhecidas são verificadas antes da mudança. A transferência retira três de uma posição e acrescenta três à outra, conservando a soma.',
'O saldo insuficiente provoca recusa antes de alterar qualquer posição. A conferência dos dois saldos é parte essencial do contrato de falha.',
'Transferir todo o saldo é permitido. A origem fica zerada, o destino recebe oito e a soma continua dez.',
'A mesma instância não pode representar os dois papéis nessa operação. A recusa evita uma transferência sem sentido e mantém o saldo 8.',
'A segunda transferência começa nos saldos produzidos pela primeira. O sentido é invertido e o total conservado continua dez.',
'Cada teste prepara suas próprias posições. Um verifica sucesso e o outro verifica exceção e preservação dos dois estados; o resultado não depende da ordem dos testes.'
]
]
