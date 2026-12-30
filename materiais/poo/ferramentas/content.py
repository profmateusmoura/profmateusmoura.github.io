"""Conteúdo autoral da segunda edição. Fontes e gerador ficam no repositório."""
from copy import deepcopy
from base_content import topics as original

old = {t['slug']: deepcopy(t) for t in original}
topics = []
def reuse(key, slug, title=None):
    t = deepcopy(old[key]); t['legacy'] = key; t['slug'] = slug
    if title: t['title'] = title
    topics.append(t)
    return t
def add(slug, title, goal, sections, definition, runs, tasks, question, answer):
    t = dict(slug=slug,title=title,goal=goal,sections=sections,definition=definition,
             runs=runs,tasks=tasks,question=question,answer=answer,states=[])
    topics.append(t); return t
def section(t, title, text): t['sections'].append((title,text))
def run(t,name,code,out): t['runs'].append((name,code,out))

t=reuse('01_do_registro_ao_objeto','01_do_registro_ao_objeto','Estado, responsabilidade e abstração')
section(t,'Abstração: escolher o que importa',
'''Imagine uma ficha real de produto: código, nome, cor da embalagem, preço, dimensões e fornecedor. Para decidir se uma retirada é permitida, precisamos do saldo e da quantidade solicitada. Abstrair significa selecionar as características e operações relevantes para a pergunta. Não significa tornar o programa misterioso nem criar uma classe abstrata imediatamente.

Desenhe duas fichas: “produto no catálogo” e “posição de estoque”. O catálogo responde quanto custa e como se chama; a posição responde quantas unidades estão disponíveis em uma loja. A separação muda quando a pergunta muda. Para calcular transporte, peso pode ser essencial; para controlar saldo, pode não participar da operação. Um modelo é adequado a um objetivo, não uma cópia universal da realidade.''')
section(t,'Uma operação vista de fora e por dentro',
'''Quem pede retirar três unidades precisa saber entradas aceitas, resultado e possibilidade de recusa. Não precisa repetir a comparação do saldo em cada tela. Esse limite entre uso e implementação prepara o encapsulamento. No desenho, uma seta entra com o pedido; dentro da caixa ficam verificação e atualização; outra seta sai com sucesso ou erro.

Aqui ainda usamos um registro e uma função. Isso permite perceber o problema antes da nova sintaxe: se duas funções alteram estoque sem o mesmo contrato, o saldo pode ficar negativo. Colocar essas funções dentro de uma classe só ajudará se a responsabilidade realmente ficar centralizada.''')
section(t,'Prever, observar e testar',
'''Faça uma tabela com saldo anterior, pedido, condição e saldo posterior. Com saldo 8, retirar 3 deixa 5; retirar 8 deixa 0; retirar 9 é recusado e mantém 8. Uma recusa é um resultado previsto do contrato, e não necessariamente um defeito do programa.

Nos arquivos de prática, use assert para conferir o que observou. Um teste começa com dados próprios, executa uma operação e compara o efeito com a regra. Anotar apenas a mensagem “erro” é insuficiente: precisamos conferir que o estoque permaneceu intacto.''')
run(t,'limite_exato','p = {"nome": "Shampoo", "estoque": 8}\nretirar(p, 8)\nassert p["estoque"] == 0\nprint("Retirada total: OK")','Retirada total: OK')
run(t,'referencia_ao_registro','p = {"nome": "Shampoo", "estoque": 8}\noutra_ficha = p\nretirar(outra_ficha, 2)\nprint(p["estoque"], outra_ficha is p)','6 True')
run(t,'entrada_invalida','p = {"nome": "Creme", "estoque": 4}\nfor q in (0, -1, True):\n    try:\n        retirar(p, q)\n    except ValueError:\n        print(q, "recusado", p["estoque"])','0 recusado 4\n-1 recusado 4\nTrue recusado 4')
t['extra_tasks']=[('Modelos diferentes','Desenhe os campos necessários para etiqueta de preço e para retirada de estoque. Justifique o que excluiu.','A etiqueta precisa de preço; uma retirada precisa do saldo. A escolha deve responder à operação.'),('Alias de registro','Crie dois nomes para um mesmo dicionário e retire por um deles. Depois repita com uma cópia.','Alias observa a mesma alteração; cópia simples de campos escalares permanece independente.'),('Três fronteiras','Escreva testes independentes para retirar saldo-1, saldo e saldo+1.','Com saldo 5: resultados 1, 0 e recusa com saldo 5.'),('Separar regra da tela','Refatore um programa que pergunta quantidade e altera o dicionário na mesma função.','A regra recebe valores e pode ser testada sem input; a interação chama a regra.')]

t=reuse('02_classes_e_instancias','02_classes_e_instancias')
section(t,'Atributos de instância e atributos de classe',
'''self.nome e self.estoque são definidos em cada instância. Já um nome atribuído diretamente no corpo da classe pode servir como informação compartilhada, como categoria = "cosmético". Ao consultar p.categoria, Python procura primeiro na instância e depois na classe. Atribuir p.categoria cria, neste caso simples, um valor na instância que passa a ocultar o valor da classe.

Uma lista definida na classe merece atenção especial: várias instâncias podem encontrar a mesma lista. Se cada pedido precisa de seus próprios itens, crie self.itens = [] em __init__. Desenhe duas caixas de pedido apontando para uma lista e compare com duas caixas apontando para listas distintas. O erro é compartilhar o estado que deveria pertencer a cada objeto.''')
section(t,'Referências não são cópias',
'''A instrução b = a não chama Produto novamente. Ela liga outro nome ao mesmo objeto. Por isso, alterar b.estoque também muda o que a.estoque permite observar. Criar Produto com os mesmos argumentos, por sua vez, cria outra instância. Os valores iniciais podem coincidir sem que os objetos sejam idênticos.

Use setas no papel: os nomes ficam fora das caixas; os atributos ficam dentro. Não use o endereço numérico produzido por id como se tivesse significado de negócio. Código de produto e identidade em memória respondem a perguntas diferentes.''')
section(t,'Uma classe pequena e verificável',
'''Comece com os atributos necessários ao cenário. Crie duas instâncias, altere uma e confira ambas. Não coloque acesso a arquivo, impressão e cálculos de frete na primeira classe Produto. Esse cuidado torna a responsabilidade visível antes de acrescentarmos colaboração.

A classe inicial deste capítulo ainda permite atribuir um saldo inadequado. Isso é uma etapa da progressão: primeiro entendemos onde os valores vivem; depois protegemos as mudanças. Um exemplo didático deve declarar essa limitação para não apresentar um objeto inconsistente como uma solução final.''')
run(t,'alias_de_instancia','a = Produto("Shampoo", 8)\nb = a\nb.estoque = 2\nprint(a.estoque, a is b)','2 True')
run(t,'atributo_de_classe','Produto.categoria = "cosmético"\na, b = Produto("Creme", 2), Produto("Batom", 3)\na.categoria = "cuidados"\nprint(a.categoria, b.categoria, Produto.categoria)','cuidados cosmético cosmético')
run(t,'listas_independentes','class Pedido:\n    def __init__(self):\n        self.itens = []\n\na, b = Pedido(), Pedido()\na.itens.append("Shampoo")\nassert b.itens == []\nprint(a.itens, b.itens)','[\'Shampoo\'] []')
t['extra_tasks']=[('Catálogo compartilhado','Crie uma categoria na classe e um nome por instância; altere a categoria em uma instância.','Outra instância continua consultando a categoria da classe.'),('Itens independentes','Crie dois pedidos com listas próprias e acrescente um item só ao primeiro.','O segundo continua vazio; listas distintas com is.'),('Demonstre o defeito','Em um arquivo separado, coloque itens=[] na classe e mostre a partilha. Corrija no mesmo exercício.','Duas instâncias compartilham antes; ficam independentes depois.'),('Contagem sem confusão','Crie três produtos, guarde-os em uma lista e percorra nome e estoque.','São três instâncias, não três classes; estoque de uma não altera as demais.')]

t=reuse('03_metodos_e_self','03_metodos_e_self','Métodos, self e formas de chamada')
section(t,'Método de instância: a chamada carrega o objeto',
'''Em estoque.repor(3), a instância é fornecida automaticamente a self. Você pode comparar, para estudo, Estoque.repor(estoque, 3): a operação atinge o mesmo objeto. self não é uma variável global nem uma palavra reservada; é o nome convencional que torna a leitura previsível.

Um método pode chamar outro por self.disponivel(quantidade). Isso torna explícito que a consulta deve usar o estado daquela instância. Evite depender de um nome de objeto escrito fora da classe, pois isso faria outras instâncias atuarem sobre o objeto errado.''')
section(t,'classmethod e staticmethod, com motivos concretos',
'''Um método de classe recebe cls e pode oferecer uma forma alternativa de construir um objeto. Por exemplo, Estoque.vazio() pode devolver cls(0), preservando o tipo que recebeu a chamada. Isso difere de receber uma instância pronta. Usaremos essa ideia novamente ao separar decisões de criação.

Um método estático não recebe self nem cls automaticamente. Ele pode agrupar uma operação auxiliar que não depende do estado, mas uma função no módulo também pode ser mais simples. Não transforme métodos em estáticos apenas para evitar escrever self: a escolha deve corresponder à informação realmente necessária.''')
section(t,'Retorno, efeito e teste de sequência',
'''A reposição deste exemplo modifica o saldo e devolve None implicitamente. A consulta devolve um booleano. Logo, resultado = estoque.repor(3) não recebe o novo saldo; o estado mudou, mas o retorno é outro assunto. Mostre os dois em caixas distintas: “objeto depois” e “valor retornado”.

Teste o contrato por sequências pequenas: consultar, repor, consultar. Crie um novo estoque para outro teste. Se reutilizar o objeto já alterado sem perceber, sua expectativa estará baseada no estado errado.''')
run(t,'chamada_explicita','e = Estoque(2)\nEstoque.repor(e, 3)\nprint(e.saldo)','5')
run(t,'retorno_e_efeito','e = Estoque(2)\nr = e.repor(3)\nprint(r, e.saldo)','None 5')
run(t,'metodos_de_classe','class Posicao:\n    def __init__(self, saldo):\n        self.saldo = saldo\n\n    @classmethod\n    def vazia(cls):\n        return cls(0)\n\n    @staticmethod\n    def quantidade_positiva(q):\n        return type(q) is int and q > 0\n\ne = Posicao.vazia()\nprint(e.saldo, isinstance(e, Posicao))\nprint(Posicao.quantidade_positiva(True))','0 True\nFalse')
t['extra_tasks']=[('Retorno None','Guarde o retorno de repor e compare com a consulta de saldo.','Retorno None; efeito visível no objeto.'),('Construção alternativa','Implemente Estoque.vazio como classmethod e use cls.','Estoque.vazio() devolve uma instância de Estoque com saldo zero; confira o tipo e o estado.'),('Função ou estático','Implemente validação de quantidade como função e como staticmethod. Explique a escolha.','Ambas recusam True, 0 e -1; aceitam 1.'),('Teste sem terminal','Faça disponivel retornar bool e use assert, sem capturar print.','As consultas não modificam o estado e são utilizáveis em if.')]

