(function(){
  'use strict';
  const ns='http://www.w3.org/2000/svg';
  const el=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n;};
  function svgNode(tag,attrs,text){const n=document.createElementNS(ns,tag);for(const [k,v]of Object.entries(attrs))n.setAttribute(k,v);if(text!==undefined)n.textContent=text;return n;}
  const kinds={definition:'Definição',creation:'Nova instância',call:'Entrada no método',write:'Escrita de atributo',binding:'Ligação de nome',read:'Leitura',copy:'Cópia rasa',return:'Retorno',output:'Saída no terminal'};
  window.POOObjectView={render(host,result,position){
    const f=result.frames[position],s=f.scene;host.classList.add('poo-trace-host');host.replaceChildren();
    const legend=el('p','trace-legend',kinds[f.kind]+' · #1 e #2 são identificadores simbólicos de instâncias, não endereços reais. Setas representam referências; a marca “Escrita” indica atribuição nesta etapa. Em telas estreitas, deslize o diagrama para os lados.');host.append(legend);
    const layout=el('div','trace-layout'),board=el('div','trace-board'),scroll=el('div','trace-scroll');scroll.tabIndex=0;scroll.setAttribute('role','region');scroll.setAttribute('aria-label','Diagrama de referências; role horizontalmente em telas pequenas');
    const svg=svgNode('svg',{viewBox:'0 0 850 345',role:'img','aria-label':'Nomes, instâncias e quadro local nesta etapa'});
    const desc=svgNode('desc',{},Object.entries(s.refs).map(([n,id])=>n+' referencia instância '+id).join('. ')+(s.local?'. self referencia instância '+s.local.target:''));svg.append(desc);
    const defs=svgNode('defs',{}),marker=svgNode('marker',{id:'trace-arrow',viewBox:'0 0 10 10',refX:9,refY:5,markerWidth:7,markerHeight:7,orient:'auto-start-reverse'});marker.append(svgNode('path',{d:'M 0 0 L 10 5 L 0 10 z',fill:'currentColor'}));defs.append(marker);svg.append(defs);
    function text(x,y,t,cls=''){svg.append(svgNode('text',{x,y,class:cls},t));}
    function rect(x,y,w,h,cls=''){svg.append(svgNode('rect',{x,y,width:w,height:h,rx:12,class:cls}));}
    function arrow(x,y,tx,ty,local=false){svg.append(svgNode('path',{d:`M ${x} ${y} C ${(x+tx)/2} ${y}, ${(x+tx)/2} ${ty}, ${tx} ${ty}`,class:local?'trace-link local':'trace-link','marker-end':'url(#trace-arrow)'}));}
    text(15,26,'NOMES NO PROGRAMA','trace-heading');text(290,26,'INSTÂNCIAS','trace-heading');text(600,26,'QUADRO LOCAL','trace-heading');
    const refs=Object.entries(s.refs);
    refs.forEach(([name,id],i)=>{const y=70+i*100;rect(15,y,130,56);text(32,y+34,name,'trace-name');arrow(145,y+28,285,78+(id-1)*150);});
    if(!refs.length)text(15,90,'Nenhum nome ligado');
    for(const o of s.objects){const y=48+(o.id-1)*150;rect(285,y,280,130,'trace-instance');text(300,y+27,'#'+o.id+' · '+o.type,'trace-name');
      const entries=Object.entries(o.attrs);if(!entries.length)text(300,y+60,'atributos ainda não definidos');
      entries.forEach(([k,v],i)=>{const changed=s.change?.id===o.id&&s.change.key===k;text(300,y+60+i*31,k+' = '+JSON.stringify(v),changed?'trace-written':'');});
    }
    rect(600,48,235,220,s.local?'trace-local':'trace-inactive');
    if(s.local){text(615,78,s.local.method+'(...)','trace-name');text(615,116,'self');arrow(605,110,568,78+(s.local.target-1)*150,true);Object.entries(s.local.args).forEach(([k,v],i)=>text(615,150+i*28,k+' = '+JSON.stringify(v)));}
    else {text(615,85,'Sem chamada ativa');text(615,116,'self não está em uso');}
    scroll.append(svg);board.append(scroll);
    const change=el('p','trace-change',s.change?'Escrita em #'+s.change.id+'.'+s.change.key+': '+JSON.stringify(s.change.before)+' → '+JSON.stringify(s.change.after):'Nenhuma escrita de atributo nesta etapa.');board.append(change);
    const summary=el('details','trace-summary'),sum=el('summary','','Ler o estado em texto');summary.append(sum);
    for(const c of f.cards)summary.append(el('p','',c.title+': '+c.lines.join('; ')));board.append(summary);
    const output=el('div','trace-results');
    const results=result.program[0]==='class Produto:'?[['Instâncias de Produto',String(s.objects.length)],['Identidade de a e b',s.refs.a&&s.refs.b?(s.refs.a===s.refs.b?'a is b → True':'a is b → False'):'Aguarde a ligação dos dois nomes']]:[['Retorno observado do método',s.returned===null?'Ainda não produzido':s.returned],['Variável r no programa',Object.hasOwn(s.caller,'r')?s.caller.r:'Ainda não atribuída']];results.push(['Terminal',s.stdout.join('\n')||'Sem saída até print()']);
    for(const [label,value]of results){const cell=el('div','trace-result');cell.append(el('strong','',label),el('pre','',value));output.append(cell);}board.append(output);
    const code=el('div','trace-program');code.append(el('strong','','Python · linha destacada em execução'));
    const pre=el('pre');result.program.forEach((line,i)=>{const row=el('span','trace-line'+(i+1===f.line?' active':''));row.dataset.line=String(i+1);if(i+1===f.line)row.setAttribute('aria-current','step');row.append(el('span','trace-line-number',String(i+1).padStart(2,'0')),el('code','',line));pre.append(row);});code.append(pre);
    const copy=el('button','','Copiar programa completo');copy.type='button';copy.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(result.program.join('\n')+'\n');copy.textContent='Código copiado';}catch{copy.textContent='Código selecionado: use Ctrl+C';const raw=el('textarea','trace-copy-source');raw.value=result.program.join('\n')+'\n';raw.setAttribute('aria-label','Código Python para copiar');code.append(raw);raw.focus();raw.select();}});code.append(copy);
    layout.append(board,code);host.append(layout);
  }};
})();
