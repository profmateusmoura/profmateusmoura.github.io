(function (scope) {
  'use strict';
  // changed sinaliza ênfase visual; não afirma que houve mutação do objeto.
  const box = (title, lines, changed = false) => ({title, lines: lines.map(String), changed});
  const frame = (message, code, cards) => ({message, code, cards});
  const valid = (x, min=0) => Number.isInteger(x) && x>=min;
  const config = {
    1: {title:'Uma retirada, três decisões', fields:[['saldo','Saldo inicial',8],['q','Quantidade solicitada',3]], modes:[['retirar','Retirar'],['consultar','Apenas consultar']], prompt:'Qual será o saldo final?'},
    2: {title:'Nomes e caixas de objetos',fields:[['saldo','Saldo inicial de a',8],['q','Novo saldo por b',3]],modes:[['alias','b = a'],['novo','b = Produto com os mesmos valores']],prompt:'Qual saldo a mostrará ao final?'},
    3: {title:'Retorno e efeito são caixas diferentes',fields:[['saldo','Saldo inicial',2],['q','Quantidade',3]],modes:[['repor','repor(q)'],['consultar','disponivel(q)']],prompt:'Qual saldo fica armazenado?'},
    4: {title:'Nome removido e recurso fechado',fields:[],modes:[['alias','a e b referem-se ao mesmo objeto'],['normal','with termina normalmente'],['erro','with termina por exceção']],prompt:'Quantas referências nomeadas ficam após del a (modo referências)? Nos modos with, quantos recursos ficam abertos?'},
    5: {title:'A porta de entrada protege a regra',fields:[['saldo','Preço atual em centavos',2490],['q','Novo preço',-1]],modes:[['setter','Usar setter'],['direto','Alterar atributo interno diretamente']],prompt:'Qual preço será observado ao final?'},
    6: {title:'Preço capturado ou consulta viva?',fields:[['saldo','Preço na inclusão (centavos)',1000],['q','Quantidade do item',2],['novo','Novo preço do catálogo',1500]],modes:[['captura','Capturar preço no item'],['vivo','Consultar catálogo a cada subtotal']],prompt:'Qual subtotal o item produzirá?'},
    7: {title:'Identidade e igualdade em duas perguntas',fields:[['saldo','Código de a',1],['q','Código de b',1]],modes:[['novo','Duas etiquetas: nome Creme'],['alias','b = a; código de b informado é ignorado']],prompt:'Quantos objetos existem ao final?'},
    8: {title:'Uma chamada atravessa a hierarquia',fields:[],modes:[['padrao','Entrega'],['expressa','EntregaExpressa'],['incompativel','Versão defeituosa: devolve texto']],prompt:'Qual prazo numérico é devolvido? Use -1 para implementação incompatível.'},
    9: {title:'O cliente pede uma capacidade',fields:[['saldo','Subtotal em centavos',2000],['q','Frete promocional em centavos',200]],modes:[['fixo','FreteFixo: 500'],['retirada','Retirada: 0'],['promo','Promocional: valor informado']],prompt:'Qual total o cliente recebe?'},
    10: {title:'Contrato de forma e contrato de significado',fields:[['saldo','Valor devolvido (centavos)',500]],modes:[['base','Tentar instanciar base abstrata'],['incompleta','Subclasse sem implementação'],['concreta','Subclasse que implementa o método']],prompt:'O objeto é criado? Digite 1 para sim e 0 para não.'},
    11: {title:'Setas de conhecimento e chamadas',fields:[['saldo','Subtotal em centavos',2000],['q','Valor do colaborador de teste',123]],modes:[['acoplado','Acoplado: cria FreteFixo de 500'],['injetado','Injetado: recebe CalculadoraFrete']],prompt:'Qual total será calculado?'},
    12: {title:'Troque a peça, conserve o contexto',fields:[['saldo','Subtotal em centavos',2000],['q','Frete fixo em centavos',500]],modes:[['fixo','FreteFixo'],['retirada','Retirada']],prompt:'Qual total a cotação produzirá?'},
    13: {title:'Quem escolhe e quem constrói?',fields:[['saldo','Subtotal em centavos',2000],['q','Frete fixo em centavos',500]],modes:[['simples','Fábrica simples: fixo'],['retirada','Fábrica simples: retirada'],['method','Factory Method: CotadorRetirada'],['erro','Fábrica: opção desconhecida']],prompt:'Qual total será produzido? Use -1 quando a criação é recusada.'},
    14: {title:'Caixas de entrada dos observadores',fields:[['saldo','Saldo inicial',8],['q','Quantidade retirada',3]],modes:[['dois','Tela e histórico inscritos'],['cancelar','Cancelar tela antes do evento'],['falha','Tela falha; histórico continua']],prompt:'Quantas notificações serão recebidas com sucesso?'},
    15: {title:'Duas chamadas, uma ou duas instâncias?',fields:[],modes:[['singleton','Singleton com inicialização protegida'],['comum','Configuração comum independente'],['injetado','Mesmo objeto injetado em dois serviços']],prompt:'Quantos objetos de configuração existem?'},
    16: {title:'Objeto → registro → texto → novo objeto',fields:[['saldo','Preço em centavos',1200]],modes:[['valido','Registro com nome Creme e preço informado'],['ausente','Registro sem preço'],['sintaxe','Texto JSON malformado']],prompt:'Quantos produtos válidos são reconstruídos?'},
    17: {title:'Transferência com conservação',fields:[['saldo','Saldo na origem',8],['destino','Saldo no destino',2],['q','Quantidade',3]],modes:[['distintos','Posições distintas'],['mesmo','Mesma posição nos dois papéis']],prompt:'Qual saldo fica na origem?'},
  };
  function simulate(topic, input={}) {
    const conf=config[topic]; if(!conf) throw new Error('Caderno desconhecido');
    const v=Object.fromEntries(conf.fields.map(([key,,def])=>[key, input[key]===undefined?def:Number(input[key])]));
    const mode=input.mode||conf.modes[0][0];
    if (!conf.modes.some(x=>x[0]===mode) || Object.values(v).some(x=>!Number.isFinite(x)||!Number.isInteger(x)||Math.abs(x)>1000000)) throw new Error('Use inteiros entre -1000000 e 1000000 e uma opção válida.');
    const a=v.saldo, q=v.q; let frames=[], answer;
    const add=(m,c,b)=>frames.push(frame(m,c,b));
    if(topic===1) {
      if(!valid(a))throw new Error('Saldo inicial deve ser não negativo.');
      const ok=valid(q,1)&&q<=a, end=mode==='consultar'||!ok?a:a-q; answer=end;
      add('Estado antes do pedido. A regra pertence à operação de retirada.','produto = {"estoque": saldo}',[box('Produto',['estoque = '+a]),box('Pedido',['quantidade = '+q])]);
      add(mode==='consultar'?'Consulta não autoriza escrita.':ok?'Quantidade e saldo permitem a retirada.':'Pedido recusado antes de modificar.','validar quantidade e saldo',[box('Validação',[mode==='consultar'?'somente leitura':ok?'aceito':'recusado'],true),box('Produto',['estoque = '+a])]);
      add('Observe o saldo e compare com o contrato.',mode==='retirar'&&ok?'produto["estoque"] -= quantidade':'estado preservado',[box('Produto',['estoque = '+end],end!==a),box('Efeito',[end===a?'nenhuma escrita':'retirada aplicada'])]);
    } else if(topic===2) {
      answer=mode==='alias'?q:a;
      add('Um nome aponta a uma instância.','a = Produto("Creme", saldo)',[box('Referência a',['a → objeto #1']),box('Objeto #1',['estoque = '+a])]);
      add(mode==='alias'?'b recebe outra referência ao mesmo objeto.':'O construtor cria outro objeto com valores inicialmente iguais.',mode==='alias'?'b = a':'b = Produto("Creme", saldo)',[box('Setas',[mode==='alias'?'a → #1 ← b':'a → #1; b → #2']),box('Objetos',[mode==='alias'?'uma instância':'duas instâncias'],true)]);
      add('A atribuição age sobre o objeto apontado por b.','b.estoque = novo_saldo',[box('Leitura por a',['estoque = '+answer],mode==='alias'),box('Leitura por b',['estoque = '+q],true),box('Identidade',['a is b = '+(mode==='alias'?'True':'False')])]);
    } else if(topic===3) {
      if(!valid(a)||!valid(q,1))throw new Error('Use saldo não negativo e quantidade positiva.');
      answer=mode==='repor'?a+q:a;
      add('A chamada fornece esta instância a self.','e = Estoque(saldo)',[box('Instância',['saldo = '+a]),box('Argumento',['quantidade = '+q])]);
      add(mode==='repor'?'Comando altera o objeto e retorna None.':'Consulta devolve bool e preserva o saldo.',mode==='repor'?'retorno = e.repor(q)':'retorno = e.disponivel(q)',[box('self → e',['saldo = '+answer],mode==='repor'),box('Retorno',[mode==='repor'?'None':a>=q?'True':'False'],true)]);
      add('Retorno e estado devem ser conferidos separadamente.','print(retorno, e.saldo)',[box('Estado posterior',['saldo = '+answer]),box('Efeito',[mode==='repor'?'escrita':'somente leitura'])]);
    } else if(topic===4) {
      answer=mode==='alias'?1:0;
      if(mode==='alias') {
        add('Duas referências mantêm uma instância alcançável.','a = Produto("Creme", 4); b = a',[box('Referências',['a → #1 ← b']),box('Objeto #1',['saldo = 4'])]);
        add('del remove o nome a; b continua válido.','del a',[box('Referências',['b → #1'],true),box('Objeto #1',['saldo = 4; ainda acessível'])]);
        add('Não existe promessa de finalização causada por remover só um nome.','print(b.saldo)',[box('Saída',['4']),box('Referências restantes',['1'])]);
      } else {
        add('Entrar no bloco abre um recurso de texto em memória.','with StringIO() as fluxo:',[box('Recurso',['closed = False']),box('Bloco',['em execução'])]);
        add(mode==='erro'?'O bloco levanta ValueError.':'O bloco termina normalmente.',mode==='erro'?'raise ValueError("interrupção")':'fluxo.write("Blue")',[box('Bloco',[mode==='erro'?'exceção pendente':'concluído'],true),box('Recurso',['ainda aberto até a saída'])]);
        add('A saída do with fecha o recurso; a exceção, se houver, continua para tratamento.','__exit__ / close',[box('Recurso',['closed = True'],true),box('Resultado',[mode==='erro'?'ValueError tratado fora do bloco':'saída normal'])]);
      }
    } else if(topic===5) {
      if(!valid(a))throw new Error('Preço inicial deve ser não negativo.');
      const ok=mode==='direto'||valid(q); answer=ok?q:a;
      add('A instância começa num estado válido.','p = Produto(preco)',[box('Produto',['_preco_centavos = '+a])]);
      add(mode==='direto'?'Acesso interno contorna o setter: a convenção não é uma barreira de segurança.':ok?'Setter aceita o inteiro não negativo.':'Setter recusa antes de substituir.',mode==='direto'?'p._preco_centavos = novo':'p.preco_centavos = novo',[box('Caminho',[mode==='direto'?'acesso interno':'interface pública'],true),box('Validação',[ok?'escrita realizada':'ValueError'])]);
      add('O resultado mostra por que o contrato precisa orientar o uso.','print(p.preco_centavos)',[box('Preço observado',[answer+' centavos'],ok),box('Invariante',[answer>=0?'preservada':'violada pelo acesso interno'])]);
    } else if(topic===6) {
      if(!valid(a)||!valid(q,1)||!valid(v.novo))throw new Error('Preços não negativos e quantidade positiva.');
      answer=(mode==='captura'?a:v.novo)*q;
      add('Item guarda quantidade e referência ao produto.','item = LinhaPedido(produto, quantidade)',[box('Produto',['preço = '+a]),box('Item',['produto → catálogo','q = '+q,'preço capturado = '+a])]);
      add('Alterar catálogo não reescreve automaticamente os valores copiados.','produto.preco_centavos = novo',[box('Produto',['preço = '+v.novo],true),box('Item',['preço capturado = '+a])]);
      add(mode==='captura'?'Subtotal usa a fotografia da inclusão.':'Nesta versão alternativa o subtotal consulta o preço atual.',mode==='captura'?'quantidade * preco_aplicado':'quantidade * produto.preco_centavos',[box('Cálculo',[q+' × '+(mode==='captura'?a:v.novo)]),box('Subtotal',[answer+' centavos'],true)]);
    } else if(topic===7) {
      answer=mode==='alias'?1:2;
      add('A etiqueta é um valor com código e nome.','a = Etiqueta(codigo_a, "Creme")',[box('a → #1',['código = '+a,'nome = Creme'])]);
      add(mode==='alias'?'Sem segunda construção; código informado para b não é utilizado.':'Nova construção cria outra identidade.',mode==='alias'?'b = a':'b = Etiqueta(codigo_b, "Creme")',[box('Referências',[mode==='alias'?'a → #1 ← b':'a → #1; b → #2']),box('Quantidade de objetos',[answer],true)]);
      add('== compara campos neste modelo; is compara identidade.','print(a == b, a is b)',[box('Igualdade',['a == b = '+(mode==='alias'||a===q?'True':'False')]),box('Identidade',['a is b = '+(mode==='alias'?'True':'False')],true)]);
    } else if(topic===8) {
      answer=mode==='padrao'?5:mode==='expressa'?2:-1;
      add('O cliente pede prazo_dias sem conhecer um caso especial.','entrega.prazo_dias()',[box('Cliente',['precisa de dias inteiros positivos']),box('Objeto',[mode==='padrao'?'Entrega':mode==='expressa'?'EntregaExpressa':'EntregaDefeituosa'])]);
      add('Python encontra o método correspondente na classe do objeto.','despachar método',[box('Método selecionado',[mode==='padrao'?'Entrega.prazo_dias':mode==='expressa'?'EntregaExpressa.prazo_dias':'versão que retorna texto'],true)]);
      add(mode==='incompativel'?'Mesmo nome não basta: retorno textual viola contrato.':'O subtipo mantém a capacidade esperada.','conferir tipo e significado',[box('Retorno',[mode==='incompativel'?'"dois dias"':answer+' dias'],true),box('Contrato',[mode==='incompativel'?'incompatível':'válido'])]);
    } else if([9,11,12,13].includes(topic)) {
      if(!valid(a)||!valid(q))throw new Error('Subtotal e valor devem ser não negativos.');
      const fail=topic===13&&mode==='erro';
      const frete=topic===9?(mode==='fixo'?500:mode==='retirada'?0:q):topic===11?(mode==='acoplado'?500:q):topic===12?(mode==='fixo'?q:0):(mode==='simples'?q:0);
      answer=fail?-1:a+frete;
      const detail=topic===11?(mode==='acoplado'?'Orcamento → FreteFixo (concreto)':'Orcamento → CalculadoraFrete ← implementação'):topic===13?(mode==='method'?'Cotador.cotar → self.criar_frete()':'opção → criar_frete(opção)'):'contexto → calcular_centavos ← estratégia';
      add('Identifique quem escolhe a implementação e quem usa o resultado.','montar colaboradores',[box('Subtotal',[a+' centavos']),box('Dependência / criação',[detail])]);
      add(fail?'Opção desconhecida é recusada na fronteira.':topic===13&&mode==='method'?'A subclasse especializa o método de criação.':'O colaborador oferece a capacidade combinada.',fail?'raise ValueError("Opção desconhecida")':'frete.calcular_centavos()',[box('Resultado da escolha',[fail?'nenhum frete criado':'frete = '+frete],true)]);
      add(fail?'Cliente não recebe um objeto inválido.':'Cliente combina valores na mesma unidade.',fail?'total não calculado':'subtotal + frete',[box('Total',[fail?'não produzido':answer+' centavos'],true),box('Decisão',[topic===11?'injeção é mecanismo; inversão organiza as dependências':topic===13?'fábrica simples e Factory Method têm estruturas distintas':'comportamento substituível'])]);
    } else if(topic===10) {
      const created=mode==='concreta'; answer=Number(created);
      add('A base declara a operação necessária.','class Frete(ABC): @abstractmethod ...',[box('Contrato',['calcular_centavos → int não negativo'])]);
      add(created?'Método implementado permite instanciar.':'Ainda há método abstrato; criação recusada.','tentar criar a classe selecionada',[box('Construção',[created?'instância criada':'TypeError'],true)]);
      add(created?'Agora confira a semântica, separadamente da existência do método.':'O cliente não chega a chamar o método.',created?'validar retorno':'nenhum objeto concreto',[box('Valor',[created?a+' centavos':'não calculado']),box('Contrato de significado',[!created?'não avaliado':valid(a)?'válido':'inválido: preço negativo'],true)]);
    } else if(topic===14) {
      if(!valid(a))throw new Error('Saldo inicial não negativo.');
      const ok=valid(q,1)&&q<=a; answer=ok?(mode==='dois'?2:1):0;
      add('Cada observador tem sua própria caixa de entrada.','assinar(tela); assinar(historico)',[box('Publicador',['saldo = '+a,'inscritos = '+(mode==='cancelar'?'histórico':'tela, histórico')]),box('Tela',['0 mensagens']),box('Histórico',['0 mensagens'])]);
      add(ok?'Valida, altera e prepara evento antes/depois.':'Recusa antes de alterar e não publica sucesso.',ok?'saldo -= q; evento = {antes, depois}':'raise ValueError',[box('Estoque',['saldo = '+(ok?a-q:a)],ok),box('Evento',[ok?a+' → '+(a-q):'nenhum'])]);
      add(ok?'Distribuição síncrona na ordem de inscrição; falha de tela não impede histórico.':'Nenhum observador é chamado.',ok?'for observador in tuple(inscritos): ...':'preservar estado',[box('Tela',[!ok?'0 mensagens':mode==='dois'?'1 mensagem':mode==='cancelar'?'0: inscrição cancelada':'falhou: RuntimeError'],ok&&mode==='dois'),box('Histórico',[ok?'1 mensagem':'0 mensagens'],ok),box('Sucessos / falhas',[answer+' notificações',ok&&mode==='falha'?'1 erro registrado':'0 erros'])]);
    } else if(topic===15) {
      answer=mode==='comum'?2:1;
      add('Primeira configuração usa tema claro.','a = Configuracao("claro")',[box('Configuração #1',['tema = claro']),box('Referência',['a → #1'])]);
      add(mode==='singleton'?'__new__ devolve a mesma instância; __init__ protegido mantém o primeiro tema.':mode==='comum'?'Outra construção cria outra instância com tema escuro.':'A montagem entrega a mesma instância aos dois serviços.',mode==='singleton'?'b = Configuracao("escuro")':mode==='comum'?'b = ConfiguracaoComum("escuro")':'servico_b.config = servico_a.config',[box('Referências',[answer===1?'a → #1 ← b':'a → #1; b → #2']),box('Instâncias',[answer],true)]);
      add('Observe quem enxerga uma alteração posterior.','a.tema = "azul"',[box('Tema por a',['azul'],true),box('Tema por b',[answer===1?'azul':'escuro'],answer===1),box('Política',[mode==='injetado'?'classe permite outras instâncias; montagem compartilha':mode==='singleton'?'criação restringida neste processo':'objetos independentes'])]);
    } else if(topic===16) {
      const ok=mode==='valido'&&valid(a); answer=Number(ok);
      add('Texto externo não é uma instância de Produto.','texto → json.loads',[box('Entrada',[mode==='sintaxe'?'{nome: Creme}':mode==='ausente'?'nome=Creme; preço ausente':'nome=Creme; preço='+a])]);
      add(mode==='sintaxe'?'Falha de sintaxe: nenhuma representação foi produzida.':'Leitura produz dados simples; isso ainda não valida o domínio.','json.loads(texto)',[box('Decodificação',[mode==='sintaxe'?'JSONDecodeError':'dicionário de campos'],true)]);
      add(ok?'Adaptador chama o construtor e produz outra instância válida.':'Erro de leitura, estrutura ou valor impede reconstrução.',ok?'do_registro → Produto(nome, preco)':'recusar entrada',[box('Reconstrução',[ok?'Produto #2: Creme, '+a:mode==='sintaxe'?'sem objeto':mode==='ausente'?'ValueError: registro incompleto':'ValueError: preço inválido'],true),box('Identidade',[ok?'novo objeto; valores preservados':'nenhum produto entregue'])]);
    } else if(topic===17) {
      if(!valid(a)||!valid(v.destino))throw new Error('Saldos iniciais não negativos.');
      const ok=mode==='distintos'&&valid(q,1)&&q<=a, end=ok?a-q:a; answer=end;
      add('As posições devem representar o mesmo produto; cada uma pertence a uma unidade.','origem, destino = posições',[box('Origem',['saldo = '+a]),box('Destino',[mode==='mesmo'?'mesma referência da origem':'saldo = '+v.destino]),box('Pedido',['q = '+q])]);
      add(ok?'Todas as condições são aprovadas antes da escrita.':'Recusa: posições iguais ou quantidade incompatível.','validar posições, quantidade e saldo',[box('Validação',[ok?'aceita':'recusada'],true),box('Estado',['nenhuma mudança ainda'])]);
      add(ok?'Alterar as duas posições conserva a soma.':'Ambas as posições permanecem como antes; sem evento de sucesso.',ok?'origem -= q; destino += q':'preservar posições',[box('Origem',['saldo = '+end],ok),box('Destino',['saldo = '+(mode==='mesmo'?end:ok?v.destino+q:v.destino)],ok),box('Conservação',[mode==='mesmo'?'uma posição; não some duas vezes':a+v.destino+' antes = '+(end+(ok?v.destino+q:v.destino))+' depois'])]);
    }
    return {frames, answer, prompt:conf.prompt};
  }
  const api={config,simulate};
  if(typeof module!=='undefined'&&module.exports)module.exports=api;else scope.POOLabs=api;
})(typeof window!=='undefined'?window:globalThis);