t=add('04_inicializacao_e_ciclo_de_vida','Inicialização e ciclo de vida',
'Distinguir criação, inicialização, referências e liberação explícita de recursos.',[
('Antes de usar, estabelecer um estado válido', '''Uma ficha de estoque não deve começar com saldo negativo. A inicialização é a primeira oportunidade de verificar essa regra. Em Produto("Creme", 4), a chamada da classe participa da construção e __init__ prepara os atributos da instância. Se a validação falha, a chamada não entrega normalmente um produto pronto ao cliente.

Inicialize todos os campos que os métodos públicos esperam encontrar. Evite uma sequência em que o usuário precise lembrar de chamar configurar_nome, configurar_saldo e ativar antes de qualquer consulta. Quando existe uma ordem obrigatória, documente-a e procure uma interface que reduza estados intermediários inválidos.'''),
('O papel de __new__ e de __init__', '''__new__ recebe a classe e é responsável por criar ou devolver uma instância; __init__ recebe a instância e a inicializa. No caso comum, escrevemos só __init__ e deixamos a criação herdada funcionar. Não é necessário implementar __new__ para cada classe. Ele será útil mais adiante para entender uma implementação didática de Singleton.

__init__ deve retornar None. Não devolva self como se fosse uma função fábrica. Para oferecer outra forma de criação, use uma função ou classmethod que devolva uma instância. Desenhe a sequência classe → criação → inicialização → referência entregue ao chamador.

No exemplo acompanhado de rastreamento, super().__new__(cls) pede ao mecanismo padrão de Python que crie a instância da classe cls. O foco ali é observar a ordem de criação e inicialização. O uso de super para colaborar numa hierarquia de classes será desenvolvido no caderno de herança.'''),
('Tempo de vida e referências', '''Se a e b apontam para o mesmo objeto, del a remove a ligação do nome a. O objeto continua acessível por b. Essa operação não é uma ordem para executar imediatamente um destrutor. Uma lista também pode manter uma referência mesmo depois de o nome original desaparecer.

Python gerencia memória, mas isso não elimina a necessidade de gerenciar recursos externos. Um arquivo aberto, uma conexão e uma trava têm contratos de encerramento próprios. O momento da coleta de um objeto não deve ser a regra usada para fechar um diário ou gravar uma operação importante.'''),
('Destrutores e o limite de __del__', '''__del__ é um finalizador, frequentemente chamado de destrutor em materiais introdutórios. Seu momento de execução não é uma base confiável para operações essenciais; durante o encerramento do interpretador há limitações adicionais. Não use um print em __del__ como promessa de que ele aparecerá em um instante específico em qualquer implementação de Python.

Para estudar, localize a assinatura def __del__(self) e explique a intenção de finalização. Para resolver um problema real de recurso, prefira fechar explicitamente ou usar um gerenciador de contexto. A prática inclui analisar um finalizador sem depender de sua execução para passar no teste.'''),
('with: uma saída definida para um bloco', '''O comando with chama a entrada do gerenciador e garante a chamada de saída quando o bloco termina normalmente ou por exceção. Nos arquivos Python usamos StringIO, um fluxo de texto em memória: ele pode ser fechado e consultado sem criar arquivos no computador.

Uma classe gerenciadora implementa __enter__ e __exit__. __exit__ recebe informações da eventual exceção; retornar False ou None não a suprime. Neste primeiro contato, use with com os recursos prontos da biblioteca e observe aberto/fechado. Não esconda uma falha de domínio só porque o recurso foi liberado.'''),
('Testar o que o contrato garante', '''Nos testes, confira que StringIO está fechado depois do with, inclusive quando o bloco levanta ValueError. Esse resultado é controlado pela saída do bloco, não pela coleta de memória. Para objetos comuns, confira referências e estado sem presumir um instante de destruição.

Ao desenhar a vida de um objeto, marque separadamente “recurso fechado” e “objeto inacessível”. Um fluxo fechado ainda pode ser referenciado; o objeto existe, mas suas operações de leitura e escrita já não estão permitidas.''')],
'''from io import StringIO


class Produto:
    """Nasce com um nome preenchido e saldo inteiro não negativo."""
    def __init__(self, nome, saldo=0):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("Nome inválido")
        if type(saldo) is not int or saldo < 0:
            raise ValueError("Saldo inválido")
        self.nome = nome.strip()
        self.saldo = saldo
''',[
('inicializar','p = Produto(" Creme ", 4)\nprint(p.nome, p.saldo)','Creme 4'),
('recusar_nascimento','try:\n    Produto("Creme", -1)\nexcept ValueError as erro:\n    print(erro)','Saldo inválido'),
('del_remove_nome','a = Produto("Batom", 3)\nb = a\ndel a\nprint(b.nome, b.saldo)','Batom 3'),
('fechar_com_with','with StringIO() as fluxo:\n    fluxo.write("Lojas Blue")\n    print(fluxo.getvalue(), fluxo.closed)\nprint(fluxo.closed)','Lojas Blue False\nTrue'),
('excecao_tambem_fecha','try:\n    with StringIO() as fluxo:\n        fluxo.write("rascunho")\n        raise ValueError("Bloco interrompido")\nexcept ValueError as erro:\n    print(erro)\nassert fluxo.closed\nprint("Recurso fechado:", fluxo.closed)','Bloco interrompido\nRecurso fechado: True'),
('observar_new','class Rastreado:\n    def __new__(cls):\n        print("1 criar")\n        return super().__new__(cls)\n\n    def __init__(self):\n        print("2 inicializar")\n\nr = Rastreado()\nprint("3 usar", isinstance(r, Rastreado))','1 criar\n2 inicializar\n3 usar True')],
[('Inicialização válida','Crie Cliente que recusa nome vazio e usa strip.','" Ana " vira "Ana"; "  " gera ValueError.'),('Alias e del','Crie a, ligue b=a e remova a. Demonstre o acesso por b.','b mantém o objeto; não use id numérico como saída esperada.'),('Fechamento por exceção','Use StringIO em with, levante uma exceção e confira closed após tratá-la.','closed é True e a exceção não desaparece.' )],
'del a garante destruir imediatamente o objeto?', 'Não. Remove a ligação de a; outras referências podem manter o objeto acessível.')
t['extra_tasks']=[('Gerenciador próprio','Implemente Sessao com __enter__ e __exit__ e atributo aberta. Não suprima exceções.','Dentro aberta=True; depois False em sucesso e falha.'),('Analisar finalizador','Escreva uma classe com __del__ apenas para observação e explique por que não usaria ali uma gravação essencial.','Não exija ordem ou momento da mensagem para considerar o programa correto.'),('Construir por classmethod','Crie Produto.sem_saldo(nome) que devolve cls(nome, 0).','Saldo zero e validação do nome preservada.'),('Teste do estado inicial','Use unittest para saldo negativo, bool, nome vazio e saldo zero.','Três entradas recusadas e zero aceito; objetos válidos têm todos os atributos.')]

t=reuse('04_invariantes','05_encapsulamento','Encapsulamento, invariantes e propriedades')
t['sections'] += deepcopy(old['05_propriedades']['sections'])
t['definition'] += '\n\n'+old['05_propriedades']['definition']
t['runs'] += deepcopy(old['05_propriedades']['runs'])
section(t,'Interface pública e estado interno', '''Encapsulamento reúne estado e operações responsáveis por preservá-lo. O cliente pede retirar; a classe decide se a mudança respeita o saldo. Uma property só de leitura pode permitir consultar um valor sem oferecer uma atribuição pública. Isso não torna a memória inviolável: define uma forma de uso que mantém a regra.

O prefixo _ indica uso interno por convenção. Dois sublinhados iniciais provocam transformação de nome para reduzir colisões em herança, não criptografia nem autorização. Evite ensinar “privado” como proteção contra uma pessoa que executa código no mesmo processo. Mostre primeiro o contrato e por que alterações diretas o contornam.''')
section(t,'Coleções também podem vazar estado', '''Se um método retorna a própria lista interna de itens, quem a recebe pode acrescentar elementos sem a validação do pedido. Encapsular um atributo numérico e expor uma coleção mutável inteira pode manter a mesma fragilidade. Decida entre devolver uma tupla, uma cópia ou oferecer operações específicas.

Uma cópia rasa da lista não duplica os objetos guardados nela. Desenhe uma lista nova cujas setas ainda chegam aos mesmos itens. Para preservar também os elementos, talvez sejam necessários objetos imutáveis ou uma representação de dados independente. A solução depende do contrato; copiar tudo indiscriminadamente também pode esconder o problema.''')
t['extra_tasks']=[('Consulta somente leitura','Exponha saldo por property sem setter e mantenha retirar como caminho de mudança.','Consulta funciona; atribuição a saldo é recusada por AttributeError.'),('Proteger uma coleção','Crie Pedido com lista interna e consulta que devolve tupla.','Cliente não consegue append no retorno; inclusão passa por um método.'),('Atualização recusada','Teste preço inicial inválido e alteração inválida após preço válido.','A alteração recusada preserva o último preço válido.'),('Um ou dois sublinhados','Compare acesso por convenção e transformação de nome. Documente o que cada um faz.','Nenhum é mecanismo de autorização; o contrato continua necessário.')]

