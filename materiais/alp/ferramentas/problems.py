"""Problemas progressivos. Um mesmo roteiro gera Python, fluxograma e simulação."""
def read(name,typ='int',prompt=None):return dict(kind='read',name=name,type=typ,prompt=prompt or name.replace('_',' ').capitalize()+': ')
def setv(name,value):return dict(kind='set',name=name,expr=value)
def show(*values):return dict(kind='show',values=list(values))
def test(condition,yes,no=None):return dict(kind='if',expr=condition,yes=yes,no=no or [])
def loop(condition,body):return dict(kind='while',expr=condition,body=body)
def counted(name,start,stop,body,step=1):return dict(kind='for',name=name,start=start,stop=stop,step=step,body=body)
def attempt(body,handler):return dict(kind='try',body=body,handler=handler)
def e(op,*values):return [op,*values]
def scenario(title,values):return dict(title=title,inputs={k:(v if isinstance(v,list) else [v]) for k,v in values.items()})
problems=[]
def add(n,chapter,title,statement,domain,body,scenarios,computational,retoma=None,functions=None,python_chapter=None):
    problems.append(dict(id=f'F{n:02}',chapter=chapter,python_chapter=python_chapter or max(3,chapter),title=title,statement=statement,domain=domain,body=body,scenarios=scenarios,computational=computational,retoma=retoma or [],functions=functions or {}))

