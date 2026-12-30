(function(scope){
  'use strict';
  const clone=x=>JSON.parse(JSON.stringify(x));
  function simulate(topic,v,mode,prompt){
    const a=v.saldo,q=v.q,other=v.outro;
    const s={refs:{},objects:[],local:null,returned:null,caller:{},stdout:[],change:null};
    const frames=[];
    let program,answer;
    function add(message,line,kind){
      const scene=clone(s);
      frames.push({message,code:program[line-1]||'# Observe o estado',line,kind,scene,
        cards:[{title:'Nomes e referências',lines:Object.entries(s.refs).map(([k,id])=>k+' → #'+id).concat(s.local?['self → #'+s.local.target]:[]).concat(['Instâncias: '+s.objects.length])},
          {title:'Estado dos objetos',lines:s.objects.length?s.objects.map(o=>'#'+o.id+' '+JSON.stringify(o.attrs)):['Nenhuma instância criada']},
          {title:'Retorno e saída',lines:[s.returned===null?'Retorno ainda não produzido':s.returned,'Terminal: '+(s.stdout.join(' | ')||'sem saída')]}]});
      s.change=null;
    }
    function construct(id,name,stock,bind,line){
      s.objects.push({id,type:topic===2?'Produto':'Estoque',attrs:{}});
      add('A chamada à classe cria a instância #'+id+'. O nome '+bind+' ainda não recebe o resultado.',line,'creation');
      s.local={method:'__init__',target:id,args:topic===2?{nome:name,estoque:stock}:{saldo:stock}};
      add('Entramos em __init__: self referencia #'+id+'. É a mesma instância, não uma cópia.',2,'call');
      const o=s.objects.at(-1);
      if(topic===2){o.attrs.nome=name;s.change={id,key:'nome',before:'não definido',after:name};add('self.nome recebe o nome nesta instância.',3,'write');}
      const key=topic===2?'estoque':'saldo';o.attrs[key]=stock;s.change={id,key,before:'não definido',after:stock};
      add('self.'+key+' recebe '+stock+'. Os atributos pertencem a #'+id+'.',topic===2?4:3,'write');
      s.local=null;s.refs[bind]=id;
      add('__init__ termina sem retorno explícito (None). A chamada à classe entrega a instância #'+id+'; '+bind+' passa a referenciá-la.',line,'binding');
    }
    if(topic===2){
      const tail=mode==='alias'?['b = a','b.estoque = '+q]:mode==='novo'?['b = Produto("Creme", '+a+')','b.estoque = '+q]:mode==='copia'?['b = copy(a)','b.estoque = '+q]:['b = a','b = Produto("Batom", '+q+')'];
      program=['class Produto:','    def __init__(self, nome, estoque):','        self.nome = nome','        self.estoque = estoque','from copy import copy','a = Produto("Creme", '+a+')',...tail,'print(a.estoque, b.estoque, a is b)'];
      add('A classe descreve a inicialização. Definir a classe ainda não cria instâncias de Produto.',1,'definition');
      construct(1,'Creme',a,'a',6);
      if(mode==='alias'||mode==='religar'){
        s.refs.b=1;add('b = a liga mais um nome a #1. Nenhum atributo foi copiado ou alterado.',7,'binding');
      }else if(mode==='novo')construct(2,'Creme',a,'b',7);
      else{
        s.objects.push({id:2,type:'Produto',attrs:clone(s.objects[0].attrs)});s.refs.b=2;
        add('copy(a) cria #2 com cópia rasa dos atributos. Neste exemplo __init__ não é chamado novamente. Os valores são texto e inteiro imutáveis.',7,'copy');
      }
      if(mode==='religar')construct(2,'Batom',q,'b',8);
      else{
        add('Antes da escrita, resolva b: a seta chega a #'+s.refs.b+'. É esse objeto que receberá o novo estoque.',8,'read');
        const o=s.objects.find(x=>x.id===s.refs.b);s.change={id:o.id,key:'estoque',before:o.attrs.estoque,after:q};o.attrs.estoque=q;
        add('A atribuição escreve o estoque de #'+o.id+'. As referências continuam apontando para os mesmos objetos.',8,'write');
      }
      answer=s.objects[0].attrs.estoque;
      const b=s.objects.find(o=>o.id===s.refs.b),same=s.refs.a===s.refs.b;
      add(same?'a e b chegam à mesma instância; a is b é True.':'a e b chegam a instâncias distintas; a is b é False, mesmo que os valores coincidam.',9,'read');
      s.stdout=[answer+' '+b.attrs.estoque+' '+(same?'True':'False')];add('Só print apresenta a saída. Compare identidade, valores e quantidade de instâncias.',9,'output');
    }else{
      const receiver=mode==='outro'?'outro':'e',query=mode==='consultar';
      const call=mode==='classe'?'Estoque.repor(e, '+q+')':receiver+'.'+(query?'disponivel':'repor')+'('+q+')';
      program=['class Estoque:','    def __init__(self, saldo):','        self.saldo = saldo','    def repor(self, quantidade):','        self.saldo += quantidade','    def disponivel(self, quantidade):','        return self.saldo >= quantidade','e = Estoque('+a+')','outro = Estoque('+other+')','r = '+call,'print(r, e.saldo, outro.saldo)'];
      add('A mesma classe define métodos para todas as instâncias. Cada uma terá seu próprio saldo.',1,'definition');
      construct(1,null,a,'e',8);construct(2,null,other,'outro',9);
      add(mode==='classe'?'A chamada explícita entrega e como primeiro argumento. Equivale a e.repor(quantidade).':'O receptor antes do ponto é '+receiver+'. Siga sua seta antes de entrar no método.',10,'read');
      const target=s.refs[receiver],o=s.objects.find(x=>x.id===target),old=o.attrs.saldo;
      s.local={method:query?'disponivel':'repor',target,args:{quantidade:q}};
      add('O quadro local recebe self → #'+target+' e quantidade = '+q+'. self não é um terceiro objeto nem um atributo.',query?6:4,'call');
      add('Lemos self.saldo = '+old+' e quantidade = '+q+'. Ler valores não modifica o saldo.',query?7:5,'read');
      if(!query){o.attrs.saldo+=q;s.change={id:target,key:'saldo',before:old,after:o.attrs.saldo};add('A soma '+old+' + '+q+' é gravada em #'+target+'. O saldo da outra instância é preservado.',5,'write');}
      s.returned=query?(old>=q?'True':'False'):'None';
      add(query?'return entrega um booleano; nenhuma escrita ocorreu.':'O método termina sem return explícito: o retorno é None, embora o saldo tenha mudado.',query?7:5,'return');
      s.local=null;s.caller.r=s.returned;
      add('A chamada terminou: self e quantidade deixam o quadro local. r recebe '+s.returned+'. Os objetos continuam acessíveis pelos nomes e e outro.',10,'binding');
      answer=s.objects[0].attrs.saldo;s.stdout=[s.caller.r+' '+answer+' '+s.objects[1].attrs.saldo];
      add('print mostra retorno e saldos separadamente. Efeito no estado e valor retornado respondem a perguntas diferentes.',11,'output');
    }
    return {frames,answer,prompt,program};
  }
  const api={simulate};if(typeof module!=='undefined'&&module.exports)module.exports=api;else scope.POOObjects=api;
})(typeof globalThis==='undefined'?this:globalThis);