t=reuse('06_composicao','06_composicao')
section(t,'É um e tem um são perguntas diferentes', '''Um pedido tem itens; um item conhece o produto e a quantidade. Fazer Pedido herdar de Produto confundiria responsabilidades: um pedido não pode ocupar naturalmente o lugar de um produto do catálogo. Composição descreve esse grafo de colaboradores sem criar uma relação de subtipo.

Desenhe Pedido → Item → Produto. Na chamada pedido.total(), o pedido pode somar subtotais e cada item sabe multiplicar quantidade pelo preço capturado. As setas indicam referências, não cópias automáticas. O comportamento fica distribuído, mas a cadeia de perguntas continua explicável.''')
section(t,'Captura de valor ou referência viva', '''Um catálogo pode mudar o preço depois da inclusão no pedido. Precisamos escolher: o pedido deve usar o preço atual ou preservar o preço negociado? O exemplo captura o preço no item. Assim, uma alteração posterior do catálogo não muda retroativamente seu subtotal.

Compare com uma versão que consulta produto.preco_centavos a cada cálculo. Ambas são implementáveis, mas representam regras diferentes. Marque na ficha do item o valor copiado e, separadamente, a seta que aponta ao produto. Isso evita atribuir à composição uma regra de congelamento que ela não oferece sozinha.''')
section(t,'Testar a colaboração', '''Teste item isolado e depois pedido com dois itens. Se o total sair errado, verifique primeiro o contrato de cada subtotal e depois a soma. Um item com quantidade 2 e preço 1000 deve produzir 2000; acrescentar outro de 500 deve levar a 2500.

Escreva também um teste de preço capturado: inclua, altere o catálogo e confira o subtotal anterior. Esse teste registra uma decisão de negócio importante e evita que uma refatoração troque silenciosamente cópia de valor por consulta viva.''')
run(t,'dois_itens','p = Produto("Creme", 1000)\na, b = ItemPedido(p, 2), ItemPedido(p, 1)\nprint(a.subtotal() + b.subtotal())','3000')
run(t,'objetos_colaboram','p = Produto("Creme", 1000)\nitem = ItemPedido(p, 2)\nprint(item.produto is p)\nprint(item.subtotal())','True\n2000')
run(t,'teste_captura','p = Produto("Creme", 1000)\nitem = ItemPedido(p, 2)\np.preco_centavos = 1500\nassert item.subtotal() == 2000\nprint("Preço capturado: OK")','Preço capturado: OK')
t['extra_tasks']=[('Pedido com itens','Crie Pedido que recebe uma lista de ItemPedido e soma subtotais.','Dois de 1000 e um de 500 totalizam 2500.'),('Desenhar referências','Crie dois itens do mesmo produto e desenhe as referências e os preços capturados.','Mesmo produto pode ser compartilhado; cada item tem quantidade própria.'),('Consulta viva','Implemente uma versão alternativa de item que consulta o preço atual. Compare.','De 1000 para 1500, quantidade 2 muda de 2000 para 3000 somente na alternativa viva.'),('Quantidades válidas','Acrescente validação de quantidade inteira positiva no item.','0, -1 e True recusados; 1 aceito sem alterar o produto.')]

t=reuse('09_identidade_e_representacao','07_identidade_e_representacao')
section(t,'Igualdade depende da pergunta', '''Duas etiquetas com mesmo código e nome podem ser consideradas valores iguais. Duas posições de estoque com saldos coincidentes não são necessariamente a mesma posição de negócio. Antes de implementar __eq__, escreva quais campos tornam dois objetos equivalentes para o uso desejado.

is testa identidade e não chama __eq__. == pede uma comparação de igualdade. Não use is para comparar textos ou números com base em coincidências observadas no interpretador. Para verificar ausência, x is None é uma comparação de identidade apropriada.''')
section(t,'__str__, __repr__ e dataclass', '''__str__ fornece uma apresentação voltada à pessoa; __repr__ busca uma representação útil à inspeção. Nenhum deles é automaticamente um formato de persistência. Uma dataclass pode gerar inicialização, igualdade e representação com base nos campos declarados, reduzindo código repetitivo de um objeto de dados.

frozen=True impede atribuições normais aos campos. Isso não torna, por si só, uma lista guardada em um campo profundamente imutável. Além disso, anotações de tipo não validam entradas em execução. Separe as promessas: sintaxe compacta, igualdade gerada, restrição de atribuição e validação são mecanismos diferentes.''')
section(t,'Igualdade, mutabilidade e chaves', '''Ao usar objetos como chaves de dicionário ou elementos de conjunto, igualdade e hash precisam ser coerentes. Um objeto que muda os campos usados no hash não é uma boa chave. Para começar, use código imutável ou uma etiqueta congelada cujos próprios campos sejam imutáveis.

O teste deve comparar igualdade e identidade separadamente. Se copiar dados para outra instância, os campos podem continuar iguais e is deve indicar outra identidade. Não grave id no JSON para tentar reconstruir a ligação de memória em outra execução.''')
run(t,'campos_diferentes','a, b = Etiqueta(1, "Creme"), Etiqueta(1, "Batom")\nprint(a == b)','False')
run(t,'imutabilidade','from dataclasses import FrozenInstanceError\np = Etiqueta(1, "Creme")\ntry:\n    p.nome = "Batom"\nexcept FrozenInstanceError:\n    print("Atribuição recusada")\nprint(p.nome)','Atribuição recusada\nCreme')
run(t,'chave_de_valor','a, b = Etiqueta(1, "Creme"), Etiqueta(1, "Creme")\nprecos = {a: 1000}\nprint(precos[b], a is b)','1000 False')
t['extra_tasks']=[('Duas apresentações','Implemente __str__ e __repr__ em Produto.','str amigável e repr com campos úteis, sem depender de endereço de memória.'),('Coleção em frozen','Crie dataclass frozen com lista e tente modificar a lista. Explique o resultado.','Reatribuição do campo bloqueada; append na lista ainda é possível.'),('Chave estável','Use uma etiqueta congelada como chave e consulte com outra igual.','A consulta encontra o valor; as instâncias são distintas.'),('Contrato de igualdade','Modele igualdade por código imutável e compare códigos iguais e diferentes.','A decisão deve ser explícita; campos irrelevantes não alteram equivalência.')]

t=reuse('07_heranca','08_heranca')
section(t,'Inicialização na hierarquia', '''Se Entrega guarda destino e a expressa acrescenta prioridade, a subclasse pode chamar super().__init__(destino) antes de inicializar prioridade. Isso reutiliza o contrato de inicialização da base. Não duplicar a validação evita que as duas versões passem a aceitar entradas diferentes sem intenção.

super não significa simplesmente “o pai escrito acima”. Ele participa da ordem de resolução de métodos. Nesta etapa, mantenha herança simples para observar o mecanismo; hierarquias múltiplas exigem uma discussão adicional de cooperação entre as classes.''')
section(t,'Substituição observável', '''Um código cliente que espera prazo_dias sem argumentos precisa continuar funcionando com EntregaExpressa. Se a especialização exigir um argumento obrigatório novo ou devolver uma string em vez de dias inteiros, a assinatura parecida não será suficiente para manter o contrato.

Faça o aluno ocupar o papel de cliente: receba qualquer entrega compatível e calcule data prevista a partir dos dias. O subtipo deve manter o significado da operação. Não justifique herança apenas porque as duas classes têm um atributo chamado nome.''')
section(t,'Quando preferir composição', '''Uma entrega pode usar uma calculadora de frete sem ser uma calculadora. Se a variação é a regra de preço, receber um colaborador pode ser mais flexível do que criar EntregaExpressaComDescontoComSeguro. Uma árvore de combinações cresce rapidamente quando várias características variam independentemente.

Herança continua útil quando a especialização é coerente e os clientes podem depender do contrato da base. Desenhe tanto a árvore “é uma entrega” quanto a seta “usa uma regra”, e compare qual pergunta cada desenho responde.''')
run(t,'super_inicializa','class EntregaComDestino:\n    def __init__(self, destino):\n        self.destino = destino\n\nclass ExpressaComDestino(EntregaComDestino):\n    def __init__(self, destino, prioridade):\n        super().__init__(destino)\n        self.prioridade = prioridade\n\ne = ExpressaComDestino("Norte", 1)\nprint(e.destino, e.prioridade)','Norte 1')
run(t,'substituicao','entregas = [Entrega(), EntregaExpressa()]\nassert all(type(e.prazo_dias()) is int and e.prazo_dias() > 0 for e in entregas)\nprint("Contrato mantido")','Contrato mantido')
run(t,'tipo_e_comportamento','e = EntregaExpressa()\nprint(isinstance(e, Entrega), e.prazo_dias())','True 2')
t['extra_tasks']=[('Inicialização compartilhada','Crie Entrega com destino válido e Expressa com prioridade usando super.','Destino vazio recusado também na subclasse.'),('Contrato violado','Crie uma especialização que retorna texto e um teste que detecta a incompatibilidade.','O teste falha para a implementação incompatível; corrija para dias inteiros.'),('Evitar árvore de combinações','Modele seguro como colaborador em vez de novas subclasses para cada combinação.','Entrega usa um seguro; não precisa ser um seguro.'),('Nova especialização','Crie EntregaAgendada mantendo prazo_dias sem argumentos.','Cliente existente aceita a nova instância sem if de tipo.')]

t=reuse('08_polimorfismo','09_polimorfismo','Polimorfismo e contratos')
t['sections'][2]=('O cliente usa uma capacidade', '''Orcamento pede calcular_centavos ao objeto de frete. O método total não precisa consultar isinstance para cada variante. A seleção da implementação acontece quando montamos os colaboradores, fora do cálculo. Ao adicionar uma opção nova, o cliente pode permanecer igual.

Esse modo de uso em Python é conhecido como duck typing: usamos a capacidade disponível, sem exigir uma mesma classe base. Isso não significa aceitar qualquer resultado. Nome, assinatura, unidade, tipo e significado fazem parte do contrato; testes podem conferir cada implementação.''')
section(t,'Polimorfismo por herança e por capacidade', '''O capítulo anterior mostrou sobrescrita em uma hierarquia. Aqui, FreteFixo e RetiradaNaLoja não herdam de uma base comum. Os dois cenários permitem variar o comportamento usado pelo cliente. A relação de herança é uma forma de organizar tipos; o uso polimórfico é o cliente trabalhar pelo contrato.

Desenhe várias caixas apontando para a mesma tomada chamada calcular_centavos. O orçamento enxerga a tomada, e não todos os fios internos. Depois substitua uma caixa sem mudar o pedido enviado pelo cliente.''')
section(t,'Testar todas as implementações', '''Execute o mesmo conjunto de verificações para cada frete: resultado inteiro, não negativo e em centavos. Teste separadamente o orçamento com um colaborador que devolve um valor fixo conhecido. Essa separação ajuda a localizar se o erro está na estratégia ou no cliente.

Se uma implementação devolve 5.0 querendo representar cinco reais e outra devolve 500 centavos, a interface textual é semelhante, mas o contrato foi quebrado. O problema deve aparecer em um teste, antes de chegar à tela do usuário.''')
section(t,'O que uma abstração formal acrescentará', '''Podemos documentar a operação esperada com uma classe abstrata ou Protocol. Essas ferramentas não tornam a matemática correta automaticamente. Elas ajudam a expressar a forma do contrato; os exemplos e testes continuam necessários para verificar significado e limites.

No próximo caderno vamos comparar capacidade informal, base abstrata e contrato estrutural. A comparação ficará concreta porque já vimos um cliente funcionando com mais de uma implementação.''')
run(t,'nova_capacidade','class FretePromocional:\n    def calcular_centavos(self):\n        return 200\n\nprint(Orcamento(2000, FretePromocional()).total())','2200')
run(t,'teste_de_contrato','for frete in (FreteFixo(), RetiradaNaLoja()):\n    valor = frete.calcular_centavos()\n    assert type(valor) is int and valor >= 0\nprint("Dois contratos conferidos")','Dois contratos conferidos')
run(t,'sem_operacao','try:\n    Orcamento(2000, object()).total()\nexcept AttributeError:\n    print("Colaborador sem a operação esperada")','Colaborador sem a operação esperada')
t['extra_tasks']=[('Terceiro frete','Adicione frete promocional de 200 centavos sem editar Orcamento.total.','Subtotal 2000 produz 2200.'),('Implementação incompatível','Crie frete que retorna texto e um teste de contrato que o recusa.','Detectar a violação antes da soma.'),('Mesmo teste, vários objetos','Escreva função de conferência e aplique às três implementações.','Todos retornam inteiros não negativos na mesma unidade.'),('Explicar a substituição','Desenhe o cliente e três fornecedores e mostre o que muda ao trocar um.','Muda o colaborador; permanece a chamada e o contrato.')]

