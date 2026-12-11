(function(scope){
  'use strict';
  const clone=x=>JSON.parse(JSON.stringify(x));
  function intValue(v){const text=String(v).trim();if(!/^[+-]?\d+$/.test(text))throw new Error('ValueError');const n=Number(text);if(!Number.isSafeInteger(n))throw new Error('Inteiro fora da faixa didática.');return n;}
  const nativeType=v=>typeof v==='boolean'?'bool':typeof v==='string'?'str':Number.isInteger(v)?'int':'float';
  const display=(v,type)=>type==='bool'?(v?'True':'False'):type==='float'&&Number.isInteger(v)?v.toFixed(1):String(v);
  function evaluate(x,vars,types,functions){
    if(typeof x==='string'){if(x.startsWith('$')){if(!(x.slice(1) in vars))throw new Error('Nome ainda sem valor: '+x.slice(1));return vars[x.slice(1)];}return x;}
    if(!Array.isArray(x))return x;
    const [op,...a]=x,ev=y=>evaluate(y,vars,types,functions);
    if(op==='and'){const left=ev(a[0]);return left?ev(a[1]):left;}
    if(op==='or'){const left=ev(a[0]);return left||ev(a[1]);}
    if(op==='not')return !ev(a[0]);
    if(op==='int')return intValue(ev(a[0]));
    if(op==='str')return display(ev(a[0]),infer(a[0],vars,types,functions));
    if(op==='typename')return infer(a[0],vars,types,functions);
    if(op==='call'){
      const f=functions[a[0]];if(!f)throw new Error('Função desconhecida.');const args=a.slice(1);if(args.length!==f.params.length)throw new Error('Número de argumentos incompatível.');
      const local=Object.fromEntries(f.params.map((p,i)=>[p,ev(args[i])])),lt=Object.fromEntries(f.params.map((p,i)=>[p,infer(args[i],vars,types,functions)]));
      return evaluate(f.expr,local,lt,functions);
    }
    const left=ev(a[0]),right=ev(a[1]);
    if(op==='+')return left+right;if(op==='-')return left-right;if(op==='*')return left*right;
    if(op==='/'||op==='//'||op==='%'){if(right===0)throw new Error('Divisão por zero.');if(op==='/')return left/right;if(op==='//')return Math.floor(left/right);return left-Math.floor(left/right)*right;}
    if(op==='<')return left<right;if(op==='>')return left>right;if(op==='<=')return left<=right;if(op==='>=')return left>=right;
    if(op==='=='||op==='!='){const numeric=v=>typeof v==='number'||typeof v==='boolean';const eq=numeric(left)&&numeric(right)?Number(left)===Number(right):left===right;return op==='=='?eq:!eq;}
    throw new Error('Operação não prevista na simulação.');
  }
  function infer(x,vars,types,functions){
    if(typeof x==='string')return x.startsWith('$')?types[x.slice(1)]:'str';if(!Array.isArray(x))return nativeType(x);
    const [op,...a]=x;
    if(['<','>','<=','>=','==','!=','not'].includes(op))return 'bool';
    if(op==='and'||op==='or'){const left=evaluate(a[0],vars,types,functions);return infer((op==='and'?left:!left)?a[1]:a[0],vars,types,functions);}
    if(op==='int')return 'int';if(op==='str'||op==='typename')return 'str';if(op==='/')return 'float';
    if(op==='call'){const f=functions[a[0]],local={},lt={};f.params.forEach((p,i)=>{local[p]=evaluate(a[i+1],vars,types,functions);lt[p]=infer(a[i+1],vars,types,functions);});return infer(f.expr,local,lt,functions);}
    const l=infer(a[0],vars,types,functions),r=infer(a[1],vars,types,functions);return l==='str'||r==='str'?'str':l==='float'||r==='float'?'float':'int';
  }
  function trace(graph,inputs,limit=1000){
    if(!inputs||typeof inputs!=='object')throw new Error('Forneça as respostas previstas no cenário.');
    const vars={},types={},ranges={},offsets={},output=[],consumed=[],frames=[];let pc=graph.start;
    while(pc!==null&&pc!==undefined){
      if(frames.length>=limit)throw new Error('Limite de etapas: confira parada e dados suficientes.');
      const n=graph.nodes[pc];if(!n)throw new Error('Bloco ausente.');let next=n.next??null,branch=null,error=null,changed=[],call=null;
      const ev=x=>evaluate(x,vars,types,graph.functions||{}),typ=x=>infer(x,vars,types,graph.functions||{});
      try{
        if(n.op==='read'){
          const s=n.statement,key=s.inputKey||s.name,index=offsets[key]||0,queue=inputs[key]||[];
          if(!Array.isArray(queue)||index>=queue.length)throw new Error('Faltam entradas para '+key+'. Uma resposta por linha.');
          const text=String(queue[index]);if(text.length>200)throw new Error('Use respostas com até 200 caracteres.');
          offsets[key]=index+1;consumed.push([key,text]);vars[s.name]=s.type==='int'?intValue(text):text;types[s.name]=s.type;changed=[s.name];
        }else if(n.op==='set'){
          const s=n.statement,value=ev(s.expr),type=typ(s.expr);
          if(typeof value==='number'&&!Number.isFinite(value))throw new Error('Resultado fora da faixa didática.');
          if(Array.isArray(s.expr)&&s.expr[0]==='call'){
            const name=s.expr[1],f=graph.functions[name];call={name,params:Object.fromEntries(f.params.map((p,i)=>[p,ev(s.expr[i+2])])),result:value};
          }
          vars[s.name]=value;types[s.name]=type;changed=[s.name];
        }else if(n.op==='show')output.push(n.statement.values.map(x=>display(ev(x),typ(x))).join(' '));
        else if(n.op==='if'){branch=!!ev(n.expr);next=branch?n.yes:n.no;}
        else if(n.op==='forinit'){
          const start=ev(n.start),stop=ev(n.stop),step=ev(n.step);
          if(![start,stop,step].every(Number.isSafeInteger)||step===0)throw new Error('range exige inteiros e passo diferente de zero.');
          ranges[n.range]={cursor:start,stop,step};
        }else if(n.op==='forcond'){const r=ranges[pc];branch=r.step>0?r.cursor<r.stop:r.cursor>r.stop;next=branch?n.yes:n.no;}
        else if(n.op==='fornext'){const r=ranges[n.range];vars[n.name]=r.cursor;types[n.name]='int';r.cursor+=r.step;changed=[n.name];}
      }catch(e){if(e.message!=='ValueError'||!n.error)throw e;error='ValueError';next=n.error;}
      frames.push(clone({node:pc,next,branch,error,variables:vars,types,changed,output,consumed,call}));pc=next;
    }
    return frames;
  }
  const api={trace,evaluate,infer,display};if(typeof module!=='undefined'&&module.exports)module.exports=api;else scope.ALPFlowModel=api;
})(typeof window!=='undefined'?window:globalThis);
