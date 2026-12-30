"""Conteúdo original de POO: modelos pequenos, cenários e tarefas específicas."""
topics=[]
def topic(slug,title,goal,sections,definition,runs,tasks,states,question,answer):
 topics.append(dict(slug=slug,title=title,goal=goal,sections=sections,definition=definition,runs=runs,tasks=tasks,states=states,question=question,answer=answer))
topic('01_do_registro_ao_objeto','Do registro ao objeto','Reconhecer estado, comportamento e responsabilidade antes de escrever classes.',[
('Uma situação que você já conhece','Em PED, um produto pode ser representado por um dicionário com nome e estoque. Funções recebem esse registro e realizam operações. Essa organização continua válida. POO oferece outra forma de reunir informações e operações relacionadas, e não uma obrigação de substituir qualquer dicionário por uma classe.\n\nImagine várias partes de um sistema alterando o estoque diretamente. Cada uma precisa lembrar as mesmas regras: uma retirada deve ser positiva e não pode ultrapassar o saldo. Quando essas regras ficam espalhadas, uma alteração pode esquecer uma verificação. A primeira pergunta de projeto é onde a responsabilidade pela regra deve ficar.'),
('Separar estado de comportamento','Estado é a informação que descreve a situação atual: por exemplo, o nome e a quantidade disponível. Comportamento é uma operação que usa ou transforma esse estado: retirar unidades, consultar disponibilidade ou calcular uma falta. No início, podemos identificar essas partes mesmo usando apenas funções e dicionários.\n\nUm objeto não é uma representação completa de uma empresa real. Ele é um modelo escolhido para resolver um problema. Para uma retirada didática, não precisamos inventar endereço, fornecedor ou histórico de vendas. Incluir só o necessário torna a regra mais fácil de entender e testar.'),
('Um contrato antes da sintaxe','Antes de definir uma classe, escreva o contrato da operação: quais entradas aceita, qual resultado produz e o que deve acontecer se não puder realizá-la. Uma operação recusada deve preservar o estoque. Valide antes de modificar.\n\nOs exemplos deste caderno são procedurais de propósito: mostram o ponto de partida conhecido de ALP e PED. Nos próximos cadernos, vamos reorganizar a mesma ideia com classes e métodos. A mudança importante será a atribuição de responsabilidade, não apenas o lugar dos parênteses.')],
'''def retirar(produto, quantidade):
    """Retira um inteiro positivo se houver saldo; falhas preservam o registro."""
    if type(quantidade) is not int or quantidade <= 0:
        raise ValueError("Quantidade deve ser um inteiro positivo")
    if quantidade > produto["estoque"]:
        raise ValueError("Saldo insuficiente")
    produto["estoque"] -= quantidade
''',[
('retirada_valida','produto = {"nome": "Shampoo", "estoque": 8}\nretirar(produto, 3)\nprint(produto["estoque"])','5'),
('retirada_recusada','produto = {"nome": "Batom", "estoque": 2}\ntry:\n    retirar(produto, 3)\nexcept ValueError as erro:\n    print(erro)\nprint(produto["estoque"])','Saldo insuficiente\n2'),
('retirar_todo_saldo','produto = {"nome": "Creme", "estoque": 4}\nretirar(produto, 4)\nprint(produto["estoque"])','0')],
[('Identificar responsabilidades','Descreva estado, operação e regra de uma posição de estoque com saldo 6. Não crie classes ainda.','Estado inclui saldo; retirar 2 deixa 4; retirar 7 deve preservar 6.'),('Implementar reposição','Escreva repor(produto, quantidade), aceitando apenas inteiro positivo.','Saldo 2 mais 3 vira 5; quantidade 0 é recusada sem alterar o saldo.'),('Preservar o estado','Implemente retirada que recusa valores não inteiros, zero, negativos e valores acima do saldo.','Com saldo 4, retirar 4 deixa 0; retirar 5 mantém 4 e informa falha.')],
['Produto: estoque 8.','Pedido de retirada: 3; quantidade válida e saldo suficiente.','A regra autoriza a alteração.','Estoque final: 5.'], 'Uma retirada recusada deve diminuir o estoque?', 'Não. A validação acontece antes da alteração; o estado anterior deve ser preservado.')
topic('02_classes_e_instancias','Classes e instâncias','Criar objetos a partir de uma definição comum e distinguir classe de instância.',[
('Uma descrição e dois objetos','Uma classe descreve como criar objetos de um determinado tipo e quais operações estarão disponíveis. Uma instância é um desses objetos concretos em execução. Produto é a classe; o shampoo e o batom podem ser duas instâncias. A classe não é o estoque inteiro da loja nem um produto único.\n\nUma analogia útil é uma ficha com campos definidos e várias fichas preenchidas. A analogia ajuda a distinguir definição e ocorrência, mas objetos também podem oferecer comportamento. Não reduza POO a formulários com dados.'),
('Construir um estado inicial','Ao chamar Produto(...), criamos uma instância. O método __init__ inicializa essa instância com os argumentos recebidos. Tecnicamente, __init__ não é o responsável isolado por criar o objeto; nesta etapa, basta entender seu papel de preparar o estado inicial.\n\nO parâmetro self identifica a instância que está sendo inicializada. A atribuição self.nome = nome guarda no objeto o valor recebido no parâmetro. Os dois nomes parecem iguais, mas um é atributo do objeto e o outro é variável local da chamada.'),
('Objetos diferentes podem ter estados diferentes','Ao criar duas instâncias, cada uma recebe seus próprios atributos de instância. Alterar o estoque do shampoo não deve alterar automaticamente o estoque do batom. Observe os valores em ambos os objetos antes e depois de uma alteração.\n\nNeste caderno usamos atributos públicos para tornar o mecanismo visível. Ainda não protegemos regras de retirada. A validação será acrescentada progressivamente, depois de distinguirmos criação, estado e chamada de métodos.')],
'''class Produto:
    """Representa nome e estoque didáticos de um produto."""

    def __init__(self, nome, estoque):
        """Inicializa o estado desta instância."""
        self.nome = nome
        self.estoque = estoque
''',[
('primeiro_objeto','produto = Produto("Shampoo", 8)\nprint(produto.nome, produto.estoque)','Shampoo 8'),
('duas_instancias','a = Produto("Shampoo", 8)\nb = Produto("Batom", 3)\na.estoque = 5\nprint(a.estoque, b.estoque)','5 3'),
('mesmos_valores_objetos_distintos','a = Produto("Creme", 2)\nb = Produto("Creme", 2)\nprint(a is b)','False')],
[('Criar Cliente','Defina Cliente com nome e cidade. Crie Ana de Contagem e Bia de Betim.','Os objetos guardam nomes e cidades independentes.'),('Criar Unidade','Defina Unidade com codigo e nome; crie duas instâncias e consulte os atributos.','Código 1 e código 2 permanecem em objetos distintos.'),('Comparar instâncias','Crie dois produtos com os mesmos dados. Explique por que is devolve False.','Igualdade dos dados não significa identidade do objeto.')],
['Produto define os atributos que serão inicializados.','Produto("Shampoo", 8) cria uma instância.','Produto("Batom", 3) cria outra instância.','Alterar o primeiro estoque não altera o segundo.'], 'Duas instâncias da mesma classe precisam ter o mesmo estado?', 'Não. Elas compartilham a definição da classe, mas podem guardar valores diferentes.')
topic('03_metodos_e_self','Métodos e self','Associar operações ao objeto e distinguir retorno de alteração de estado.',[
('Chamar uma operação pelo objeto','Um método é uma função definida na classe e usada no contexto de uma instância. Em produto.repor(3), o produto antes do ponto determina sobre qual objeto a operação atua. Python fornece essa instância ao parâmetro self. O argumento explícito 3 corresponde à quantidade.\n\nLeia a chamada como uma frase: este produto recebe uma reposição de três unidades. A frase ajuda a encontrar a responsabilidade, mas não substitui o contrato numérico da operação.'),
('Consulta e comando têm efeitos diferentes','Um método de consulta pode devolver uma informação sem modificar o objeto. Um comando pode alterar o estado. Separar esses papéis ajuda quem utiliza a classe a prever o efeito de uma chamada. No exemplo, disponivel consulta; repor modifica.\n\nNão confunda print com return. Se o método apenas imprime, o chamador não recebe automaticamente o valor para outra expressão. Um retorno booleano pode ser usado em if, enquanto uma mensagem impressa é destinada à pessoa que observa o terminal.'),
('A ordem das chamadas importa','O resultado de uma consulta depende do estado naquele momento. Consultar disponibilidade antes e depois de uma reposição pode produzir respostas diferentes. Por isso, acompanhe uma sequência de chamadas, não apenas métodos isolados.\n\nOs exemplos aceitam os valores didáticos informados. A validação do estado inicial aparece no caderno 04; a preservação das regras após as alterações é desenvolvida no caderno 05. Veremos que colocar uma operação dentro de uma classe não a torna correta ou segura automaticamente.')],
'''class Estoque:
    """Agrupa um saldo e operações didáticas; use quantidades positivas."""

    def __init__(self, saldo):
        """Recebe o saldo inicial não negativo."""
        self.saldo = saldo

    def repor(self, quantidade):
        """Acrescenta a quantidade positiva ao saldo."""
        self.saldo += quantidade

    def disponivel(self, quantidade):
        """Consulta se há saldo, sem modificar o objeto."""
        return self.saldo >= quantidade
''',[
('consulta','estoque = Estoque(4)\nprint(estoque.disponivel(5))\nprint(estoque.saldo)','False\n4'),
('comando','estoque = Estoque(4)\nestoque.repor(3)\nprint(estoque.saldo)','7'),
('sequencia','estoque = Estoque(1)\nprint(estoque.disponivel(2))\nestoque.repor(1)\nprint(estoque.disponivel(2))','False\nTrue')],
[('Consulta de falta','Acrescente falta(minimo), retornando quanto falta para atingir o mínimo, sem alterar o saldo.','Saldo 3 e mínimo 8 retornam 5; saldo 9 e mínimo 8 retornam 0.'),('Retorno utilizável','Crie um método que retorna o dobro do saldo. Use o retorno em uma soma fora da classe.','Saldo 4 retorna 8; chamador soma 2 e obtém 10.'),('Chamadas consecutivas','Parta de saldo 2, reponha 3 e depois 4, consultando entre chamadas.','Saldos sucessivos 2, 5 e 9.')],
['Saldo inicial: 1.','disponivel(2) retorna False e mantém saldo 1.','repor(1) altera saldo para 2.','disponivel(2) retorna True.'], 'Um método que consulta disponibilidade precisa alterar o saldo?', 'Não. Uma consulta pode retornar uma resposta sem modificar o estado.')
topic('04_invariantes','Invariantes e validação','Manter regras verdadeiras durante toda a vida de um objeto.',[
('Uma regra que deve continuar verdadeira','Uma invariante é uma propriedade que deve valer nos estados observáveis válidos do objeto. Para o estoque, vamos exigir saldo inteiro não negativo. Essa exigência começa na inicialização e continua após cada operação pública. Não adianta validar retiradas se o objeto já pode nascer com saldo negativo.\n\nEscreva as regras antes do código. Aqui, reposições e retiradas recebem inteiros positivos; retiradas não podem exceder o saldo. O zero é um saldo permitido, mas não é uma quantidade de movimentação permitida.'),
('Falhar antes de modificar','Quando uma entrada viola o contrato, levantamos ValueError. Quem chama o método pode tratar a falha. As verificações ocorrem antes da atribuição que altera o saldo, para que a operação recusada não deixe uma mudança parcial.\n\nA escolha de type(valor) is int neste exemplo é intencional: bool é uma subclasse de int em Python, mas True não será aceito como uma unidade de reposição. Isso é uma decisão de domínio didática, declarada no contrato.'),
('Encapsular não é apenas esconder','O atributo _saldo tem um sublinhado para indicar uso interno por convenção. Isso não é uma barreira de segurança: Python ainda permite acesso direto. O objetivo é oferecer uma interface que concentre as alterações válidas e orientar o uso correto da classe.\n\nAo testar, confira o retorno ou a exceção e também o estado posterior. Uma mensagem de erro não prova, sozinha, que o objeto permaneceu consistente. Teste zero, valores negativos, retirada total e retirada acima do saldo.')],
'''class Estoque:
    """Mantém saldo inteiro não negativo por meio da interface pública."""

    def __init__(self, saldo):
        """Recusa estados iniciais inválidos."""
        if type(saldo) is not int or saldo < 0:
            raise ValueError("Saldo inválido")
        self._saldo = saldo

    def consultar(self):
        """Devolve o saldo sem alterá-lo."""
        return self._saldo

    def retirar(self, quantidade):
        """Recusa entradas inválidas antes de qualquer alteração."""
        if type(quantidade) is not int or quantidade <= 0:
            raise ValueError("Quantidade inválida")
        if quantidade > self._saldo:
            raise ValueError("Saldo insuficiente")
        self._saldo -= quantidade
''',[
('retirada_total','e = Estoque(4)\ne.retirar(4)\nprint(e.consultar())','0'),
('falha_preserva','e = Estoque(4)\ntry:\n    e.retirar(5)\nexcept ValueError as erro:\n    print(erro)\nprint(e.consultar())','Saldo insuficiente\n4'),
('booleano_recusado','e = Estoque(4)\ntry:\n    e.retirar(True)\nexcept ValueError as erro:\n    print(erro)\nprint(e.consultar())','Quantidade inválida\n4')],
[('Implementar reposição segura','Acrescente repor, usando as mesmas regras de quantidade inteira positiva.','Saldo 2 mais 3 vira 5; repor 0, -1 ou True é recusado.'),('Validar a criação','Teste a construção com 0, -1, 2.5 e True.','0 é aceito; os demais são recusados.'),('Conferir uma falha','Retire 3 de saldo 5 e tente retirar mais 4.','Após a primeira operação o saldo é 2; a segunda falha e mantém 2.')],
['Saldo inicial válido: 4.','Solicitação de 5 unidades.','A condição quantidade > saldo é verdadeira.','ValueError ocorre antes da alteração: saldo continua 4.'], 'Validar apenas na criação garante a regra para sempre?', 'Não. Cada operação que altera o estado também precisa preservar a invariante.')
topic('05_propriedades','Propriedades e interfaces','Expor atributos de forma controlada, sem prometer privacidade absoluta.',[
('Uma leitura simples com uma regra por trás','Uma propriedade permite oferecer uma sintaxe de atributo enquanto a classe controla sua leitura ou escrita. Em produto.preco_centavos, o chamador vê uma informação; a implementação pode executar um método getter. Isso permite manter uma interface simples sem espalhar conhecimento sobre o atributo interno.\n\nUse propriedades quando elas fazem sentido para o contrato. Não é necessário criar getters e setters para todo campo por hábito. Uma propriedade somente de leitura pode ser a escolha certa quando alterações devem ocorrer por operações específicas.'),
('Validar também as alterações posteriores','Se um preço pode mudar, o setter deve validar a nova entrada. É comum fazer __init__ usar esse mesmo caminho de validação, para não duplicar a regra. O exemplo guarda centavos inteiros: 2490 representa R$ 24,90. Isso evita depender de aproximações de float para o valor armazenado.\n\nO sublinhado em _preco_centavos continua sendo uma convenção de uso interno. A propriedade orienta a interface pública; não impede uma pessoa de alterar deliberadamente atributos internos.'),
('Unidades fazem parte do contrato','Um número sozinho não explica se representa reais ou centavos. Deixe a unidade no nome e na documentação. Ao ler dados externos, a conversão deve ocorrer em um ponto explícito, não silenciosamente em várias classes.\n\nOs dados deste caderno são pequenos e sintéticos. Não estamos convertendo automaticamente os preços da base de PED. Quando houver integração com arquivos, o adaptador deverá declarar e validar o formato recebido.')],
'''class Produto:
    """Guarda preço em centavos inteiros não negativos."""

    def __init__(self, preco_centavos):
        """Usa a propriedade para validar o estado inicial."""
        self.preco_centavos = preco_centavos

    @property
    def preco_centavos(self):
        """Devolve o preço armazenado."""
        return self._preco_centavos

    @preco_centavos.setter
    def preco_centavos(self, valor):
        """Valida antes de substituir o preço."""
        if type(valor) is not int or valor < 0:
            raise ValueError("Preço inválido")
        self._preco_centavos = valor
''',[
('consultar_preco','p = Produto(2490)\nprint(p.preco_centavos)','2490'),
('alterar_preco','p = Produto(2490)\np.preco_centavos = 1990\nprint(p.preco_centavos)','1990'),
('recusar_preco','p = Produto(2490)\ntry:\n    p.preco_centavos = -1\nexcept ValueError as erro:\n    print(erro)\nprint(p.preco_centavos)','Preço inválido\n2490')],
[('Propriedade somente leitura','Crie uma classe com codigo consultável por property, sem setter.','Leitura retorna o código; tentativa de atribuir pela propriedade gera AttributeError.'),('Preço zero','Confira que o contrato aceita preço zero e recusa float e bool.','0 aceito; 2.5 e True recusados.'),('Formatação','Adicione uma consulta que formata centavos em reais usando quociente e resto inteiros.','2490 produz R$ 24,90; 5 produz R$ 0,05.')],
['Produto criado com 2490 centavos.','Setter recebe -1.','Validação recusa o novo preço.','Preço armazenado continua 2490.'], 'Uma property torna o atributo interno impossível de acessar?', 'Não. Ela define uma interface controlada; o sublinhado é uma convenção, não uma barreira de segurança.')
topic('06_composicao','Composição de objetos','Construir uma colaboração entre objetos sem recorrer imediatamente à herança.',[
('Um objeto pode usar outro','Uma linha de pedido contém informações sobre um produto e uma quantidade. Ela pode referenciar um objeto Produto em vez de repetir seus campos. Chamamos essa relação de composição no desenho do modelo: uma parte colabora com outra para realizar uma tarefa.\n\nAntes de pensar em herança, pergunte se a relação significa “é um tipo de” ou “tem/usa um”. Uma linha de pedido não é um produto; ela usa um produto. Forçar essa relação como herança faria o modelo expressar algo diferente do problema.'),
('Decidir quando um valor deve ser copiado','Se a linha consulta o preço atual do produto toda vez que calcula o total, uma alteração no catálogo pode mudar um pedido já registrado. Talvez isso seja desejado em uma simulação de orçamento, mas não em uma venda confirmada. A decisão precisa ser explícita.\n\nNeste exemplo, a linha guarda uma fotografia do preço no momento de sua criação. O nome continua vindo da referência ao produto, mas o preço utilizado no subtotal é o valor capturado. Essas escolhas mostram que modelar relações exige pensar no tempo, e não apenas nos tipos.'),
('Responsabilidades pequenas se conectam','Produto representa dados de catálogo; LinhaPedido conhece quantidade e preço aplicado. A linha calcula seu subtotal sem precisar perguntar detalhes ao usuário nem gravar arquivos. Essa separação facilita a conferência.\n\nO exemplo pressupõe um objeto Produto válido. As validações se concentram na quantidade e no preço do produto. Conforme o sistema crescer, mantenha explícito o contrato de cada colaboração e evite uma classe que realize todas as tarefas da aplicação.')],
'''class Produto:
    """Representa um preço de catálogo didático."""

    def __init__(self, nome, preco_centavos):
        """Recebe nome e preço inteiro não negativo."""
        if type(preco_centavos) is not int or preco_centavos < 0:
            raise ValueError("Preço inválido")
        self.nome = nome
        self.preco_centavos = preco_centavos


class LinhaPedido:
    """Usa um produto e preserva o preço aplicado na criação."""

    def __init__(self, produto, quantidade):
        """Recebe produto válido e quantidade inteira positiva."""
        if type(quantidade) is not int or quantidade <= 0:
            raise ValueError("Quantidade inválida")
        self.produto = produto
        self.quantidade = quantidade
        self.preco_aplicado = produto.preco_centavos

    def subtotal(self):
        """Calcula usando a fotografia do preço."""
        return self.quantidade * self.preco_aplicado
''',[
('subtotal','p = Produto("Shampoo", 1000)\nlinha = LinhaPedido(p, 3)\nprint(linha.subtotal())','3000'),
('preco_preservado','p = Produto("Shampoo", 1000)\nlinha = LinhaPedido(p, 2)\np.preco_centavos = 1500\nprint(linha.subtotal())','2000'),
('novas_linhas','p = Produto("Shampoo", 1000)\na = LinhaPedido(p, 1)\np.preco_centavos = 1500\nb = LinhaPedido(p, 1)\nprint(a.subtotal(), b.subtotal())','1000 1500')],
[('Pedido com linhas','Crie Pedido que contém uma lista própria de linhas e calcula o total dos subtotais.','Linhas de 2000 e 1500 totalizam 3500; pedido vazio totaliza 0.'),('Duas instâncias independentes','Crie dois pedidos e acrescente uma linha somente ao primeiro.','O segundo permanece vazio; evite uma lista mutável compartilhada na classe.'),('Preço de orçamento','Implemente uma variante que consulta o preço atual e explique a diferença para uma fotografia.','Preço 1000 depois 1500, quantidade 2: orçamento muda de 2000 para 3000.')],
['Produto custa 1000 centavos.','Linha de quantidade 2 captura preço 1000.','Catálogo passa a 1500.','Subtotal da linha permanece 2000.'], 'Uma linha de pedido é uma subclasse natural de Produto?', 'Não. Ela usa um produto e uma quantidade; a relação é de colaboração, não de substituição.')
topic('07_heranca','Herança e especialização','Usar herança quando existe uma relação coerente de substituição.',[
('Uma especialização preserva um contrato','Herança permite definir uma classe a partir de outra e especializar comportamentos. Uma EntregaExpressa pode ser tratada como uma entrega se respeitar o contrato esperado para esse papel. Reutilizar algumas linhas não basta para justificar a relação: é preciso que o subtipo faça sentido nos lugares em que o tipo base é usado.\n\nO exemplo calcula um prazo didático. A classe base representa uma entrega com prazo padrão; a expressa mantém a mesma operação, mas fornece outro resultado. Não estamos implementando cálculo real de logística.'),
('Sobrescrever não é mudar arbitrariamente a interface','Ao sobrescrever prazo_dias, mantemos uma chamada sem argumentos explícitos e um resultado inteiro positivo. Se a classe derivada passasse a exigir um argumento extra ou devolvesse um texto incompatível, o código cliente poderia deixar de funcionar.\n\nEssa observação aproxima a ideia de substituição: um cliente que usa o contrato de entrega deve continuar entendendo o resultado. Herança cria uma promessa sobre comportamento, não apenas uma conexão sintática entre nomes de classes.'),
('super e composição têm papéis distintos','super permite aproveitar uma implementação da hierarquia, inclusive sua inicialização, quando isso é adequado. Ele não é uma obrigação em todo método sobrescrito. Quando um objeto apenas utiliza um serviço de outro tipo, composição costuma representar melhor a relação.\n\nComece com hierarquias pequenas. Classes muito profundas exigem procurar regras em muitos lugares. No estudo inicial, prefira uma base e uma especialização com um motivo claro, testes simples e contratos documentados.')],
'''class Entrega:
    """Fornece um prazo didático em dias inteiros positivos."""

    def prazo_dias(self):
        """Retorna o prazo padrão."""
        return 5


class EntregaExpressa(Entrega):
    """Especializa a entrega mantendo o contrato de consulta."""

    def prazo_dias(self):
        """Retorna um prazo menor neste cenário didático."""
        return 2
''',[
('prazo_padrao','print(Entrega().prazo_dias())','5'),
('prazo_especializado','print(EntregaExpressa().prazo_dias())','2'),
('mesma_interface','for entrega in [Entrega(), EntregaExpressa()]:\n    print(entrega.prazo_dias())','5\n2')],
[('Outra especialização','Crie EntregaAgendada com prazo 7, preservando a mesma interface.','prazo_dias retorna inteiro 7.'),('Cliente genérico','Escreva apresentar_prazo(entrega), sem testar o tipo concreto.','Funciona para Entrega, Expressa e Agendada.'),('Contrato quebrado','Explique o problema de uma subclasse cujo prazo_dias exige um novo argumento obrigatório.','Uma chamada entrega.prazo_dias() deixaria de funcionar.')],
['O cliente solicita prazo_dias().','Na entrega padrão, a resposta é 5.','Na entrega expressa, a resposta é 2.','A forma da chamada permanece a mesma.'], 'Reaproveitar código é motivo suficiente para criar herança?', 'Não. A relação também precisa preservar o significado e o contrato esperado pelos clientes.')
topic('08_polimorfismo','Polimorfismo e estratégias','Trocar um comportamento mantendo a forma de uso pelo cliente.',[
('Uma pergunta, respostas implementadas de formas diferentes','Um orçamento pode calcular frete por uma regra fixa ou oferecer retirada gratuita. Em vez de colocar todas as alternativas dentro do orçamento, podemos fornecer um objeto responsável por calcular o frete. O orçamento usa a mesma operação, sem conhecer a fórmula concreta.\n\nIsso é uma forma de polimorfismo: objetos diferentes atendem a uma interface esperada. Em Python, eles não precisam obrigatoriamente herdar da mesma classe para esse exemplo funcionar. O importante é oferecer calcular_centavos com o contrato combinado.'),
('O contrato inclui tipo e unidade','Se uma estratégia retorna reais e outra centavos, o nome comum do método não basta para tornar a colaboração correta. Aqui todas retornam um inteiro não negativo em centavos. O orçamento soma valores compatíveis.\n\nO exemplo usa estratégias simples para deixar a troca visível. Em um projeto maior, testes e eventualmente abstrações formais podem ajudar a documentar a interface. Não introduza uma hierarquia apenas para dar um nome sofisticado a duas funções; use a solução que deixa a responsabilidade clara.'),
('Injetar a colaboração facilita testar','Receber a estratégia no construtor permite escolher o comportamento de fora. O orçamento não precisa criar uma implementação específica nem consultar uma configuração global. Um teste pode fornecer uma estratégia de valor conhecido e conferir a soma.\n\nEsse desenho favorece a inversão de dependências no sentido prático: o cliente depende de uma capacidade esperada, não de detalhes de uma implementação fixa. A flexibilidade vale quando há uma variação real a representar, não como exigência para todo programa pequeno.')],
'''class FreteFixo:
    """Calcula um frete fixo didático em centavos."""

    def calcular_centavos(self):
        """Retorna 500 centavos."""
        return 500


class RetiradaNaLoja:
    """Atende ao mesmo contrato sem custo de frete."""

    def calcular_centavos(self):
        """Retorna zero centavos."""
        return 0


class Orcamento:
    """Recebe uma estratégia de frete em vez de escolher seu tipo."""

    def __init__(self, subtotal, frete):
        """Recebe subtotal válido em centavos e estratégia compatível."""
        self.subtotal = subtotal
        self.frete = frete

    def total(self):
        """Soma subtotal e frete na mesma unidade."""
        return self.subtotal + self.frete.calcular_centavos()
''',[
('frete_fixo','print(Orcamento(2000, FreteFixo()).total())','2500'),
('retirada','print(Orcamento(2000, RetiradaNaLoja()).total())','2000'),
('cliente_inalterado','for frete in [FreteFixo(), RetiradaNaLoja()]:\n    print(Orcamento(1000, frete).total())','1500\n1000')],
[('Nova estratégia','Crie FreteExpresso com calcular_centavos retornando 900.','Subtotal 2000 resulta em total 2900, sem alterar Orcamento.'),('Estratégia de teste','Forneça uma estratégia que sempre retorna 123 para conferir a colaboração.','Subtotal 1000 resulta em 1123.'),('Unidade incompatível','Explique por que retornar 5.0 reais em vez de 500 centavos quebra o contrato.','A soma teria unidade e tipo incompatíveis com o domínio declarado.')],
['Orçamento recebe subtotal 2000 e uma estratégia.','FreteFixo responde 500: total 2500.','RetiradaNaLoja responde 0: total 2000.','O cálculo do orçamento não consulta o tipo concreto.'], 'É necessário testar isinstance para cada estratégia no cliente?', 'Não. O cliente pode usar a operação contratada; testes de tipo para cada variante eliminariam parte dessa flexibilidade.')
topic('09_identidade_e_representacao','Identidade, representação e dados','Distinguir ser o mesmo objeto de possuir os mesmos valores.',[
('is pergunta sobre identidade','Duas variáveis podem apontar para o mesmo objeto. Nesse caso, is retorna verdadeiro. Duas construções independentes podem guardar os mesmos valores e ainda serem objetos diferentes. Essa distinção reaparece quando coleções guardam referências, quando compartilhamos um produto e quando fazemos cópias.\n\nIgualdade com == depende do comportamento definido para o tipo. Em classes comuns sem personalização, não presuma que todos os atributos serão comparados automaticamente. É preciso conhecer o contrato da classe.'),
('dataclass reduz repetição em modelos de dados','dataclass pode gerar inicialização, representação e igualdade a partir dos campos declarados. Isso é útil para objetos cujo papel principal é representar valores. A anotação de tipo documenta a intenção, mas não valida automaticamente cada argumento em execução.\n\nO exemplo utiliza frozen=True para impedir atribuições normais posteriores aos campos. Isso não significa imutabilidade profunda de qualquer objeto interno. Aqui os campos são inteiros e string, o que mantém o modelo simples.'),
('Escolher o significado da igualdade','Uma etiqueta pode ser considerada igual a outra quando código e nome são iguais. Uma entidade de negócio pode precisar de outra regra, baseada em identidade persistente. Não aplique igualdade por todos os campos sem pensar no problema.\n\nUse uma representação legível para depurar, mas não trate repr como formato de armazenamento durável. No caderno 16, converteremos explicitamente entre o domínio e um documento JSON com campos definidos.')],
'''from dataclasses import dataclass


@dataclass(frozen=True)
class Etiqueta:
    """Valor composto por código e nome; tipos anotados não validam entradas."""
    codigo: int
    nome: str
''',[
('igualdade','a = Etiqueta(1, "Shampoo")\nb = Etiqueta(1, "Shampoo")\nprint(a == b)\nprint(a is b)','True\nFalse'),
('alias','a = Etiqueta(1, "Shampoo")\nb = a\nprint(a is b)','True'),
('representacao','print(Etiqueta(2, "Batom"))',"Etiqueta(codigo=2, nome='Batom')")],
[('Comparar dados','Crie duas etiquetas de mesmo código e nomes diferentes.','A igualdade gerada considera ambos os campos e retorna False.'),('Imutabilidade declarada','Tente alterar o nome de uma etiqueta frozen e trate FrozenInstanceError.','A atribuição normal é recusada; o nome original permanece.'),('Anotação e validação','Mostre que uma anotação int, sozinha, não rejeita uma string no construtor. Proponha uma validação explícita.','A anotação documenta; validação precisa de código ou ferramenta própria.')],
['Duas etiquetas são criadas separadamente.','Os campos têm valores iguais.','a == b é True pela igualdade gerada.','a is b é False: não é a mesma instância.'], 'Anotar um campo como int valida automaticamente seu valor em execução?', 'Não. A anotação é informação de tipo; o contrato pode exigir validação explícita.')
topic('10_objetos_e_json','Objetos, arquivos e JSON','Separar o modelo de objetos do formato utilizado para trocar dados.',[
('JSON não guarda uma instância Python diretamente','JSON representa números, textos, booleanos, null, listas e objetos de chave textual. Uma instância de Produto não é automaticamente convertida por json.dumps. Defina uma representação de dados e converta explicitamente.\n\nUm adaptador sabe transformar o objeto em campos simples e reconstruí-lo. O domínio continua responsável por aceitar apenas estados válidos. Não copie o dicionário externo diretamente para __dict__ como se qualquer campo recebido fosse confiável.'),
('Reconstruir passa pelas regras da classe','Um documento pode estar sintaticamente correto e ainda conter um preço negativo ou um nome vazio. A leitura JSON responde se o texto pode ser interpretado; a construção do objeto verifica regras do domínio. Campos ausentes também precisam de um tratamento definido.\n\nNos exemplos, validamos o tipo do registro, exigimos campos nome e preco_centavos e usamos o construtor para validar os valores. Campos adicionais não são usados pelo adaptador. Em aplicações maiores, a decisão de aceitar ou rejeitar campos extras deve ser documentada.'),
('Arquivo é uma fronteira separada','Para gravar em disco, use um caminho de saída explícito e não substitua a base original durante uma experiência. Primeiro teste a conversão em memória. Depois conecte leitura e escrita com encoding UTF-8 e tratamento apropriado de falhas.\n\nOs primeiros exemplos trabalham com texto JSON em memória. O exemplo de leitura e gravação cria um arquivo em diretório temporário isolado, sem exigir uma base externa. Os exercícios de arquivo pedem um destino de saída próprio. Isso mantém separados o comportamento de Produto e os detalhes de persistência.')],
'''import json


class Produto:
    """Representa um nome válido e preço em centavos."""

    def __init__(self, nome, preco_centavos):
        """Valida o estado reconstruído ou criado manualmente."""
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("Nome inválido")
        if type(preco_centavos) is not int or preco_centavos < 0:
            raise ValueError("Preço inválido")
        self.nome = nome
        self.preco_centavos = preco_centavos


def para_registro(produto):
    """Converte o domínio para campos simples de JSON."""
    return {"nome": produto.nome, "preco_centavos": produto.preco_centavos}


def do_registro(registro):
    """Exige campos mínimos; valores passam pelo construtor."""
    if not isinstance(registro, dict) or not {"nome", "preco_centavos"} <= registro.keys():
        raise ValueError("Registro incompleto")
    return Produto(registro["nome"], registro["preco_centavos"])
''',[
('serializar','p = Produto("Creme", 1200)\nprint(json.dumps(para_registro(p), ensure_ascii=False))','{"nome": "Creme", "preco_centavos": 1200}'),
('reconstruir','texto = \'{"nome": "Batom", "preco_centavos": 800}\'\np = do_registro(json.loads(texto))\nprint(p.nome, p.preco_centavos)','Batom 800'),
('recusar_documento','try:\n    do_registro({"nome": "Batom", "preco_centavos": -1})\nexcept ValueError as erro:\n    print(erro)','Preço inválido')],
[('Ida e volta','Converta um produto para JSON e reconstrua outra instância. Compare os campos e a identidade.','Campos preservados; identidade diferente.'),('Documento incompleto','Trate uma entrada sem preco_centavos e outra que seja lista em vez de dicionário.','Ambas geram falha de registro incompleto.'),('Gravar uma cópia','Grave o registro em saidas/produto.json com UTF-8, criando a pasta de saída. Leia e reconstrua.','O registro recuperado mantém nome e preço. Não altere arquivos de base existentes.')],
['Produto válido: nome Creme, preço 1200.','Adaptador produz um dicionário simples.','json.dumps produz texto.','A volta usa json.loads, adaptador e validação do construtor.'], 'Um JSON válido garante um Produto válido?', 'Não. A sintaxe do documento e as regras do domínio são verificações diferentes.')
topic('11_testes_de_objetos','Testar comportamentos de objetos','Conferir sequências de chamadas, limites e preservação de estado.',[
('Testar o contrato observável','Um teste prepara uma situação, executa uma operação e confere o resultado observável. Para um estoque, isso inclui o saldo posterior. Atributos internos são detalhes da implementação; prefira a interface pública quando ela oferece o que precisa ser observado.\n\nNomeie os testes pelo comportamento que descrevem: retirar todo o saldo, recusar quantidade negativa, preservar o estado após falha. Um teste com nome claro também ajuda a documentar a regra para quem mantém o programa.'),
('Uma falha também tem resultado esperado','Não basta testar apenas o caminho feliz. Uma retirada acima do saldo deve gerar a falha prevista e manter o saldo. Teste essas duas partes. Também considere o limite exato: retirar todo o saldo é diferente de retirar mais que o saldo.\n\nCada teste deve construir seu próprio estado, para que a ordem de execução não decida o resultado. Um objeto compartilhado por testes pode carregar alterações de um caso para outro e esconder dependências indesejadas.'),
('unittest faz parte da biblioteca padrão','unittest oferece casos de teste e asserções para comparar resultados e esperar exceções. No pacote, os exemplos deste caderno contêm verificações simples executáveis para mostrar as mesmas regras de modo curto; os exercícios pedem sua organização em TestCase.\n\nUma suíte de testes não prova ausência de todos os erros. Ela registra os casos escolhidos e protege comportamentos relevantes durante mudanças. Ao corrigir um defeito, inclua um caso que falhe antes da correção e passe depois, sem apenas repetir a implementação linha por linha.')],
'''class Estoque:
    """Mantém saldo inteiro não negativo para testes de comportamento."""

    def __init__(self, saldo):
        """Valida o saldo inicial."""
        if type(saldo) is not int or saldo < 0:
            raise ValueError("Saldo inválido")
        self.saldo = saldo

    def retirar(self, quantidade):
        """Valida antes de alterar; quantidade deve ser inteira positiva."""
        if type(quantidade) is not int or quantidade <= 0 or quantidade > self.saldo:
            raise ValueError("Retirada inválida")
        self.saldo -= quantidade
''',[
('caso_comum','e = Estoque(5)\ne.retirar(2)\nassert e.saldo == 3\nprint("Caso comum: OK")','Caso comum: OK'),
('fronteira','e = Estoque(5)\ne.retirar(5)\nassert e.saldo == 0\nprint("Fronteira: OK")','Fronteira: OK'),
('falha_e_estado','e = Estoque(5)\ntry:\n    e.retirar(6)\nexcept ValueError:\n    pass\nelse:\n    raise AssertionError("A retirada deveria falhar")\nassert e.saldo == 5\nprint("Falha preserva estado: OK")','Falha preserva estado: OK')],
[('TestCase do estoque','Organize os três comportamentos demonstrados em métodos de unittest.TestCase.','Os três testes passam sem depender de sua ordem.'),('Mais fronteiras','Acrescente testes para quantidade 0, -1 e True.','Todos esperam ValueError e saldo preservado.'),('Teste de regressão','Altere temporariamente a implementação para aceitar retirada maior que o saldo e observe um teste falhar. Restaure a regra.','O teste de falha e preservação deve detectar a alteração incorreta.')],
['Preparar saldo 5.','Tentar retirar 6.','Esperar ValueError.','Conferir que saldo continua 5.'], 'Conferir apenas a exceção basta para testar uma operação recusada?', 'Não. Também precisamos conferir que a operação não alterou o estado indevidamente.')
topic('12_projeto_integrado','Projeto: reposição entre unidades','Integrar objetos, regras e testes em uma operação de transferência didática.',[
('Uma operação envolve duas posições de estoque','Uma reposição pode retirar unidades de uma origem e acrescentá-las a um destino. Se a origem tem 8 e o destino tem 2, transferir 3 deve produzir 5 e 5. A soma permanece 10: essa é uma propriedade útil para conferir o resultado.\n\nO modelo deste projeto é deliberadamente pequeno. Cada Estoque representa uma posição do mesmo produto em uma unidade. Não usamos pedidos reais nem inferimos itens de venda. A operação acontece em memória, em um único fluxo de execução.'),
('Conferir todas as condições antes da alteração','A transferência verifica quantidade inteira positiva, origem e destino distintos e saldo suficiente. Somente depois altera as duas posições. Isso evita retirar da origem para descobrir em seguida uma condição inválida já conhecida.\n\nEsse cuidado não equivale a uma transação de banco de dados. O exemplo não resolve concorrência, quedas de processo ou persistência parcial. Quando o problema exigir essas garantias, a solução deverá incluir mecanismos próprios do armazenamento e do ambiente.'),
('Distribuir responsabilidades e verificar o conjunto','Estoque representa um estado válido; o serviço de transferência coordena a operação entre duas instâncias. Essa escolha evita colocar no objeto origem todo o conhecimento de uma aplicação completa. Há outras decomposições possíveis, desde que os contratos fiquem claros.\n\nO projeto final pede que você conecte validação, representação, testes e conversão para arquivos sem misturar tudo em uma classe gigante. Use os casos de conferência como ponto de partida e acrescente sequências de operações. Uma arquitetura simples e explicável vale mais que uma coleção de padrões sem necessidade.')],
'''class Estoque:
    """Posição didática do mesmo produto em uma unidade."""

    def __init__(self, unidade, saldo):
        """Cria uma posição com saldo inteiro não negativo."""
        if type(saldo) is not int or saldo < 0:
            raise ValueError("Saldo inválido")
        self.unidade = unidade
        self.saldo = saldo


def transferir(origem, destino, quantidade):
    """Coordena uma transferência em memória, sem concorrência ou persistência."""
    if origem is destino:
        raise ValueError("Posições devem ser distintas")
    if type(quantidade) is not int or quantidade <= 0:
        raise ValueError("Quantidade inválida")
    if quantidade > origem.saldo:
        raise ValueError("Saldo insuficiente")
    origem.saldo -= quantidade
    destino.saldo += quantidade
''',[
('transferencia','a, b = Estoque("Centro", 8), Estoque("Norte", 2)\ntransferir(a, b, 3)\nprint(a.saldo, b.saldo)','5 5'),
('recusa','a, b = Estoque("Centro", 8), Estoque("Norte", 2)\ntry:\n    transferir(a, b, 9)\nexcept ValueError as erro:\n    print(erro)\nprint(a.saldo, b.saldo)','Saldo insuficiente\n8 2'),
('conservacao','a, b = Estoque("Centro", 8), Estoque("Norte", 2)\nantes = a.saldo + b.saldo\ntransferir(a, b, 8)\nprint(a.saldo, b.saldo)\nprint(a.saldo + b.saldo == antes)','0 10\nTrue')],
[('Serviço como objeto','Transforme a função em um serviço com método transferir, mantendo o contrato.','8 e 2, transferindo 3, resultam em 5 e 5.'),('Registrar sem corromper','Acrescente um histórico em memória apenas para transferências bem-sucedidas.','Falhas não acrescentam evento; uma transferência válida acrescenta um.'),('Integração e testes','Adicione exportação JSON dos saldos e testes para mesma origem/destino, retirada total e quantidade inválida.','Em falhas, ambos os saldos permanecem; em sucesso, a soma é conservada.')],
['Origem: 8; destino: 2; total: 10.','Transferência solicitada: 3.','Validações aprovadas antes da mudança.','Origem: 5; destino: 5; total: 10.'], 'Validar antes de alterar torna o exemplo uma transação persistente?', 'Não. Aqui a garantia é limitada ao fluxo didático em memória; concorrência e persistência exigem outros mecanismos.')