t=add('10_abstracoes_e_interfaces','Classes abstratas e interfaces',
'Formalizar capacidades esperadas e distinguir contrato estrutural de herança nominal.',[
('Uma tomada com nome, entradas e resultado', '''Depois de usar dois fretes, podemos nomear o papel que eles cumprem: CalculadoraFrete. A abstração descreve uma capacidade necessária ao cliente, não todos os detalhes de cada implementação. O contrato deste caderno devolve centavos inteiros não negativos, sem modificar o subtotal do pedido.

Uma interface não precisa aparecer como palavra reservada interface em Python. Ela pode ser um contrato documentado, uma base abstrata ou um protocolo de tipos. Escolhemos a ferramenta conforme a forma de verificação e extensão desejada. Não confunda a abstração do domínio, estudada no início, com uma sintaxe específica para formalizá-la.'''),
('ABC e abstractmethod', '''ABC fornece a infraestrutura para bases abstratas. O decorador @abstractmethod marca uma operação que uma implementação concreta precisa fornecer. Uma classe que ainda possui métodos abstratos não pode ser instanciada normalmente. Por isso Frete() é recusado; FreteFixo(), que implementa calcular_centavos, pode ser criado.

Isso impede a ausência da implementação exigida, mas não prova que seu retorno é correto. Um método que devolve -5 ainda pode preencher a obrigação sintática e violar o contrato de negócio. Continue testando unidade, tipo e faixa. O desenho usa uma caixa de contrato acima das implementações, com a seta de herança apontando para a base.'''),
('Métodos abstratos podem ter implementação', '''Um método abstrato pode conter código compartilhado e ser chamado por super na implementação derivada. O que o torna abstrato é a marcação e a estrutura da classe, não simplesmente possuir pass ou levantar NotImplementedError.

Para o primeiro exercício mantenha a base pequena e sem regras específicas de frete fixo. Se a base começar a conhecer cada variante, ela passará a concentrar justamente os detalhes que queríamos separar. Use somente a capacidade de que o cliente realmente necessita.'''),
('Protocol e compatibilidade estrutural', '''Protocol permite descrever, para ferramentas de análise de tipos, que um colaborador oferece certos métodos. Uma classe com a forma compatível não precisa herdar explicitamente do protocolo. Isso combina com o uso por capacidade que já praticamos.

As anotações, sozinhas, não executam uma validação de todos os argumentos em tempo de execução. O exemplo Protocol do pacote roda sem ferramentas extras para mostrar a chamada, mas uma verificação estática requer um analisador de tipos separado. Não trate isinstance como prova de unidades ou de semântica; nem mesmo uma checagem estrutural resolve isso.'''),
('Qual opção escolher neste problema?', '''Se a equipe quer uma família explícita e proibir instâncias incompletas, ABC pode ser uma boa escolha. Se quer descrever colaboradores de origens diferentes sem exigir herança, Protocol ajuda na documentação e análise. Em um exemplo muito pequeno, um contrato claro e testes podem bastar.

Compare as três versões com o mesmo cliente e os mesmos valores. A pergunta não é qual tem mais decoradores, mas qual torna a dependência compreensível e detecta os erros relevantes com menor complexidade.'''),
('Falha de forma e falha de significado', '''Tentar criar uma subclasse que não implementou o método é uma falha detectável pela infraestrutura abstrata. Retornar centavos negativos é uma falha de significado, que exige regras e testes. Mostre as duas em cartões de cores diferentes: “operação ausente” e “operação presente, resultado inválido”.

Escreva uma suíte de contrato reaproveitável. Ela pode receber uma lista de implementações, chamar calcular_centavos e conferir um inteiro não negativo. Depois teste o cliente com um valor conhecido. Essa organização prepara a inversão de dependência sem esconder o papel de cada verificação.''')],
'''from abc import ABC, abstractmethod


class Frete(ABC):
    """Contrato: devolver inteiro não negativo em centavos."""
    @abstractmethod
    def calcular_centavos(self):
        """Calcula sem efeitos externos."""
        raise NotImplementedError


class FreteFixo(Frete):
    def calcular_centavos(self):
        return 500


class Retirada(Frete):
    def calcular_centavos(self):
        return 0
''',[
('concreto','print(FreteFixo().calcular_centavos())','500'),
('base_incompleta','try:\n    Frete()\nexcept TypeError:\n    print("Base abstrata não instanciável")','Base abstrata não instanciável'),
('subclasse_incompleta','class SemCalculo(Frete):\n    pass\n\ntry:\n    SemCalculo()\nexcept TypeError:\n    print("Falta implementar o contrato")','Falta implementar o contrato'),
('protocol_estrutural','from typing import Protocol\n\nclass Calculadora(Protocol):\n    def calcular_centavos(self) -> int: ...\n\nclass Promocional:\n    def calcular_centavos(self) -> int:\n        return 200\n\ndef total(subtotal: int, frete: Calculadora) -> int:\n    return subtotal + frete.calcular_centavos()\n\nprint(total(2000, Promocional()))','2200'),
('contrato_semantico','class FreteErrado(Frete):\n    def calcular_centavos(self):\n        return -1\n\nvalor = FreteErrado().calcular_centavos()\nprint(type(valor) is int and valor >= 0)','False'),
('teste_conjunto','for f in (FreteFixo(), Retirada()):\n    valor = f.calcular_centavos()\n    assert type(valor) is int and valor >= 0\nprint("Implementações válidas")','Implementações válidas')],
[('Desconto abstrato','Defina Desconto com aplicar(total) e duas implementações. Documente centavos e faixa.','SemDesconto preserva 2000; Fixo(200) retorna 1800; não permitir total negativo.'),('Implementação ausente','Crie subclasse incompleta e capture TypeError ao instanciar.','A recusa acontece sem precisar chamar o método abstrato.'),('Contrato estrutural','Defina Protocol de notificador e uma implementação sem herdar dele.','Enviar uma mensagem deve funcionar pelo contrato.')],
'ABC garante que um cálculo devolva um preço válido?', 'Não. Exige a implementação dos métodos abstratos; as regras dos valores precisam de validação e testes.')
t['extra_tasks']=[('Teste reaproveitável','Crie uma função que confere o retorno de todas as implementações de desconto.','Inteiro entre zero e o total recebido; incluir uma implementação defeituosa para detectar.'),('Sem formalização','Reescreva o exemplo usando apenas duck typing. Compare o momento das falhas.','A ausência do método aparece ao usar o colaborador; não ao instanciar uma base abstrata.'),('Separar capacidades','Divida uma interface com salvar, imprimir e calcular em papéis menores.','Cliente de cálculo não depende de impressão ou arquivo.'),('Diagrama de contratos','Desenhe a base, duas implementações e o cliente. Marque herança e uso com setas diferentes.','A implementação herda o contrato; o cliente usa a capacidade.')]