add(1,1,'Um atendimento compreensível',
'As Lojas Blue precisam de um aviso com três linhas, nesta ordem: Lojas Blue; Atendimento aberto; Aguarde sua vez. Descreva a tarefa sem citar comandos Python. Identifique o objetivo e a saída; depois represente a sequência com início, exibição e fim.',
'Mensagens fixas; não há entrada pelo teclado, cálculo ou decisão.',
[show('Lojas Blue'),show('Atendimento aberto'),show('Aguarde sua vez')],
[scenario('Aviso inicial',{}),scenario('Repetir a mesma tarefa',{})],
'Decomponha a comunicação em três ações observáveis. Avalie se inverter a ordem preserva o propósito.')
add(2,1,'Organizar a expedição',
'Um operador segue quatro orientações: Separar produto; Conferir etiqueta; Embalar produto; Encaminhar retirada. O programa apenas exibe as orientações em ordem, não executa nem confirma as ações físicas. Escreva um algoritmo que comunique o procedimento.',
'Quatro mensagens fixas; distinguir orientação exibida de ação realizada no mundo.',
[show('Separar produto'),show('Conferir etiqueta'),show('Embalar produto'),show('Encaminhar retirada')],
[scenario('Roteiro completo',{}),scenario('Nova execução',{})],
'Abstração: representar a comunicação do procedimento sem fingir que o computador embalou o produto.',retoma=['F01'])
add(3,2,'Planejar o subtotal',
'Um item custa 1200 centavos e foram solicitadas 3 unidades. Planeje uma solução que receba preço e quantidade, calcule o subtotal e o exiba. No caderno, indique as unidades e represente separadamente entrada manual, processamento e saída na tela.',
'Preço inteiro não negativo em centavos; quantidade inteira positiva. A validação dessas precondições não faz parte deste primeiro roteiro.',
[read('preco'),read('quantidade'),setv('subtotal',e('*','$preco','$quantidade')),show('Subtotal:','$subtotal')],
[scenario('Três unidades',{'preco':1200,'quantidade':3}),scenario('Uma unidade',{'preco':1200,'quantidade':1}),scenario('Preço zero',{'preco':0,'quantidade':2})],
'Decomposição: separar o recebimento dos dois dados, o cálculo e a apresentação. O plano será implementado após estudar operações.',python_chapter=5)
add(4,2,'Planejar caixas e sobras',
'Há 17 unidades para distribuir em caixas de capacidade 5. Receba os dois valores e mostre quantas caixas completas podem ser formadas e quantas unidades sobram. Represente as duas perguntas do cálculo em blocos separados.',
'Quantidade inteira não negativa; capacidade inteira positiva. Não aceitar capacidade zero neste roteiro.',
[read('unidades'),read('capacidade'),setv('caixas',e('//','$unidades','$capacidade')),setv('sobras',e('%','$unidades','$capacidade')),show('Caixas:','$caixas'),show('Sobras:','$sobras')],
[scenario('Com sobra',{'unidades':17,'capacidade':5}),scenario('Sem sobra',{'unidades':15,'capacidade':5}),scenario('Nenhuma unidade',{'unidades':0,'capacidade':5})],
'Reconhecimento de padrões: a mesma estrutura resolve caixas, pacotes e grupos, desde que as unidades e o domínio sejam compatíveis.',retoma=['F03'],python_chapter=5)
add(5,3,'Saldo atual e fotografia anterior',
'Associe 8 ao nome saldo, guarde esse valor em anterior, depois associe 5 a saldo. Exiba saldo e anterior. No teste de mesa registre cada atribuição; a primeira associação não é uma fórmula que se recalcula automaticamente.',
'Valores fixos inteiros; sem entrada pelo teclado nem aritmética.',
[setv('saldo',8),setv('anterior','$saldo'),setv('saldo',5),show('Saldo:','$saldo'),show('Anterior:','$anterior')],
[scenario('Reatribuição',{}),scenario('Recomeçar do início',{})],
'Rastreamento: registrar o valor de cada nome em cada instante, sem deduzir mudanças que nenhuma instrução realizou.',retoma=['F01'])
add(6,3,'Número e texto com a mesma aparência',
'Guarde o número inteiro 18 em quantidade e o texto 18 em etiqueta. Exiba o valor e o nome do tipo de cada um. Explique por que a aparência da saída não é suficiente para identificar o tipo.',
'Dois valores fixos, um int e um str. Não há cálculo ou conversão.',
[setv('quantidade',18),setv('etiqueta','18'),show('$quantidade',e('typename','$quantidade')),show('$etiqueta',e('typename','$etiqueta'))],
[scenario('Tipos diferentes',{}),scenario('Mesmo roteiro',{})],
'Abstração de dados: distinguir significado, representação e aparência. Classificar apenas pela forma impressa pode levar a uma conclusão errada.')
add(7,4,'Atendimento pelo nome',
'Solicite nome e unidade de atendimento e exiba as duas respostas com rótulos claros. Separe o texto da pergunta, a resposta recebida e a apresentação final. Não suponha que duas palavras em uma linha respondem a duas leituras.',
'Duas linhas de texto; acentos e espaços são permitidos. Sem conversão numérica.',
[read('nome','str'),read('unidade','str'),show('Cliente:','$nome'),show('Unidade:','$unidade')],
[scenario('Ana no Centro',{'nome':'Ana','unidade':'Centro'}),scenario('Nome com espaço',{'nome':'Ana Clara','unidade':'Norte'})],
'Decomponha cada interação em pergunta, resposta e uso do dado. Identifique quem produziu cada texto visto no terminal.',retoma=['F01'])
add(8,4,'Uma quantidade digitada',
'Leia a quantidade solicitada, converta o texto recebido para inteiro e apresente o valor e seu tipo. Desenhe a entrada manual e a conversão como ações diferentes, mesmo que depois apareçam próximas no código.',
'Texto que representa inteiro não negativo. Textos malformados serão tratados no caderno de validação.',
[read('texto','str'),setv('quantidade',e('int','$texto')),show('Quantidade:','$quantidade'),show('Tipo:',e('typename','$quantidade'))],
[scenario('Oito unidades',{'texto':'8'}),scenario('Quantidade zero',{'texto':'0'}),scenario('Espaços externos',{'texto':' 12 '})],
'Abstração: caracteres recebidos e valor numérico convertido são representações diferentes; explicite a transformação.',retoma=['F06'])
add(9,5,'O troco da compra',
'Receba preço em centavos, quantidade e valor pago. Calcule subtotal e troco e apresente ambos. O problema garante que o pagamento cobre a compra; depois compare com uma versão que verifica essa condição.',
'Preço não negativo, quantidade positiva e pago >= preço × quantidade, todos inteiros.',
[read('preco'),read('quantidade'),read('pago'),setv('subtotal',e('*','$preco','$quantidade')),setv('troco',e('-','$pago','$subtotal')),show('Subtotal:','$subtotal'),show('Troco:','$troco')],
[scenario('Com troco',{'preco':1200,'quantidade':3,'pago':4000}),scenario('Pagamento exato',{'preco':1200,'quantidade':3,'pago':3600})],
'Decomposição em etapas dependentes: o cálculo de troco usa um resultado intermediário, o subtotal.',retoma=['F03'])
add(10,5,'Do lote às caixas',
'Retome o plano de caixas e sobras. Implemente a distribuição e confira a relação caixas × capacidade + sobras = unidades. Explique por que uma divisão real não responde sozinha às duas perguntas.',
'Unidades inteiras não negativas e capacidade inteira positiva.',
[read('unidades'),read('capacidade'),setv('caixas',e('//','$unidades','$capacidade')),setv('sobras',e('%','$unidades','$capacidade')),setv('reconstruido',e('+',e('*','$caixas','$capacidade'),'$sobras')),show('Caixas:','$caixas'),show('Sobras:','$sobras'),show('Reconstruído:','$reconstruido')],
[scenario('Dezessete em caixas de cinco',{'unidades':17,'capacidade':5}),scenario('Lote menor que uma caixa',{'unidades':3,'capacidade':5}),scenario('Lote exato',{'unidades':20,'capacidade':5})],
'Reconhecimento de padrão e verificação: reconstrua a quantidade inicial a partir dos resultados.',retoma=['F04'])
add(11,6,'Uma retirada seria permitida?',
'Receba saldo e quantidade e calcule uma resposta booleana: a quantidade é positiva e não excede o saldo? Exiba True ou False, sem modificar o estoque e sem usar decisão ainda.',
'Saldo inteiro não negativo; quantidade inteira, incluindo zero e valores negativos para investigar o contrato.',
[read('saldo'),read('quantidade'),setv('permitida',e('and',e('>','$quantidade',0),e('<=','$quantidade','$saldo'))),show('Permitida:','$permitida'),show('Saldo preservado:','$saldo')],
[scenario('Dentro do saldo',{'saldo':8,'quantidade':3}),scenario('Quantidade zero',{'saldo':8,'quantidade':0}),scenario('Acima do saldo',{'saldo':8,'quantidade':9})],
'Abstração de uma regra: transformar uma frase com duas exigências numa expressão cujo resultado possa ser verificado.',retoma=['F08'])
add(12,6,'Investigar a regra de frete',
'Uma compra tem direito a frete grátis quando o subtotal é pelo menos 10000 centavos ou quando a retirada ocorre na loja. Calcule e exiba a elegibilidade, sem calcular total nem escolher mensagens por if.',
'Subtotal inteiro não negativo; retirada recebe o texto sim ou nao, em minúsculas.',
[read('subtotal'),read('retirada','str'),setv('gratis',e('or',e('>=','$subtotal',10000),e('==','$retirada','sim'))),show('Frete grátis:','$gratis')],
[scenario('Abaixo do limite',{'subtotal':9999,'retirada':'nao'}),scenario('No limite',{'subtotal':10000,'retirada':'nao'}),scenario('Retirada na loja',{'subtotal':2000,'retirada':'sim'})],
'Generalização: a regra combina alternativas; teste cada motivo isoladamente e o caso em que nenhum vale.',retoma=['F03'])
add(13,7,'Retirar sem tornar o saldo negativo',
'Receba saldo e quantidade. Se a quantidade for positiva e couber no saldo, efetue a retirada e exiba o saldo restante. Caso contrário, exiba Retirada recusada e mantenha o saldo. Exiba o saldo final em ambos os caminhos.',
'Saldo inteiro não negativo; quantidade inteira. Retirada total é permitida.',
[read('saldo'),read('quantidade'),test(e('and',e('>','$quantidade',0),e('<=','$quantidade','$saldo')),[setv('saldo',e('-','$saldo','$quantidade')),show('Retirada realizada')],[show('Retirada recusada')]),show('Saldo final:','$saldo')],
[scenario('Retirada comum',{'saldo':8,'quantidade':3}),scenario('Retirada total',{'saldo':8,'quantidade':8}),scenario('Recusa',{'saldo':8,'quantidade':9})],
'Refinamento: a condição de F11 passa a escolher entre atualizar e preservar estado.',retoma=['F11','F05'])
add(14,7,'Separar lotes pares e ímpares',
'Leia a quantidade de unidades e informe se ela é par ou ímpar. Mostre o caminho escolhido no fluxograma e explique o papel do resto da divisão por dois.',
'Quantidade inteira não negativa, incluindo zero.',
[read('quantidade'),test(e('==',e('%','$quantidade',2),0),[show('Par')],[show('Ímpar')])],
[scenario('Par',{'quantidade':8}),scenario('Ímpar',{'quantidade':7}),scenario('Zero',{'quantidade':0})],
'Reconhecer padrão: a propriedade depende do resto, não de enumerar todos os números pares.',retoma=['F10'])
add(15,8,'Três situações de estoque',
'Classifique um saldo: zero significa Sem estoque; de 1 a 4 significa Estoque baixo; 5 ou mais significa Estoque suficiente. Escolha uma única mensagem por execução. Investigue o efeito de testar a faixa geral antes do zero.',
'Saldo inteiro não negativo.',
[read('saldo'),test(e('==','$saldo',0),[show('Sem estoque')],[test(e('<','$saldo',5),[show('Estoque baixo')],[show('Estoque suficiente')])])],
[scenario('Zerado',{'saldo':0}),scenario('Último valor baixo',{'saldo':4}),scenario('Fronteira suficiente',{'saldo':5})],
'Decomposição de uma classificação: construir faixas exclusivas e conferir seus limites.',retoma=['F13'])
add(16,8,'Frete por região',
'Receba a região: Centro custa 500 centavos, Norte custa 800 e Retirada custa zero. Para qualquer outro texto, informe Região desconhecida. Escreva os caminhos e compare depois as versões com if/elif e match/case.',
'Textos comparados exatamente, com a primeira letra maiúscula. Opção desconhecida não recebe tarifa padrão.',
[read('regiao','str'),test(e('==','$regiao','Centro'),[show('Frete:',500)],[test(e('==','$regiao','Norte'),[show('Frete:',800)],[test(e('==','$regiao','Retirada'),[show('Frete:',0)],[show('Região desconhecida')])])])],
[scenario('Centro',{'regiao':'Centro'}),scenario('Retirada',{'regiao':'Retirada'}),scenario('Outra região',{'regiao':'Sul'})],
'Abstração e representação: o mesmo conjunto de alternativas pode ter mais de uma escrita, preservando o contrato.',retoma=['F12'])
add(17,9,'Etiquetas com while',
'Leia um limite não negativo e exiba as etiquetas de 1 até ele usando while. Registre valor inicial, condição e atualização. Com limite zero, nenhuma etiqueta deve ser exibida.',
'Limite inteiro entre 0 e 20 para a demonstração.',
[read('limite'),setv('etiqueta',1),loop(e('<=','$etiqueta','$limite'),[show('Etiqueta:','$etiqueta'),setv('etiqueta',e('+','$etiqueta',1))])],
[scenario('Três etiquetas',{'limite':3}),scenario('Uma etiqueta',{'limite':1}),scenario('Nenhuma etiqueta',{'limite':0})],
'Reconhecimento de repetição e prova de progresso: cada volta aproxima o estado da condição de saída.',retoma=['F02'])
add(18,9,'Reposição por pequenas entregas',
'Uma posição recebe duas unidades por entrega até alcançar ou ultrapassar o mínimo. Leia saldo e mínimo, mostre o saldo após cada reposição e o saldo final. Antes de executar, descubra se o laço pode não começar.',
'Saldo e mínimo inteiros não negativos, até 20. Cada entrega acrescenta exatamente 2.',
[read('saldo'),read('minimo'),loop(e('<','$saldo','$minimo'),[setv('saldo',e('+','$saldo',2)),show('Após entrega:','$saldo')]),show('Saldo final:','$saldo')],
[scenario('Três entregas',{'saldo':2,'minimo':8}),scenario('Já suficiente',{'saldo':8,'minimo':8}),scenario('Ultrapassar o mínimo',{'saldo':3,'minimo':8})],
'Avaliação: atingir uma meta mínima não exige igualdade exata; a condição precisa refletir essa regra.',retoma=['F15'])
add(19,10,'Etiquetas com for',
'Produza as mesmas etiquetas de F17 usando for e range. Receba limite e exiba de 1 até ele, incluindo-o. Compare saídas e estados intermediários das duas representações.',
'Limite inteiro entre 0 e 20. O fim de range fica de fora.',
[read('limite'),counted('etiqueta',1,e('+','$limite',1),[show('Etiqueta:','$etiqueta')])],
[scenario('Três etiquetas',{'limite':3}),scenario('Uma etiqueta',{'limite':1}),scenario('Nenhuma etiqueta',{'limite':0})],
'Generalização: duas estruturas podem representar o mesmo percurso; justifique início e limite exclusivo.',retoma=['F17'])
add(20,10,'Conferência em contagem regressiva',
'Leia o número de volumes e exiba uma contagem desse número até 1. Ao terminar, exiba Conferência encerrada. Zero produz somente a mensagem final.',
'Quantidade inteira entre 0 e 20; range com passo -1.',
[read('volumes'),counted('restantes','$volumes',0,[show('Restam:','$restantes')],-1),show('Conferência encerrada')],
[scenario('Três volumes',{'volumes':3}),scenario('Um volume',{'volumes':1}),scenario('Sem volumes',{'volumes':0})],
'Reconhecimento de padrão: contagem tem direção; adapte início, comparação implícita e passo.',retoma=['F19'])
add(21,11,'Um lote terminado por sentinela',
'Leia quantidades positivas até receber 0. O zero encerra e não entra no total nem na contagem. Exiba total, quantidade de leituras úteis e média; se não houver leitura útil, informe Nenhum item.',
'Inteiros não negativos; a sequência deve terminar em 0. Até 12 leituras na demonstração.',
[setv('total',0),setv('contagem',0),read('quantidade'),loop(e('!=','$quantidade',0),[setv('total',e('+','$total','$quantidade')),setv('contagem',e('+','$contagem',1)),read('quantidade')]),show('Total:','$total'),show('Contagem:','$contagem'),test(e('>','$contagem',0),[setv('media',e('/','$total','$contagem')),show('Média:','$media')],[show('Nenhum item')])],
[scenario('Duas leituras úteis',{'quantidade':[4,8,0]}),scenario('Somente sentinela',{'quantidade':[0]}),scenario('Uma leitura útil',{'quantidade':[5,0]})],
'Abstração: distinguir dado de controle e dado a acumular. O teste anterior à soma impede incluir a sentinela.',retoma=['F17'])
add(22,11,'O maior lote observado',
'Leia o número de lotes e depois uma quantidade para cada um. Exiba a maior quantidade. O conjunto sempre contém pelo menos um lote; quantidades são não negativas. Mostre quando o recorde é atualizado e quando é preservado.',
'Número de lotes entre 1 e 8; quantidades inteiras não negativas.',
[read('lotes'),setv('maior',0),counted('indice',0,'$lotes',[read('quantidade'),test(e('>','$quantidade','$maior'),[setv('maior','$quantidade')])]),show('Maior:','$maior')],
[scenario('Recorde no meio',{'lotes':3,'quantidade':[2,8,5]}),scenario('Um lote zero',{'lotes':1,'quantidade':[0]}),scenario('Empate',{'lotes':3,'quantidade':[5,5,5]})],
'Padrão de seleção: manter apenas o melhor valor visto, sem guardar toda a sequência em uma coleção.',retoma=['F20'])
add(23,12,'Insistir até receber um inteiro positivo',
'Leia uma quantidade como texto e repita até receber inteiro maior que zero. Texto malformado deve produzir Digite um inteiro; inteiro não positivo deve produzir Use valor positivo. Somente a entrada aceita é exibida como quantidade final.',
'Sequência de textos terminada por um inteiro positivo; até 10 tentativas na demonstração.',
[setv('valida',False),loop(e('not','$valida'),[read('texto','str'),attempt([setv('quantidade',e('int','$texto')),test(e('>','$quantidade',0),[setv('valida',True)],[show('Use valor positivo')])],[show('Digite um inteiro')])]),show('Quantidade:','$quantidade')],
[scenario('Texto, zero e acerto',{'texto':['abc','0','3']}),scenario('Acerto na primeira',{'texto':['2']}),scenario('Negativo e acerto',{'texto':['-1','4']})],
'Refinamento: a precondição de F08 passa a ser verificada por um algoritmo com novas tentativas e causas distintas de recusa.',retoma=['F08'])
add(24,12,'Um menu que permanece aberto',
'Com saldo inicial 8, repita um menu: opção 1 consulta o saldo, opção 0 encerra, qualquer outra opção informa Opção inválida. A opção é texto. Não confunda escolher uma alternativa com repetir o atendimento.',
'Sequência de opções textuais terminada por 0; até 10 opções na demonstração.',
[setv('saldo',8),setv('opcao',''),loop(e('!=','$opcao','0'),[read('opcao','str'),test(e('==','$opcao','1'),[show('Saldo:','$saldo')],[test(e('==','$opcao','0'),[show('Atendimento encerrado')],[show('Opção inválida')])])])],
[scenario('Erro, consulta e saída',{'opcao':['x','1','0']}),scenario('Sair imediatamente',{'opcao':['0']}),scenario('Duas consultas',{'opcao':['1','1','0']})],
'Decomposição: uma estrutura mantém o menu; outra seleciona a ação. São responsabilidades diferentes.',retoma=['F16','F17'])
add(25,13,'Uma função para subtotal',
'Defina subtotal(preco, quantidade) que devolve o produto dos argumentos sem ler teclado nem imprimir. No programa principal, leia os dados, chame a função e exiba o retorno. No desenho, use o símbolo de subprograma para a chamada.',
'Preço inteiro não negativo em centavos e quantidade inteira positiva.',
[read('preco'),read('quantidade'),setv('valor',e('call','subtotal','$preco','$quantidade')),show('Subtotal:','$valor')],
[scenario('Três unidades',{'preco':1200,'quantidade':3}),scenario('Uma unidade',{'preco':800,'quantidade':1}),scenario('Preço zero',{'preco':0,'quantidade':2})],
'Decomposição e generalização: separar cálculo puro de interação e reutilizar a mesma função com outros argumentos.',retoma=['F03','F09'],functions={'subtotal':dict(params=['preco','quantidade'],expr=e('*','$preco','$quantidade'))})
add(26,13,'Uma função responde à regra de retirada',
'Defina pode_retirar(saldo, quantidade), retornando bool conforme F11. A função não modifica saldo e não imprime. Faça duas chamadas por execução: a quantidade solicitada e outra uma unidade acima do saldo.',
'Saldo inteiro não negativo; quantidade inteira.',
[read('saldo'),read('quantidade'),setv('permitida',e('call','pode_retirar','$saldo','$quantidade')),setv('acima',e('call','pode_retirar','$saldo',e('+','$saldo',1))),show('Solicitada:','$permitida'),show('Acima do saldo:','$acima'),show('Saldo:','$saldo')],
[scenario('Solicitação aceita',{'saldo':8,'quantidade':3}),scenario('Solicitação zero',{'saldo':8,'quantidade':0}),scenario('Saldo zerado',{'saldo':0,'quantidade':1})],
'Abstração de contrato: o chamador conhece entradas e resposta, sem duplicar a expressão em vários lugares.',retoma=['F11','F13'],functions={'pode_retirar':dict(params=['saldo','quantidade'],expr=e('and',e('>','$quantidade',0),e('<=','$quantidade','$saldo')))})
add(27,14,'Coordenar uma cotação',
'Leia preço, quantidade e frete em centavos. Separe três funções: subtotal calcula o item; total_com_frete combina subtotal e frete; mensagem transforma o total em texto. O programa principal coordena as chamadas e imprime uma vez.',
'Preço e frete inteiros não negativos; quantidade inteira positiva.',
[read('preco'),read('quantidade'),read('frete'),setv('parcial',e('call','subtotal','$preco','$quantidade')),setv('total',e('call','total_com_frete','$parcial','$frete')),setv('texto',e('call','mensagem','$total')),show('$texto')],
[scenario('Compra com frete',{'preco':1200,'quantidade':3,'frete':500}),scenario('Sem frete',{'preco':1200,'quantidade':3,'frete':0})],
'Decomposição: cada retorno alimenta a próxima etapa; o fluxo de dados conecta responsabilidades pequenas.',retoma=['F25','F12'],functions={'subtotal':dict(params=['preco','quantidade'],expr=e('*','$preco','$quantidade')),'total_com_frete':dict(params=['subtotal','frete'],expr=e('+','$subtotal','$frete')),'mensagem':dict(params=['total'],expr=e('+','Total: ',e('str','$total')))})
add(28,14,'Relatório de vários itens',
'Leia a quantidade de itens; para cada um leia preço e quantidade. Reutilize subtotal para calcular cada linha e acumule o total. Exiba subtotal por item e total geral. O fluxo de repetição pertence ao coordenador, não à função de multiplicação.',
'Número de itens entre 0 e 6; preços inteiros não negativos e quantidades positivas.',
[read('itens'),setv('total',0),counted('indice',0,'$itens',[read('preco'),read('quantidade'),setv('parcial',e('call','subtotal','$preco','$quantidade')),setv('total',e('+','$total','$parcial')),show('Item:','$parcial')]),show('Total:','$total')],
[scenario('Dois itens',{'itens':2,'preco':[1000,500],'quantidade':[2,3]}),scenario('Sem itens',{'itens':0,'preco':[],'quantidade':[]}),scenario('Um item',{'itens':1,'preco':[800],'quantidade':[1]})],
'Reconhecer padrão: repetir uma transformação já testada e acumular seus resultados, sem duplicar a fórmula.',retoma=['F21','F25','F27'],functions={'subtotal':dict(params=['preco','quantidade'],expr=e('*','$preco','$quantidade'))})
add(29,15,'Somar os dígitos de uma etiqueta',
'Receba um código inteiro não negativo e some seus dígitos usando resto e divisão inteira, sem converter o código em texto. Preserve o valor original para exibir código e soma ao final. Para zero, a soma é zero.',
'Código inteiro entre 0 e 999999.',
[read('codigo'),setv('restante','$codigo'),setv('soma',0),loop(e('>','$restante',0),[setv('digito',e('%','$restante',10)),setv('soma',e('+','$soma','$digito')),setv('restante',e('//','$restante',10))]),show('Código:','$codigo'),show('Soma:','$soma')],
[scenario('Código 1203',{'codigo':1203}),scenario('Zero',{'codigo':0}),scenario('Um dígito',{'codigo':7})],
'Abstração e padrão: cada volta resolve o mesmo subproblema para uma parte menor do número.',retoma=['F10','F21'])
add(30,15,'Agrupar dois lotes por uma medida comum',
'Receba dois tamanhos positivos de lote e calcule o máximo divisor comum pelo algoritmo de Euclides. Em cada volta, obtenha o resto, substitua os valores e mostre o estado. Termine quando o segundo valor for zero.',
'Dois inteiros positivos até 999. Exibir o MDC ao terminar.',
[read('a'),read('b'),loop(e('!=','$b',0),[setv('resto',e('%','$a','$b')),setv('a','$b'),setv('b','$resto'),show('Estado:','$a','$b')]),show('MDC:','$a')],
[scenario('Dezoito e doze',{'a':18,'b':12}),scenario('Coprimos',{'a':7,'b':5}),scenario('Valores iguais',{'a':8,'b':8})],
'Avaliação e progresso: explicar por que as substituições preservam a pergunta e reduzem o problema.',retoma=['F05','F10'])
add(31,16,'Atendimento com várias retiradas',
'Inicie saldo em 8. Repita opções: 1 pede uma quantidade e tenta retirar; 0 encerra; outra opção informa erro. Use pode_retirar como função e preserve saldo após recusa. Exiba saldo após cada tentativa e ao encerrar.',
'Opções textuais terminadas por 0; quantidades inteiras. A conversão numérica tem entrada válida; acrescente tratamento de texto malformado como extensão.',
[setv('saldo',8),setv('opcao',''),loop(e('!=','$opcao','0'),[read('opcao','str'),test(e('==','$opcao','1'),[read('quantidade'),test(e('call','pode_retirar','$saldo','$quantidade'),[setv('saldo',e('-','$saldo','$quantidade')),show('Retirada realizada')],[show('Retirada recusada')]),show('Saldo:','$saldo')],[test(e('==','$opcao','0'),[show('Encerrando')],[show('Opção inválida')])])]),show('Saldo final:','$saldo')],
[scenario('Aceita, recusa, encerra',{'opcao':['1','1','0'],'quantidade':[3,9]}),scenario('Sair sem retirar',{'opcao':['0'],'quantidade':[]}),scenario('Retirada total',{'opcao':['1','0'],'quantidade':[8]})],
'Integrar: separar repetição do atendimento, decisão da opção, regra da retirada e mudança de estado.',retoma=['F13','F24','F26'],functions={'pode_retirar':dict(params=['saldo','quantidade'],expr=e('and',e('>','$quantidade',0),e('<=','$quantidade','$saldo')))})
add(32,16,'Fechar a compra e conferir a regra',
'Leia quantos itens há na compra e acumule os subtotais usando uma função. Compra vazia não paga frete. Para compra não vazia, subtotal de pelo menos 10000 tem frete zero; abaixo disso, frete 500. Exiba subtotal, frete e total. Planeje cenários nas fronteiras.',
'Número de itens entre 0 e 6; preços inteiros não negativos e quantidades positivas.',
[read('itens'),setv('subtotal_compra',0),counted('indice',0,'$itens',[read('preco'),read('quantidade'),setv('parcial',e('call','subtotal','$preco','$quantidade')),setv('subtotal_compra',e('+','$subtotal_compra','$parcial'))]),test(e('==','$itens',0),[setv('frete',0)],[test(e('>=','$subtotal_compra',10000),[setv('frete',0)],[setv('frete',500)])]),setv('total',e('+','$subtotal_compra','$frete')),show('Subtotal:','$subtotal_compra'),show('Frete:','$frete'),show('Total:','$total')],
[scenario('No limite grátis',{'itens':2,'preco':[2000,3000],'quantidade':[2,2]}),scenario('Abaixo do limite',{'itens':1,'preco':[1200],'quantidade':[3]}),scenario('Compra vazia',{'itens':0,'preco':[],'quantidade':[]})],
'Verificar o modelo completo: casos comuns, vazios e de fronteira precisam produzir resultados coerentes em papel, simulação e Python.',retoma=['F12','F25','F28'],functions={'subtotal':dict(params=['preco','quantidade'],expr=e('*','$preco','$quantidade'))})

assert len(problems)==32
