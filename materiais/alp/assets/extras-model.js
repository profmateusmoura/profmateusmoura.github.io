/* Modelos limitados aos exemplos desta complementação. Sem eval ou execução de Python. */
(function(root,factory){const api=factory();if(typeof module==='object'&&module.exports)module.exports=api;else root.ALPExtras=api;})(typeof window==='undefined'?this:window,function(){
  'use strict';
  const copy=x=>JSON.parse(JSON.stringify(x));
  const memoryCode=['# Entrega: regra fixa desta simulação','TAXA_ENTREGA = 15.0','saldo = 8','anterior = saldo','saldo = saldo - 3','saldo = saldo + 1','print("Saldo:", saldo)','print("Anterior:", anterior)'];
  function memory(){
    const frames=[],vars={},types={},out=[];
    const save=(line,message,changed=[])=>frames.push({line,message,vars:copy(vars),types:copy(types),out:out.slice(),changed});
    save(null,'Antes da execução: nenhum nome recebeu valor.');
    save(0,'O comentário explica a regra para pessoas; não altera o estado.');
    vars.TAXA_ENTREGA=15;types.TAXA_ENTREGA='float';save(1,'MAIÚSCULAS comunicam uma convenção: este valor deve permanecer fixo.',['TAXA_ENTREGA']);
    vars.saldo=8;types.saldo='int';save(2,'O valor 8 passa a ser consultado pelo nome saldo.',['saldo']);
    vars.anterior=vars.saldo;types.anterior='int';save(3,'anterior registra o valor atual, 8; não cria uma fórmula que acompanha saldo.',['anterior']);
    vars.saldo=vars.saldo-3;save(4,'Primeiro: 8 − 3 = 5. Depois: saldo passa a referir-se a 5. anterior continua 8.',['saldo']);
    vars.saldo=vars.saldo+1;save(5,'Primeiro: 5 + 1 = 6. Depois: saldo passa a referir-se a 6.',['saldo']);
    out.push('Saldo: 6');save(6,'print consulta saldo e apresenta 6. Nenhuma variável muda.');
    out.push('Anterior: 8');save(7,'O registro anterior permanece 8, apesar das alterações em saldo.');
    frames.push({line:null,message:'Execução encerrada. Uma nova execução não recupera estes nomes automaticamente. A saída abaixo é um registro para conferência.',vars:{},types:{},out:out.slice(),changed:[],ended:true});
    return frames;
  }
  function simple(quantity){
    if(![0,3].includes(quantity))throw Error('Escolha 0 ou 3.');
    const code=[{token:'start',text:'# Início do roteiro'},{token:'prepare',text:'quantidade = '+quantity},{token:'condition',text:'if quantidade > 0:'},{token:'show',text:'    print("Conferir estoque")'},{token:'common',text:'print("Fim do atendimento")'},{token:'end',text:'# Fim do roteiro'}];
    const pseudo=[{token:'start',text:'INÍCIO'},{token:'prepare',text:'    quantidade ← '+quantity},{token:'condition',text:'    SE quantidade > 0 ENTÃO'},{token:'show',text:'        EXIBIR "Conferir estoque"'},{token:'condition',text:'    FIM SE'},{token:'common',text:'    EXIBIR "Fim do atendimento"'},{token:'end',text:'FIM'}];
    const frames=[{token:'start',out:[],message:'Início: ainda não há valor associado à quantidade.'},{token:'prepare',out:[],message:'Preparação: quantidade recebe '+quantity+'.'},{token:'condition',out:[],message:'A pergunta quantidade > 0 resulta em '+(quantity>0?'V (verdadeiro).':'F (falso).')}];
    if(quantity>0)frames.push({token:'show',out:['Conferir estoque'],message:'Somente o ramo V apresenta a orientação.'});
    frames.push({token:'common',out:quantity>0?['Conferir estoque','Fim do atendimento']:['Fim do atendimento'],message:'Os dois caminhos se encontram. Esta mensagem aparece em ambos.'});
    frames.push({token:'end',out:frames.at(-1).out.slice(),message:'Fim. Compare o percurso usando o outro valor.'});
    return {code,pseudo,frames};
  }
  const shapes=[['terminal','Terminal'],['preparation','Preparação'],['manual','Entrada manual'],['process','Processo'],['decision','Decisão'],['display','Exibição / Tela'],['subprogram','Subprograma'],['connector','Conector'],['comment','Comentário']];
  const instructions=[['start','Início'],['init','quantidade ← 0'],['read','Ler quantidade pelo teclado'],['test','quantidade > 0?'],['show','Exibir "Conferir estoque"'],['common','Exibir "Fim do atendimento"'],['end','Fim'],['wrong','quantidade ← quantidade + 100']];
  const slots=[{shape:'terminal',instruction:'start',where:'Começo do roteiro'},{shape:'preparation',instruction:'init',where:'Inicializar o dado antes da leitura'},{shape:'manual',instruction:'read',where:'Receber a resposta do operador'},{shape:'decision',instruction:'test',where:'Escolher o caminho V ou F'},{shape:'display',instruction:'show',where:'Somente no caminho V'},{shape:'display',instruction:'common',where:'Encontro dos caminhos V e F'},{shape:'terminal',instruction:'end',where:'Encerramento'}];
  function checkSlots(answers){return slots.map((s,i)=>({shape:s.shape===answers[i]?.shape,instruction:s.instruction===answers[i]?.instruction}));}
  function convert(text,type){
    const raw=String(text),s=raw.trim();
    if(type==='str')return {ok:true,value:raw,type};
    if(!['int','float'].includes(type))throw Error('Conversão desconhecida');
    if(type==='float'&&/^[+-]?(?:inf(?:inity)?|nan)$/i.test(s))return {ok:false,error:'Limite da simulação',message:'Este comparador trabalha apenas com valores finitos.'};
    const valid=type==='int'?/^[+-]?[0-9]+$/.test(s):/^[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?$/.test(s);
    if(!valid)return {ok:false,error:'ValueError',message:type==='int'?'O texto não representa um inteiro decimal.':'O texto não representa um número no formato aceito por float; use ponto decimal.'};
    const value=Number(s);
    if(!Number.isFinite(value)||Math.abs(value)>1e12)return {ok:false,error:'Limite da simulação',message:'Use valores finitos entre −1 trilhão e 1 trilhão.'};
    return {ok:true,type,value};
  }
  function format(v,type){if(type==='str')return JSON.stringify(v);if(type==='bool')return v?'True':'False';return (type==='float'&&Object.is(v,-0)?'-0':String(v))+(type==='float'&&Number.isInteger(v)?'.0':'');}
  function addition(a,b){
    if(!a.ok||!b.ok)return {ok:false,error:'Conversão pendente',message:'Corrija a entrada indicada antes de somar.'};
    if(a.type==='str'&&b.type==='str')return {ok:true,type:'str',value:a.value+b.value};
    if(a.type==='str'||b.type==='str')return {ok:false,error:'TypeError',message:'Texto e número não são somados diretamente. Escolha tipos compatíveis.'};
    const value=a.value+b.value;if(Math.abs(value)>1e12)return {ok:false,error:'Limite da simulação',message:'A soma ultrapassou o limite didático.'};
    return {ok:true,type:a.type==='float'||b.type==='float'?'float':'int',value};
  }
  function blocks(quantity=3,mode='correct'){
    if(![3,12].includes(quantity)||!['correct','logical','syntax'].includes(mode))throw Error('Cenário inválido');
    const code=[{token:'saldo',text:'saldo = 8'},{token:'quantity',text:'quantidade = '+quantity},{token:'condition',text:'if 0 < quantidade <= saldo:'},{token:'withdraw',text:'    saldo = saldo - quantidade',block:'if'},{token:'success',text:'    print("Retirada realizada")',block:'if'}];
    if(mode==='logical')code.push({token:'final',text:'    print("Saldo final:", saldo)',block:'if'});
    code.push({token:'failure',text:'else:'},{token:'failure',text:'    print("Retirada recusada")',block:'else'});
    if(mode==='correct')code.push({token:'final',text:'print("Saldo final:", saldo)'});
    if(mode==='syntax')code[3]={token:'withdraw',text:'saldo = saldo - quantidade'};
    const frames=[],vars={},out=[];const save=(token,message,changed=[])=>frames.push({token,message,vars:copy(vars),out:out.slice(),changed});
    if(mode==='syntax'){save(null,'Antes da execução, Python precisa analisar o arquivo inteiro.');save('withdraw','IndentationError: expected an indented block. A linha após if não tem recuo. Nenhuma atribuição deste arquivo foi executada.');return {code,frames,syntax:true};}
    save('start','Antes da execução.');vars.saldo=8;save('saldo','saldo recebe 8.',['saldo']);vars.quantidade=quantity;save('quantity','quantidade recebe '+quantity+'.',['quantidade']);
    const allowed=quantity>0&&quantity<=vars.saldo;save('condition','Condição: '+(allowed?'V. Entrar no bloco if.':'F. Entrar no bloco else.'));
    if(allowed){vars.saldo-=quantity;save('withdraw','A retirada altera o saldo.',['saldo']);out.push('Retirada realizada');save('success','Mensagem do bloco if.');if(mode==='logical'){out.push('Saldo final: '+vars.saldo);save('final','Esta linha está dentro de if; só aparece quando a condição é V.');}}
    else{out.push('Retirada recusada');save('failure','Mensagem do bloco else. O saldo permanece 8.');}
    if(mode==='correct'){out.push('Saldo final: '+vars.saldo);save('final','Esta linha está fora dos dois blocos: aparece após qualquer um dos caminhos.');}
    save('end',mode==='logical'&&!allowed?'Fim sem a mensagem de saldo: o código é válido, mas o recuo não atende ao requisito.':'Execução encerrada.');
    return {code,frames};
  }
  function discount(price=1200,rate=10){
    if(!Number.isInteger(price)||price<0||price>1000000||!Number.isInteger(rate)||rate<0||rate>100)throw Error('Preço e percentual fora do domínio.');
    const value=Math.floor(price*rate/100);return {price,rate,discount:value,total:price-value};
  }
  return {memory,memoryCode,simple,shapes,instructions,slots,checkSlots,convert,format,addition,blocks,discount};
});