t=add('11_inversao_de_dependencia','Acoplamento e inversão de dependência',
'Separar regras dos detalhes, injetar colaboradores e testar sem infraestrutura.',[
('A regra principal e o detalhe que pode mudar', '''Imagine que um orçamento cria FreteFixo dentro de total. O cálculo fica preso a uma decisão concreta de logística. Se também abre arquivo e envia mensagem, testar uma soma passa a exigir efeitos externos. Chamamos de acoplamento o quanto uma parte conhece e depende de outra.

Coesão pergunta se as responsabilidades de uma parte pertencem ao mesmo propósito. Um serviço que calcula total, escolhe arquivo, imprime e autentica usuário possui motivos diferentes para mudar. Dividir por responsabilidade torna mais fácil explicar as mudanças e testar cada contrato; dividir em muitas classes sem necessidade pode só espalhar o mesmo problema.'''),
('Primeiro movimento: receber de fora', '''Em vez de escrever self.frete = FreteFixo(), receba frete no construtor. Quem monta o programa escolhe a implementação. Esse mecanismo é injeção de dependência. A instância pode ser criada no ponto de entrada e entregue ao serviço; não precisamos de um framework para começar.

Injeção também pode ocorrer por parâmetro de método. Escolha o tempo de vida da colaboração: um frete por orçamento pode ir no construtor; uma operação que recebe um destinatário diferente a cada chamada pode usá-lo como argumento. Evite alterar um atributo global para selecionar colaboradores durante testes.'''),
('O princípio da inversão de dependência', '''O princípio orienta que regras de alto nível não dependam diretamente de detalhes concretos; ambos devem se apoiar em abstrações. As abstrações descrevem a necessidade da regra, e os detalhes se adaptam a elas. O módulo do orçamento não precisa conhecer a implementação de arquivo, rede ou frete específico.

No desenho acoplado, a seta de conhecimento sai de Orcamento para FreteFixo. No desenho reorganizado, Orcamento usa o contrato CalculadoraFrete, e FreteFixo implementa esse contrato. O fluxo de execução ainda chega ao frete concreto; o que mudou foi a direção e a forma das dependências de código.'''),
('Injeção não é sinônimo de inversão', '''Receber um objeto FreteFixo já é injeção, mas uma anotação e lógica que exigem detalhes exclusivos dessa classe podem manter o acoplamento. Para aplicar o princípio, o cliente precisa usar uma capacidade adequada ao seu problema, e não apenas receber de fora uma implementação rígida.

O exemplo usa Protocol para expressar essa capacidade. Ele não valida automaticamente cada retorno em execução. O cliente confere o dado de que depende e os testes verificam as implementações. Uma abstração pequena é útil; criar um protocolo por classe sem uma fronteira relevante não é uma meta do projeto.'''),
('Um colaborador de teste', '''Um FreteDeTeste que devolve 123 centavos permite conferir que um subtotal 2000 vira 2123. Esse teste não acessa logística, arquivo nem rede. Se o total falhar, sabemos que a integração com o valor recebido ou a soma merece atenção.

Use um objeto que registra quantas vezes foi chamado para observar interação quando isso faz parte do comportamento importante. Não teste cada chamada interna sem motivo: uma refatoração pode mudar passos internos e preservar o contrato. Prefira verificar efeitos e resultados que o cliente realmente promete.'''),
('O lugar de montar os objetos', '''No ponto de entrada do programa, crie FreteFixo, Orcamento e outros colaboradores e conecte-os. Esse lugar conhece implementações porque sua responsabilidade é montar a aplicação. A regra de cálculo permanece separada. Mais adiante, uma fábrica poderá concentrar uma decisão de criação, quando houver variantes reais.

O ganho aparece ao substituir o detalhe sem editar a regra: hoje uma calculadora fixa, amanhã uma promocional. Não confunda isso com permitir qualquer colaborador silenciosamente; a fronteira precisa manter unidade, tipo e erros documentados. Falhas no contrato devem ser detectáveis e compreensíveis.''')],
'''from typing import Protocol


class CalculadoraFrete(Protocol):
    def calcular_centavos(self) -> int: ...


class Orcamento:
    """Regra depende somente da capacidade de calcular frete."""
    def __init__(self, subtotal: int, frete: CalculadoraFrete):
        if type(subtotal) is not int or subtotal < 0:
            raise ValueError("Subtotal inválido")
        self.subtotal = subtotal
        self.frete = frete

    def total(self):
        valor = self.frete.calcular_centavos()
        if type(valor) is not int or valor < 0:
            raise ValueError("Frete inválido")
        return self.subtotal + valor


class FreteFixo:
    def calcular_centavos(self):
        return 500
''',[
('montagem_externa','frete = FreteFixo()\norcamento = Orcamento(2000, frete)\nprint(orcamento.total())','2500'),
('objeto_de_teste','class FreteDeTeste:\n    def calcular_centavos(self):\n        return 123\n\nassert Orcamento(2000, FreteDeTeste()).total() == 2123\nprint("Regra testada sem infraestrutura")','Regra testada sem infraestrutura'),
('outra_implementacao','class Retirada:\n    def calcular_centavos(self):\n        return 0\n\nprint(Orcamento(2000, Retirada()).total())','2000'),
('valor_incompativel','class Invalido:\n    def calcular_centavos(self):\n        return "500"\n\ntry:\n    Orcamento(2000, Invalido()).total()\nexcept ValueError as erro:\n    print(erro)','Frete inválido'),
('registrar_colaboracao','class Espiao:\n    def __init__(self):\n        self.chamadas = 0\n    def calcular_centavos(self):\n        self.chamadas += 1\n        return 50\n\nf = Espiao()\nprint(Orcamento(1000, f).total(), f.chamadas)','1050 1'),
('teste_unittest','import unittest\n\nclass RegraTest(unittest.TestCase):\n    def runTest(self):\n        self.assertEqual(Orcamento(0, FreteFixo()).total(), 500)\n        with self.assertRaises(ValueError):\n            Orcamento(-1, FreteFixo())\n\nresultado = unittest.TestResult()\nRegraTest().run(resultado)\nassert resultado.wasSuccessful()\nprint("Testes:", resultado.testsRun, "OK")','Testes: 1 OK')],
[('Antes e depois','Escreva Orcamento que cria frete dentro de total. Depois refatore para receber o colaborador.','As duas versões produzem 2500; só a segunda troca para retirada sem editar total.'),('Regra de desconto','Injete uma regra aplicar(total) e teste com um objeto de valor conhecido.','2000 com desconto fixo 200 produz 1800.'),('Notificador de teste','Faça um serviço receber um notificador que guarda mensagens em uma lista.','O teste inspeciona a lista sem rede ou email.')],
'Receber um objeto no construtor é suficiente para aplicar todo o princípio?', 'Não. É injeção; a inversão exige que o cliente se apoie numa abstração adequada, sem conhecer detalhes exclusivos.')
t['extra_tasks']=[('Repositório em memória','Descreva contrato buscar(codigo) e injete uma implementação em memória em um serviço.','Código existente devolve produto; ausente tem tratamento explícito; sem arquivo no teste.'),('Troca no ponto de entrada','Monte dois orçamentos com a mesma regra e fretes diferentes.','Mudança restrita à montagem; nenhuma consulta de tipo no cálculo.'),('Mapa de dependências','Desenhe setas de importação no antes e no depois. Separe-as do fluxo de chamadas.','Regra conhece contrato; detalhe oferece implementação; execução chega ao detalhe.'),('Coesão','Divida uma classe que calcula preço, lê JSON e imprime relatório.','Cada parte tem contrato próprio e teste independente de infraestrutura.')]

t=add('12_strategy','Strategy: variar uma regra',
'Encapsular algoritmos intercambiáveis e escolher comportamentos por composição.',[
('A variação que já conhecemos', '''No orçamento, podemos retirar na loja ou pagar um frete fixo. Se cada opção virar um if dentro de total, novas regras farão o cliente crescer. Strategy dá um nome ao desenho em que um contexto recebe uma regra intercambiável e delega a ela uma parte do trabalho.

O padrão não exige classes em todo caso. Funções também podem representar estratégias em Python. Começaremos com objetos porque eles podem guardar parâmetros próprios, como valor de frete. O objetivo é separar a parte que varia e manter um contrato estável, não substituir todo if por uma classe.'''),
('Contexto, estratégia e implementação', '''O contexto é Orcamento. A capacidade é calcular_centavos. As estratégias concretas são FreteFixo e Retirada. O ponto de entrada escolhe o objeto e entrega ao contexto. Observe três responsabilidades: escolher, calcular e combinar o resultado.

Desenhe o orçamento com um encaixe para uma estratégia. Trocar a peça modifica o cálculo delegado, mas subtotal continua no orçamento. Não coloque subtotal duplicado dentro de cada estratégia se ele já pertence ao contexto e não faz parte do contrato adotado.'''),
('Parâmetros tornam uma estratégia reutilizável', '''FreteFixo(500) e FreteFixo(800) são duas instâncias da mesma estratégia parametrizada. Não precisamos criar uma classe diferente para cada valor. A validação do parâmetro deve ocorrer antes de seu uso, mantendo centavos inteiros não negativos.

Retirada devolve zero. O contexto pode continuar usando a mesma chamada, sem um caso especial para “sem frete”. Essa uniformidade simplifica a colaboração e permite testar as opções com um mesmo conjunto de verificações.'''),
('Trocar a estratégia sem misturar estado', '''Um novo orçamento pode receber outra estratégia. Se permitir trocar a estratégia de um orçamento existente, documente quando isso é válido e o efeito sobre valores já confirmados. Uma cotação provisória pode mudar; um pedido fechado talvez precise preservar o preço contratado.

O laboratório representa cotações em memória. Ele recalcula o total ao escolher outra peça. Isso não significa alterar automaticamente pedidos gravados. Marque visualmente o que é uma previsão de preço e o que seria um registro confirmado.'''),
('Strategy e inversão de dependência', '''Strategy organiza uma família de algoritmos; injeção explica como entregar o objeto; inversão de dependência orienta a regra a conhecer uma abstração. Os três podem colaborar, mas não são o mesmo conceito. É possível usar estratégia como função e ainda precisar pensar na direção das dependências do projeto.

Ao justificar o padrão, escreva a variação concreta que ele resolve. “Usei Strategy porque existem três regras de frete escolhidas fora do orçamento” é mais verificável do que “usei para deixar orientado a objetos”.'''),
('Quando a solução menor basta', '''Se existe apenas uma fórmula estável, uma função simples pode ser suficiente. Se a variação exige muitos dados comuns, evite copiá-los em subclasses diferentes. Compare custo de novas classes, benefício de testes isolados e probabilidade real de troca.

Teste cada algoritmo e o contexto com uma estratégia conhecida. Uma estratégia defeituosa não deve ser escondida pelo cliente. Preserve o contrato de retorno, inclusive nos limites: frete zero, subtotal zero e valores grandes continuam na mesma unidade.

No exemplo com função, lambda: 500 cria uma pequena função sem nome e sem argumentos que devolve 500 quando chamada. Passá-la como argumento não a executa imediatamente. Uma função definida com def e return 500 cumpre o mesmo contrato, e pode ser preferível quando precisar de nome, documentação ou mais instruções.''')],
'''class FreteFixo:
    def __init__(self, centavos):
        if type(centavos) is not int or centavos < 0:
            raise ValueError("Frete inválido")
        self.centavos = centavos
    def calcular_centavos(self):
        return self.centavos


class Retirada:
    def calcular_centavos(self):
        return 0


class Orcamento:
    def __init__(self, subtotal, estrategia):
        if type(subtotal) is not int or subtotal < 0:
            raise ValueError("Subtotal inválido")
        self.subtotal = subtotal
        self.estrategia = estrategia
    def total(self):
        frete = self.estrategia.calcular_centavos()
        if type(frete) is not int or frete < 0:
            raise ValueError("Frete inválido")
        return self.subtotal + frete
''',[
('frete_500','print(Orcamento(2000, FreteFixo(500)).total())','2500'),
('retirada','print(Orcamento(2000, Retirada()).total())','2000'),
('parametros','for valor in (0, 500, 800):\n    print(Orcamento(2000, FreteFixo(valor)).total())','2000\n2500\n2800'),
('trocar_peca','o = Orcamento(2000, FreteFixo(500))\nprint(o.total())\no.estrategia = Retirada()\nprint(o.total())','2500\n2000'),
('estrategia_funcao','def total_com_funcao(subtotal, calcular_frete):\n    return subtotal + calcular_frete()\n\nprint(total_com_funcao(2000, lambda: 500))','2500'),
('limites','assert Orcamento(0, Retirada()).total() == 0\ntry:\n    FreteFixo(-1)\nexcept ValueError as erro:\n    print(erro)\nprint("Fronteira zero: OK")','Frete inválido\nFronteira zero: OK')],
[('Desconto intercambiável','Crie SemDesconto e DescontoFixo e um contexto que recebe a regra.','2000 sem desconto permanece 2000; com 200 vira 1800; limite inferior zero.'),('Frete por quantidade','Crie estratégia que recebe quantidade no construtor e cobra 100 por unidade.','3 unidades produzem 300 de frete.'),('Mesma regra, parâmetros','Crie dois FreteFixo com valores 500 e 800 e dois orçamentos.','Resultados 2500 e 2800 sem duas novas classes.')],
'Strategy exige uma subclasse para cada valor de frete?', 'Não. Uma mesma estratégia parametrizada pode atender vários valores; a classe representa a regra, não cada número.')
t['extra_tasks']=[('Funções como estratégia','Reescreva cálculo com duas funções compatíveis em vez de classes.','Contexto recebe e chama a função; resultados equivalentes.'),('Contrato quebrado','Inclua estratégia que retorna valor negativo e teste a recusa do contexto.','ValueError antes de produzir total inválido.'),('Pedido confirmado','Capture o total ao confirmar e mostre que trocar a estratégia da cotação não altera o confirmado.','2500 confirmado permanece 2500; nova cotação com retirada vale 2000.'),('Teste de substituição','Aplique um mesmo conjunto de cenários a três estratégias.','Documentar subtotal zero, frete zero e valores previstos para cada regra.')]

t=add('13_factory','Factory: decidir como criar',
'Distinguir fábrica simples, construtor alternativo e Factory Method.',[
('O problema é escolher a construção', '''Uma tela recebe a opção “retirada” ou “fixo”. Se cada tela conhece todos os construtores, a decisão se repete. Uma função criar_frete pode receber a opção e devolver um objeto que atende ao contrato. Quem usa o resultado pede calcular_centavos sem repetir a criação.

Essa função é uma fábrica simples. O if não desaparece: ele passa a existir no lugar responsável por escolher a implementação. Não chamaremos qualquer função que cria um objeto de Factory Method no sentido do padrão de projeto; a distinção será importante na segunda parte.'''),
('Fábrica simples e entradas desconhecidas', '''Defina as opções aceitas e o comportamento para uma opção desconhecida. No exemplo, criar_frete("fixo", 500) produz FreteFixo(500); criar_frete("retirada") produz Retirada; outra opção gera ValueError. Um valor padrão silencioso pode mascarar erro de digitação.

A fábrica não deve duplicar toda a validação dos objetos. Ela decide a classe e organiza argumentos; a própria implementação continua responsável por nascer válida. Separe o teste da escolha do teste da regra de cálculo.'''),
('Construtor alternativo não é automaticamente o padrão', '''Um classmethod Produto.do_registro transforma dados em uma instância da classe. Ele oferece uma forma alternativa de criação. Pode participar de uma solução de fábrica, mas isso, sozinho, não caracteriza uma família de criadores com um método substituível.

Observe a pergunta que cada mecanismo responde: “com quais dados inicializar?” é diferente de “qual implementação concreta escolher?” e de “qual parte de um processo de criação subclasses especializam?”. Nomes parecidos não tornam os desenhos equivalentes.'''),
('Factory Method: o criador oferece um ponto de extensão', '''Um criador define um processo e chama um método para obter o produto necessário. Subclasses especializam esse método de criação. No exemplo complementar, Cotador.cotar usa self.criar_frete; CotadorRetirada fornece uma implementação e CotadorFixo fornece outra.

Aqui o algoritmo cotar permanece no criador, enquanto a obtenção do frete é um ponto de extensão por herança. Compare com Strategy: no outro padrão o colaborador pronto é recebido por composição. Ambas as soluções podem resolver variações, mas têm relações e custos diferentes.'''),
('Produto e criador têm contratos separados', '''O frete produzido precisa oferecer calcular_centavos. O criador deve entregar uma implementação válida. Se uma fábrica devolve None para opção desconhecida, o erro só aparecerá depois, ao usar o resultado; recusar na fronteira torna a falha mais compreensível.

Uma fábrica não precisa devolver sempre a mesma instância. Decidir o tipo e decidir o compartilhamento são responsabilidades diferentes. Por padrão, nossos exemplos de fábrica simples criam novos objetos; Singleton, estudado depois, discute outra decisão.'''),
('Testar sem amarrar o cliente à classe concreta', '''Nos testes da fábrica, pode fazer sentido conferir qual implementação foi selecionada. Nos testes do cliente, prefira conferir o contrato do resultado e o total. Não espalhe isinstance pelo código de negócio para desfazer o desacoplamento que acabou de criar.

Use fábrica quando há uma decisão de criação que merece um lugar próprio. Não acrescente uma hierarquia de criadores se um pequeno mapeamento de opções resolve o problema com clareza. O padrão deve responder à necessidade de extensão observada.''')],
'''from abc import ABC, abstractmethod


class FreteFixo:
    def __init__(self, valor):
        if type(valor) is not int or valor < 0:
            raise ValueError("Frete inválido")
        self.valor = valor
    def calcular_centavos(self):
        return self.valor


class Retirada:
    def calcular_centavos(self):
        return 0


def criar_frete(opcao, valor=500):
    """Fábrica simples; opções desconhecidas são recusadas."""
    if opcao == "fixo":
        return FreteFixo(valor)
    if opcao == "retirada":
        return Retirada()
    raise ValueError("Opção desconhecida")


class Cotador(ABC):
    @abstractmethod
    def criar_frete(self):
        raise NotImplementedError
    def cotar(self, subtotal):
        return subtotal + self.criar_frete().calcular_centavos()


class CotadorRetirada(Cotador):
    def criar_frete(self):
        return Retirada()
''',[
('fabrica_simples','f = criar_frete("fixo", 500)\nprint(f.calcular_centavos())','500'),
('selecionar_retirada','f = criar_frete("retirada")\nprint(f.calcular_centavos())','0'),
('opcao_desconhecida','try:\n    criar_frete("rápido")\nexcept ValueError as erro:\n    print(erro)','Opção desconhecida'),
('factory_method','print(CotadorRetirada().cotar(2000))','2000'),
('novo_criador','class CotadorFixo(Cotador):\n    def criar_frete(self):\n        return FreteFixo(500)\n\nprint(CotadorFixo().cotar(2000))','2500'),
('identidades','a, b = criar_frete("fixo"), criar_frete("fixo")\nassert a is not b\nprint(a.calcular_centavos() == b.calcular_centavos(), a is b)','True False')],
[('Fábrica de descontos','Implemente criar_desconto com duas opções explícitas e erro para opção desconhecida.','Objetos criados atendem ao mesmo contrato; opção errada não vira padrão silencioso.'),('Factory Method de relatório','Crie Gerador com gerar chamando criar_formatador; duas subclasses fornecem formatadores diferentes.','Processo gerar reutilizado; criação especializada.'),('Contar instâncias','Chame a fábrica duas vezes e compare is e resultados.','Objetos distintos podem ter resultados iguais.')],
'Uma função criar_frete com if já é Factory Method?', 'É uma fábrica simples. Factory Method organiza um criador com um método de criação especializado por subclasses.')
t['extra_tasks']=[('Comparar desenhos','Resolva a variação com fábrica simples e depois com Strategy recebido.','Explique quem escolhe e quem constrói em cada desenho.'),('Erro na fronteira','Teste opção vazia, desconhecida e valor de frete inválido.','Entradas recusadas com erro explícito, sem objeto parcialmente válido.'),('Cliente inalterado','Acrescente uma opção à fábrica sem mudar o cliente que usa calcular_centavos.','Nova opção produz total previsto e conserva o contrato.'),('Construtor alternativo','Crie Produto.do_registro e explique por que o exemplo não usa, por si só, uma hierarquia de Factory Method.','Descrever transformação de dados e contrastar com ponto de extensão do criador.')]

t=add('14_observer','Observer: acompanhar acontecimentos',
'Publicar mudanças para observadores inscritos, acompanhando ordem, cancelamento e falhas.',[
('Um acontecimento, vários interessados', '''Ao retirar um produto, uma tela pode atualizar a quantidade e um registro pode guardar o acontecimento. Se Estoque conhece cada tela e cada relatório, ele cresce com todos os interessados. Observer organiza um publicador com uma lista de assinantes que recebem notificações.

O publicador conhece a forma de notificar, não precisa conhecer a lógica interna de cada observador. O desenho parece uma caixa central ligada a vários receptores. Há uma diferença em relação a Strategy: Strategy escolhe um comportamento para uma parte do cálculo; Observer avisa potencialmente vários interessados de que algo aconteceu.

Neste exemplo, o observador é uma função ou método que recebe evento. Passar historico.append entrega o método para ser chamado depois; escrever historico.append(evento) o executaria naquele instante. Esse colaborador fornecido para uma chamada futura é um callback. O publicador armazena a referência e, na notificação, faz observador(evento).'''),
('Inscrever, notificar e cancelar', '''A inscrição acrescenta um observador, a notificação percorre os inscritos e o cancelamento o remove. Neste exemplo síncrono, as chamadas acontecem uma após a outra na mesma execução. A ordem é a de inscrição, e duplicatas não são acrescentadas.

Cancelar uma inscrição impede eventos futuros, não apaga mensagens que o observador já recebeu. O laboratório mostra uma caixa de entrada por assinante para tornar essa diferença visível. A lista de assinantes é copiada antes da iteração, para evitar que mudanças nessa lista desorganizem o percurso atual.'''),
('Atualizar primeiro, avisar depois', '''Uma retirada recusada não deve gerar um evento de retirada bem-sucedida. Primeiro valide, depois altere o saldo e então publique uma fotografia dos dados relevantes. O evento contém antes e depois, para o observador interpretar a mudança sem repetir a operação.

Se cada observador recebe um dicionário mutável compartilhado, um deles pode alterar o que os seguintes enxergam. Os exemplos enviam uma cópia simples por destinatário; como os campos são escalares, isso basta neste cenário. Em estruturas aninhadas, seria necessário decidir um formato imutável ou uma cópia adequada ao contrato.'''),
('E se um observador falhar?', '''Defina a política antes de implementar. O exemplo captura Exception de cada observador, registra seu tipo e continua avisando os demais. O estoque já foi alterado; uma falha de notificação não desfaz a retirada. Isso fica explícito no retorno com a lista de falhas.

Outra aplicação pode precisar abortar ou usar uma fila de eventos. Não prometa transação ou entrega garantida com uma simples lista de callbacks. Aqui não existe concorrência, persistência nem reenvio. Cada evento é distribuído uma vez durante a chamada, em memória.'''),
('Referências e tempo de vida', '''Enquanto um publicador guarda um observador na lista, existe uma referência a ele. Fechar uma tela sem cancelar a inscrição pode deixar o objeto ainda alcançável e recebendo atualizações. A gestão de inscrições também é parte do ciclo de vida da colaboração.

Nos exercícios, modele uma tela que se inscreve ao abrir e cancela ao fechar. Mostre as setas antes e depois. Não introduza referências fracas antes de entender o problema; comece por um cancelamento explícito que possa ser testado.'''),
('Testes de distribuição', '''Use observadores que guardam eventos em listas para conferir os destinatários. Teste dois inscritos, remoção de um, inscrição duplicada e retirada inválida. Depois inclua um observador que falha e confira que o próximo ainda recebe.

A lista de erros precisa ser observável para que uma falha não seja silenciosamente esquecida. O desenho deste capítulo é adequado a uma demonstração local; mensagens importantes entre processos exigiriam outra infraestrutura e um contrato de entrega próprio.''')],
'''class EstoqueObservavel:
    """Eventos síncronos em memória; falhas de observadores não revertem saldo."""
    def __init__(self, saldo):
        if type(saldo) is not int or saldo < 0:
            raise ValueError("Saldo inválido")
        self.saldo = saldo
        self._observadores = []
    def assinar(self, observador):
        if observador not in self._observadores:
            self._observadores.append(observador)
    def cancelar(self, observador):
        if observador in self._observadores:
            self._observadores.remove(observador)
    def retirar(self, quantidade):
        if type(quantidade) is not int or not 0 < quantidade <= self.saldo:
            raise ValueError("Retirada inválida")
        antes = self.saldo
        self.saldo -= quantidade
        evento = {"antes": antes, "depois": self.saldo}
        erros = []
        for observador in tuple(self._observadores):
            try:
                observador(dict(evento))
            except Exception as erro:
                erros.append(type(erro).__name__)
        return erros
''',[
('dois_observadores','a, b = [], []\ne = EstoqueObservavel(8)\ne.assinar(a.append)\ne.assinar(b.append)\ne.retirar(3)\nprint(a, b)','[{\'antes\': 8, \'depois\': 5}] [{\'antes\': 8, \'depois\': 5}]'),
('cancelar','eventos = []\ne = EstoqueObservavel(8)\ne.assinar(eventos.append)\ne.retirar(1)\ne.cancelar(eventos.append)\ne.retirar(1)\nprint(len(eventos), e.saldo)','1 6'),
('sem_duplicata','eventos = []\ne = EstoqueObservavel(8)\ne.assinar(eventos.append)\ne.assinar(eventos.append)\ne.retirar(1)\nprint(len(eventos))','1'),
('falha_nao_impede_proximo','def falhar(evento):\n    raise RuntimeError("Tela indisponível")\n\neventos = []\ne = EstoqueObservavel(8)\ne.assinar(falhar)\ne.assinar(eventos.append)\nprint(e.retirar(3))\nprint(e.saldo, len(eventos))','[\'RuntimeError\']\n5 1'),
('recusa_sem_evento','eventos = []\ne = EstoqueObservavel(8)\ne.assinar(eventos.append)\ntry:\n    e.retirar(9)\nexcept ValueError:\n    pass\nassert e.saldo == 8 and eventos == []\nprint("Recusa sem notificação")','Recusa sem notificação'),
('fotografias_isoladas','def adulterar(evento):\n    evento["depois"] = 999\n\neventos = []\ne = EstoqueObservavel(8)\ne.assinar(adulterar)\ne.assinar(eventos.append)\ne.retirar(3)\nprint(eventos[0]["depois"], e.saldo)','5 5')],
[('Aviso de estoque baixo','Inscreva um observador que guarda aviso quando depois < 3.','Saldo 4 retirando 2 gera aviso; saldo 8 retirando 2 não.'),('Cancelar tela','Modele Tela com abrir/fechar e inscrição/cancelamento.','Fechada não recebe novos eventos; histórico anterior permanece.'),('Política de falha','Teste um observador defeituoso entre dois válidos.','Dois válidos recebem; lista de erros registra a falha; saldo já alterado.')],
'Cancelar uma inscrição apaga notificações já recebidas?', 'Não. Impede chamadas futuras; o histórico que o observador já guardou continua existindo.')
t['extra_tasks']=[('Duas retiradas','Faça duas mudanças válidas e registre antes/depois de cada uma.','De 8 retirar 3 e 2 gera eventos 8→5 e 5→3 nessa ordem.'),('Sem duplicação','Inscreva o mesmo callback duas vezes e teste o contrato adotado.','Um evento gera uma chamada para esse callback.'),('Evento de valor','Substitua o dicionário por dataclass congelada com campos escalares.','Observador não pode reatribuir depois; os demais recebem os dados corretos.'),('Distinguir padrões','Desenhe Strategy e Observer para o mesmo pedido.','Uma estratégia calcula frete; vários observadores recebem confirmação.')]

t=add('15_singleton','Singleton: uma instância e suas consequências',
'Compreender compartilhamento controlado, inicialização única e alternativas ao estado global.',[
('Uma instância não é apenas um nome global', '''Uma variável no módulo pode apontar para um objeto compartilhado, mas isso não impede alguém de chamar a classe e criar outro. Singleton acrescenta uma política de criação que devolve uma mesma instância. No desenho, duas solicitações chegam ao mesmo objeto, em vez de criar duas caixas.

A necessidade deve ser concreta. Uma única configuração em uma execução pode ser conveniente, mas não transforma todo serviço em candidato ao padrão. Se a aplicação precisa simular duas lojas com configurações diferentes no mesmo processo, impor uma única instância pode atrapalhar.'''),
('A criação em __new__', '''Na implementação didática, __new__ consulta uma variável da classe. Na primeira chamada cria uma instância com super().__new__; nas seguintes devolve a já guardada. Isso permite a is b após duas chamadas à classe.

Retornar a mesma instância não impede que __init__ seja chamado novamente nas chamadas normais da classe. Por isso o exemplo protege a inicialização com uma marca. Sem a marca, uma segunda chamada poderia apagar a configuração compartilhada. Essa ligação entre criação e inicialização retoma o capítulo de ciclo de vida.'''),
('Escopo e limitações do exemplo', '''O código foi feito para um único fluxo de execução e não resolve inicialização concorrente por threads. Também não pretende definir uma política geral de subclasses, serialização ou múltiplos processos. Uma única instância em um processo não significa uma instância única no servidor inteiro.

O objetivo é enxergar a política e suas consequências. Não copie o exemplo para controlar conexões ou recursos críticos sem definir escopo, concorrência e encerramento. Para muitos casos, criar o objeto uma vez no ponto de entrada e injetá-lo é suficiente e mais explícito.'''),
('Estado compartilhado atravessa testes', '''Se um teste muda o tema para escuro e outro espera claro, a ordem pode decidir o resultado. O padrão não torna esses testes independentes. Cada teste precisa preparar seu estado, ou a arquitetura pode receber uma configuração separada por teste.

No pacote cada exemplo roda como programa independente, por isso o estado não vaza entre arquivos executados em processos separados. Dentro do mesmo processo, as chamadas compartilham a instância. O laboratório permite comparar referências compartilhadas com objetos independentes, incluindo a segunda inicialização protegida.'''),
('Compartilhar por injeção', '''Crie ConfiguracaoComum uma vez e entregue a dois serviços: eles compartilharão o mesmo objeto sem que a classe proíba outras instâncias. Para um teste, crie outro objeto e injete. O compartilhamento passa a ser uma decisão de montagem, não uma restrição global escondida.

Essa alternativa não é Singleton no sentido da política de criação. Ela atende a muitos desejos que motivam o padrão: acesso consistente aos mesmos dados e um tempo de vida controlado. Compare as duas soluções antes de escolher.'''),
('Como justificar a decisão', '''Pergunte: qual é o escopo da unicidade? quem cria e encerra? é permitido ter duas configurações em um teste? o estado pode mudar? há concorrência? Escrever essas respostas revela se a restrição ajuda ou apenas facilita um acesso global.

Nos testes confira identidade, preservação da primeira inicialização e efeito compartilhado de uma alteração. Depois implemente a alternativa injetada e compare isolamento. Dominar um padrão inclui reconhecer situações em que outra solução é mais adequada.''')],
'''class Configuracao:
    """Singleton didático: processo único, sem concorrência nem subclasses."""
    _instancia = None
    def __new__(cls, tema="claro"):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
        return cls._instancia
    def __init__(self, tema="claro"):
        if getattr(self, "_inicializada", False):
            return
        self.tema = tema
        self._inicializada = True
''',[
('mesma_instancia','a, b = Configuracao(), Configuracao()\nprint(a is b)','True'),
('inicializar_uma_vez','a = Configuracao("claro")\nb = Configuracao("escuro")\nprint(a.tema, b.tema)','claro claro'),
('efeito_compartilhado','a, b = Configuracao(), Configuracao()\na.tema = "escuro"\nprint(b.tema)','escuro'),
('alternativa_injetada','class ConfiguracaoComum:\n    def __init__(self, tema):\n        self.tema = tema\n\na = ConfiguracaoComum("claro")\nb = ConfiguracaoComum("escuro")\nprint(a is b, a.tema, b.tema)','False claro escuro'),
('compartilhar_sem_singleton','class Servico:\n    def __init__(self, config):\n        self.config = config\n\nconfig = {"tema": "claro"}\na, b = Servico(config), Servico(config)\nprint(a.config is b.config)','True'),
('testar_politica','a = Configuracao("claro")\na.tema = "escuro"\nb = Configuracao("claro")\nassert b is a and b.tema == "escuro"\nprint("Identidade e inicialização preservadas")','Identidade e inicialização preservadas')],
[('Inicialização repetida','Remova a proteção de __init__ em uma cópia e mostre o problema. Depois corrija.','Segunda chamada não deve apagar configuração anterior na versão correta.'),('Compartilhamento explícito','Entregue a mesma configuração comum a dois serviços, sem Singleton.','Mesmo objeto compartilhado por decisão de montagem.'),('Isolamento de teste','Monte dois serviços com configurações independentes e altere apenas uma.','O segundo preserva seu valor inicial.')],
'Singleton de um processo garante unicidade entre vários processos?', 'Não. O escopo do exemplo é o processo; outros processos têm memória e instâncias próprias.')
t['extra_tasks']=[('Ordem dos testes','Escreva dois testes que compartilham configuração e demonstre a dependência de ordem; depois isole o estado.','Passam independentemente após a correção.'),('Duas lojas','Modele configurações diferentes para Centro e Norte usando injeção.','Alteração em uma loja não afeta a outra.'),('Instância ou nome','Compare variável global de classe comum com Singleton e chamadas adicionais à classe.','Nome global sozinho não impede outra instância.'),('Análise de escolha','Explique se usaria Singleton para fretes que variam por pedido. Apresente uma alternativa executável.','Estratégias por pedido podem coexistir sem estado global.')]

t=reuse('10_objetos_e_json','16_objetos_e_json')
section(t,'Persistência como colaboração substituível', '''O domínio deve validar produto e preço; o adaptador transforma dados; um repositório pode cuidar do armazenamento. Um serviço que depende de salvar e buscar pode receber um repositório em memória durante o teste e outro de arquivo na aplicação. Essa divisão retoma a inversão de dependência num problema diferente do frete.

Não faça Produto abrir automaticamente um arquivo no construtor. Uma instância precisa poder ser criada e testada sem infraestrutura. Mantenha os erros separados: texto malformado, registro incompleto, valor de domínio inválido e falha de leitura têm causas e tratamentos distintos.''')
section(t,'Arquivo com destino explícito', '''Ao ligar ao disco, escolha uma pasta de saída e encoding UTF-8. with fecha o recurso mesmo se o bloco falhar; json.dump escreve dados simples e json.load lê. Antes de substituir um arquivo existente, pense na política de preservação. Os exemplos de arquivo do pacote usam diretório temporário isolado, removido ao terminar.

Fechar o arquivo não equivale a uma transação de múltiplos registros nem resolve concorrência. Em uma operação que precisa alterar dois saldos persistentemente, a garantia precisa vir da estratégia de armazenamento. O exemplo em memória não deve prometer recuperação após falha de energia.''')
section(t,'Versão de dados e reconstrução', '''Uma mudança de campos exige decidir como ler documentos antigos. Um campo versao pode orientar um adaptador específico, enquanto o objeto reconstruído continua passando pelas regras atuais. Não restaure __dict__ indiscriminadamente nem importe nomes de classes indicados pelo documento.

Teste ida e volta pelos campos, não pela identidade em memória. Outra instância com mesmo nome e preço pode representar o mesmo dado recuperado. Inclua documentos inválidos nos testes e mantenha o arquivo original quando a leitura falhar.''')
run(t,'arquivo_temporario','from pathlib import Path\nfrom tempfile import TemporaryDirectory\n\nwith TemporaryDirectory() as pasta:\n    caminho = Path(pasta) / "produto.json"\n    with caminho.open("w", encoding="utf-8") as arquivo:\n        json.dump(para_registro(Produto("Creme", 1200)), arquivo, ensure_ascii=False)\n    with caminho.open(encoding="utf-8") as arquivo:\n        p = do_registro(json.load(arquivo))\n    print(p.nome, p.preco_centavos)','Creme 1200')
run(t,'sintaxe_invalida','try:\n    json.loads("{nome: Creme}")\nexcept json.JSONDecodeError:\n    print("Texto JSON malformado")','Texto JSON malformado')
run(t,'ida_e_volta','a = Produto("Creme", 1200)\nb = do_registro(json.loads(json.dumps(para_registro(a))))\nassert a is not b\nprint(a.nome == b.nome, a.preco_centavos == b.preco_centavos, a is b)','True True False')
t['extra_tasks']=[('Repositório em memória','Crie salvar(codigo, produto) e buscar(codigo), devolvendo dados por contrato explícito.','Dois códigos independentes; ausência tratada; teste sem disco.'),('Erro de sintaxe e domínio','Trate separadamente JSON malformado e preço negativo em JSON válido.','Mensagens distintas e nenhum produto inválido entregue.'),('Versão de registro','Acrescente versao=1 ao documento e recuse versão desconhecida antes de reconstruir.','Versão 1 aceita; 99 recusada sem interpretar campos arbitrariamente.'),('Integrar sem acoplar','Injete repositório num serviço de catálogo e teste com memória.','Regra não importa Path ou json; adaptador concentra detalhes.')]

t=reuse('12_projeto_integrado','17_projeto_integrado','Projeto integrado: reposição e contratos')
section(t,'Uma entrega por incremento', '''Organize o trabalho em cinco entregas pequenas. Primeiro modele posições válidas. Depois transfira e teste conservação. Em seguida receba colaboradores por contrato. Só então acrescente eventos e adaptação JSON. Por último revise nomes, responsabilidades e testes de integração.

Cada entrega deve ter um cenário observável e um critério de conclusão. “As duas posições continuam intactas quando a quantidade é inválida” é um critério verificável. “O sistema ficou orientado a objetos” não permite localizar um erro nem avaliar o comportamento.''')
section(t,'Padrões entram onde existe variação', '''Uma política de autorização ou custo pode ser Strategy; uma fábrica pode escolher a implementação no ponto de entrada; observadores podem acompanhar transferências confirmadas. O serviço coordena o caso de uso e recebe os colaboradores. Não é necessário usar Singleton: posições de lojas diferentes precisam coexistir.

O projeto não ganha qualidade por contar padrões. Para cada padrão usado, registre problema, alternativas e teste que evidencia o benefício. Se uma função simples atende à criação, não force uma hierarquia de Factory Method. Se ninguém acompanha eventos, um histórico explícito pode bastar.''')
section(t,'O que confirmar antes e depois', '''Antes da operação, confira posições distintas, quantidade inteira positiva, saldo suficiente e qualquer regra de identidade do produto que acrescentar ao modelo. Depois, confira saldos, conservação da soma e registro de sucesso. Uma recusa não deve produzir evento de transferência concluída.

O exemplo base representa posições do mesmo produto por hipótese. Se generalizar para vários produtos, acrescente código do produto às posições e recuse transferir entre códigos diferentes. Essa regra deve ser implementada e testada; não pode ser inferida só porque os objetos têm saldo.''')
section(t,'Uma suíte com unittest', '''Crie um TestCase com um novo par de posições em cada teste. Use assertEqual para saldos e assertRaises para recusas. Inclua retirada total, quantidade zero, negativa, booleana, saldo insuficiente e mesma instância nos dois papéis. Verifique os dois saldos em cada recusa.

Um teste de integração acrescenta um colaborador falso de histórico e confere um único registro após sucesso. Para armazenamento, use um diretório temporário e confira os dados reconstruídos. Esses testes registram contratos e fronteiras, sem repetir todas as linhas da implementação.''')
section(t,'Leitura da arquitetura final', '''Apresente um desenho com objetos e setas, não só uma lista de classes. Marque quem cria, quem coordena, quem calcula, quem armazena e quem observa. Percorra uma transferência válida e uma recusada. O aluno precisa explicar por que o estado muda numa e permanece na outra.

Finalize com uma mudança de requisito, como outra política de custo, e mostre quais partes precisaram mudar. Essa demonstração torna encapsulamento, abstração, composição e inversão de dependência visíveis em uma situação única.''')
run(t,'mesma_posicao','a = Estoque("Centro", 8)\ntry:\n    transferir(a, a, 3)\nexcept ValueError as erro:\n    print(erro)\nprint(a.saldo)','Posições devem ser distintas\n8')
run(t,'sequencia','a, b = Estoque("Centro", 8), Estoque("Norte", 2)\ntransferir(a, b, 3)\ntransferir(b, a, 1)\nassert a.saldo + b.saldo == 10\nprint(a.saldo, b.saldo)','6 4')
run(t,'suite_do_projeto','import unittest\n\nclass TransferenciaTest(unittest.TestCase):\n    def test_sucesso(self):\n        a, b = Estoque("Centro", 8), Estoque("Norte", 2)\n        transferir(a, b, 3)\n        self.assertEqual((a.saldo, b.saldo), (5, 5))\n    def test_recusa_preserva(self):\n        a, b = Estoque("Centro", 8), Estoque("Norte", 2)\n        with self.assertRaises(ValueError):\n            transferir(a, b, 9)\n        self.assertEqual((a.saldo, b.saldo), (8, 2))\n\nsuite = unittest.defaultTestLoader.loadTestsFromTestCase(TransferenciaTest)\nresultado = unittest.TestResult()\nsuite.run(resultado)\nassert resultado.wasSuccessful()\nprint(resultado.testsRun, "testes OK")','2 testes OK')
t['extra_tasks']=[('Mais de um produto','Acrescente codigo_produto às posições e recuse transferência entre produtos diferentes.','Mesmo código permite; códigos diferentes preservam ambos os saldos.'),('Colaborador de histórico','Injete um registrador e guarde evento somente após sucesso.','Uma transferência válida gera um registro; uma recusa gera zero.'),('Política intercambiável','Injete uma política de autorização com contrato verificar(origem,destino,q).','Política que recusa impede mudanças e evento; política que aceita conserva a soma.'),('Entrega completa','Integre serviço, política, observador e adaptação JSON sem acesso a disco dentro das entidades.','Demonstre sucesso, recusa, troca de colaborador e testes independentes.')]

from depth_content import sections as depth_sections
for number, additions in depth_sections.items():
    topics[number-1]["sections"].extend(additions)

# self e métodos de instância precedem a segunda leitura sobre métodos de classe.
method_sections = topics[2]['sections']
topics[2]['sections'] = [method_sections[i] for i in [0,6,3,7,1,2,5,8,4]]
topics[2]['sections'][-1] = ('Segunda leitura: classmethod e staticmethod', topics[2]['sections'][-1][1])

# Notas específicas ligam a prática aos objetivos, sem respostas prontas nos exercícios.
for i,t in enumerate(topics,1):
    if i == 6:
        t['runs'] = [(n,c.replace('ItemPedido','LinhaPedido'),o) for n,c,o in t['runs']]
    assert len(t['runs']) == 6, (i, t['slug'],len(t['runs']))
    assert len(t['extra_tasks']) == 4
    t['number'] = i
    t['tasks'] += t['extra_tasks']
    t['questions'] = [
        (t['question'], [t['answer'], 'Sim, isso sempre acontece automaticamente, independentemente do contrato.'], 0),
        ('Ao conferir este exemplo, qual evidência é mais útil?', ['Resultado e estado observável comparados ao contrato, incluindo limites.', 'Apenas a quantidade de classes ou de linhas de código.'], 0),
    ]

legacy_map = {t.get('legacy'):t['slug'] for t in topics if t.get('legacy')}
legacy_map['05_propriedades']='05_encapsulamento'
legacy_map['11_testes_de_objetos']='17_projeto_integrado'
