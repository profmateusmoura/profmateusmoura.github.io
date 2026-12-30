(() => {
  'use strict';
  const M=window.AOCExt,lab=document.querySelector('[data-alu-steps]');
  if(!M||!lab)return;
  const $=selector=>lab.querySelector(selector),field=name=>$(`[name="${name}"]`);
  const el=(tag,text,cls)=>{const n=document.createElement(tag);if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n;};
  const svg=(tag,attrs={},text)=>{const n=document.createElementNS('http://www.w3.org/2000/svg',tag);Object.entries(attrs).forEach(([k,v])=>n.setAttribute(k,v));if(text!==undefined)n.textContent=text;return n;};
  const bits=(value,w)=>value.toString(2).padStart(w,'0'),sign=n=>n<0?'−'+Math.abs(n):'+'+n;
  const operationNames={AND:'AND',OR:'OR',ADD:'soma',SUB:'subtração',SLT:'SLT com sinal'};
  const examples={
    'slt-positive':['SLT',127,-1],'slt-negative':['SLT',-128,1],'slt-normal':['SLT',3,5],
    carry:['ADD',255,1],overflow:['ADD',127,1],subtract:['SUB',5,3],and:['AND',170,15],or:['OR',160,15]
  };
  let index=0,trace=null,wordWidth=0,notice='';
  function readOperand(name,w){
    const input=field(name),text=input.value.trim(),n=Number(text),min=-(2**(w-1)),max=2**w-1;
    const valid=text!==''&&Number.isInteger(n)&&n>=min&&n<=max;
    input.setAttribute('aria-invalid',String(!valid));
    if(!valid)throw Error(`${name.toUpperCase()}: use um inteiro entre ${min} e ${max} para ${w} bits.`);
    return n<0?n+2**w:n;
  }
  function makeWords(w){
    if(wordWidth===w)return;wordWidth=w;
    const host=$('[data-alu-words]');host.replaceChildren();
    for(const name of ['a','b']){
      const group=el('div',undefined,'alu-word'),head=el('div',undefined,'alu-word-head');
      head.append(el('strong',name.toUpperCase()),el('span',undefined,'alu-word-value'));
      head.lastChild.dataset.wordValue=name;group.append(head);
      const cells=el('div',undefined,'alu-word-bits');cells.style.setProperty('--alu-width',w);
      for(let i=w-1;i>=0;i--){
        const button=el('button',undefined,'alu-input-bit');button.type='button';button.dataset.operand=name;button.dataset.operandBit=i;
        button.append(el('small',i===w-1?`bit ${i} · sinal`:`bit ${i}`),el('strong','0'));
        cells.append(button);
      }
      group.append(cells);host.append(group);
    }
  }
  function updateWords(t){
    makeWords(t.w);
    for(const name of ['a','b']){
      const value=t[name];$(`[data-word-value="${name}"]`).textContent=`${sign(M.signed(value,t.w))} em C2 · ${value} sem sinal`;
      lab.querySelectorAll(`[data-operand="${name}"]`).forEach(button=>{
        const bit=Number(button.dataset.operandBit),on=(value>>bit)&1;
        button.lastChild.textContent=on;button.dataset.on=on;button.setAttribute('aria-pressed',String(Boolean(on)));
        button.setAttribute('aria-label',`Inverter ${name.toUpperCase()}${bit}: valor atual ${on}${bit===t.w-1?', bit de sinal em C2':''}`);
      });
    }
  }
  function description(t,f){
    const r=t.calculation,k=f.stage.kind,sa=M.signed(t.a,t.w),sb=M.signed(t.b,t.w),min=-(2**(t.w-1)),max=2**(t.w-1)-1;
    if(k==='setup')return t.op==='SLT'?`Pergunta: ${sign(sa)} é menor que ${sign(sb)}? Primeiro calcule A − B; a resposta final deve ocupar apenas o bit 0. Antes de avançar, faça sua previsão.`:`Vamos acompanhar ${operationNames[t.op]}. As palavras são escritas do bit ${t.w-1}, à esquerda, até o bit 0, à direita. Clique nos bits acima para experimentar.`;
    if(k==='prepare')return t.sub?`B = ${bits(t.b,t.w)} vira B′ = ${bits(t.b^(2**t.w-1),t.w)}. O +1 entra como C0 = 1. Assim, o mesmo somador calcula A + B′ + 1, isto é, A − B.`:t.logical?`${t.op} atua sobre Ai e Bi de cada coluna. Um bit não espera o carry da coluna vizinha. Avançar por coluna aqui é apenas uma maneira de observar as portas.`:'O primeiro somador recebe C0 = 0. Depois, o carry de cada célula passa à célula imediatamente à esquerda.';
    if(k==='bit'){
      const row=f.cells[f.stage.bit];
      if(t.logical)return `Bit ${row.bit}: ${row.a} ${t.op==='AND'?'E':'OU'} ${row.inputB} = ${row.selected}. As outras colunas lógicas podem ser resolvidas independentemente.`;
      const total=row.a+row.b+row.cin;
      return `Bit ${row.bit}: ${row.a} + ${row.b} + carry ${row.cin} = ${total}. Esta coluna guarda ${row.s} e envia carry ${row.cout}${row.bit===t.w-1?' para fora da palavra':` ao bit ${row.bit+1}`}.${t.op==='SLT'?' Estamos formando A − B, ainda não a resposta de SLT.':''}`;
    }
    if(k==='flags')return `C${t.w-1} = ${r.rows.at(-1).cin} entra no bit de sinal; C${t.w} = ${r.carry} sai dele. Overflow = ${r.rows.at(-1).cin} XOR ${r.carry} = ${r.overflow}. Em C2, ${sa} ${t.sub?'−':'+'} (${sb}) = ${t.sub?sa-sb:sa+sb}${r.overflow?`, fora de ${min} a ${max}.`:', que cabe na palavra.'} Cout e overflow respondem a perguntas diferentes.`;
    if(k==='raw')return `A − B produziu ${bits(r.sum,t.w)}. Seu sinal bruto é ${r.raw}, que responderia “${r.raw?'sim':'não'}”. A comparação matemática ${sa} < ${sb} responde “${r.less?'sim':'não'}”. ${r.raw===r.less?'As respostas coincidem: não houve overflow na subtração.':'O sinal engana: a subtração ultrapassou o intervalo de C2 e a palavra deu a volta.'}`;
    if(k==='correction')return `Less = sinal bruto XOR overflow = ${r.raw} XOR ${r.overflow} = ${r.less}. ${r.overflow?'XOR com 1 inverte o sinal que foi distorcido pelo overflow.':'XOR com 0 conserva o sinal, que já estava correto.'} A resposta com sinal é ${r.less?'verdadeira':'falsa'}.`;
    if(k==='less')return `O caminho selecionado envia ${f.result} ao Less do bit 0. Os outros ${t.w-1} bits recebem Less = 0.${field('slt').value==='raw'?' Você escolheu o experimento sem correção; compare a resposta com a referência corrigida.':' O fio de retorno leva uma resposta de um bit, não a palavra da subtração.'}`;
    return `Saída ${bits(f.result,t.w)}: ${t.op==='SLT'?`${f.result?'verdadeiro':'falso'} para ${sa} < ${sb}`:`${f.result} sem sinal e ${M.signed(f.result,t.w)} em C2`}. Zero = ${f.result===0?1:0}.${t.logical?' Cout e overflow pertencem ao somador paralelo e não decidem o resultado lógico.':''}${t.op==='SLT'&&f.result!==r.less?' Atenção: o modo bruto deu uma resposta incorreta neste caso.':''}`;
  }
  function drawControlPath(t,f){
    const host=$('[data-control-path]');host.replaceChildren();
    const mode=t.op==='AND'?'00':t.op==='OR'?'01':t.op==='SLT'?'11':'10';
    for(const text of [`M1 M0 = ${mode}`,`invB = ${t.sub?1:0}`,`C0 = ${t.sub?1:0}`,t.op==='SLT'?'Selecionar Less':t.logical?`Selecionar ${t.op}`:'Selecionar soma'])host.append(el('span',text,'alu-control-chip'));
    const prep=el('p',undefined,'alu-preparation');
    prep.append(el('span',t.sub?'A + B′ + 1':'A e B'),el('code',f.index===0?'Entradas ainda não preparadas':t.sub?`${bits(t.a,t.w)} + ${bits(t.b^(2**t.w-1),t.w)} + 1`:`A = ${bits(t.a,t.w)} · B = ${bits(t.b,t.w)}`));host.append(prep);
  }
  function drawCells(t,f){
    const graph=$('[data-alu-svg]'),W=t.w*112+90,H=f.lessReady&&t.op==='SLT'?304:224;
    graph.replaceChildren();graph.setAttribute('viewBox',`0 0 ${W} ${H}`);graph.style.setProperty('--alu-svg-width',W+'px');
    graph.setAttribute('aria-label',`${t.w} células. ${t.logical?'Colunas lógicas independentes.':'Carry da direita para a esquerda.'} ${f.resolved} células resolvidas de ${t.w}.`);
    const defs=svg('defs'),marker=svg('marker',{id:'alu-carry-arrow',markerWidth:7,markerHeight:7,refX:6,refY:3.5,orient:'auto'});
    marker.append(svg('path',{d:'M0 0 L7 3.5 L0 7 Z',fill:'context-stroke'}));defs.append(marker);graph.append(defs);
    const x=bit=>50+(t.w-1-bit)*112;
    const arrow=(from,to,label,known,extra='')=>{
      const group=svg('g',{class:`alu-carry ${known?'is-known':''} ${extra}`});
      group.append(svg('path',{d:`M${from} 126 H${to}`,'marker-end':'url(#alu-carry-arrow)'}),svg('text',{x:(from+to)/2,y:108,'text-anchor':'middle'},label));graph.append(group);
    };
    if(!t.logical){
      arrow(W-13,x(0)+87,`C0=${f.index>0?(t.sub?1:0):'?'}`,f.index>0);
      for(let i=0;i<t.w-1;i++)arrow(x(i)-2,x(i+1)+87,`C${i+1}=${f.cells[i].known?f.cells[i].cout:'?'}`,f.cells[i].known,f.flagsReady&&i===t.w-2?'is-sign-carry':'');
      arrow(x(t.w-1)-2,9,`C${t.w}=${f.cells.at(-1).known?t.calculation.carry:'?'}`,f.cells.at(-1).known,f.flagsReady?'is-sign-carry':'');
    }
    for(const cell of f.cells){
      const left=x(cell.bit),selectedLess=t.op==='SLT'&&f.lessReady,known=selectedLess||cell.known;
      const answer=selectedLess?(cell.bit===0?f.result:0):cell.selected;
      const group=svg('g',{class:`alu-cell ${cell.active?'is-active':known?'is-done':'is-pending'} ${cell.bit===t.w-1&&f.flagsReady?'is-sign-bit':''}`,'data-cell-bit':cell.bit,'data-state':cell.active?'active':known?'done':'pending'});
      group.append(svg('title',{},`Bit ${cell.bit}: ${known?`resultado ${answer}`:'aguardando'}${!t.logical&&cell.known?`, Cin ${cell.cin}, Cout ${cell.cout}`:''}`));
      group.append(svg('text',{x:left+42,y:25,'text-anchor':'middle',class:'alu-cell-index'},`${cell.active?'▶ ':known?'✓ ':'○ '}bit ${cell.bit}`));
      group.append(svg('text',{x:left+42,y:43,'text-anchor':'middle',class:'alu-cell-caption'},cell.bit===t.w-1?'MSB · sinal':cell.bit===0?'LSB · peso 1':`peso ${2**cell.bit}`));
      group.append(svg('rect',{x:left,y:60,width:84,height:125,rx:11}));
      group.append(svg('text',{x:left+42,y:83,'text-anchor':'middle',class:'alu-cell-data'},`A=${cell.a} ${t.sub&&f.index>0?'B′':'B'}=${t.sub&&f.index>0?cell.b:cell.inputB}`));
      group.append(svg('text',{x:left+42,y:104,'text-anchor':'middle',class:'alu-cell-caption'},selectedLess?'selecionar Less':t.logical?t.op:'somador'));
      group.append(svg('text',{x:left+42,y:135,'text-anchor':'middle',class:'alu-cell-answer'},known?answer:'?'));
      const cinKnown=f.index>0&&(cell.bit===0||cell.bit<=f.resolved);
      group.append(svg('text',{x:left+42,y:157,'text-anchor':'middle',class:'alu-cell-data'},t.logical?'independente':`Cin=${cinKnown?cell.cin:'?'}`));
      group.append(svg('text',{x:left+42,y:175,'text-anchor':'middle',class:'alu-cell-data'},t.logical?'sem esperar carry':`Cout=${cell.known?cell.cout:'?'}`));
      graph.append(group);
    }
    if(f.lessReady&&t.op==='SLT'){
      const boxX=t.w===1?14:30,boxWidth=t.w===1?174:210,rawMode=field('slt').value==='raw';
      const source=svg('g',{class:`alu-feedback-source${f.result!==t.calculation.less?' is-wrong':''}`});
      source.append(svg('title',{},rawMode?'O experimento retorna o sinal bruto do somador.':'O sinal bruto do somador do MSB passa pela XOR com overflow antes de voltar ao Less do bit 0.'));
      source.append(svg('path',{d:`M${x(t.w-1)+42} 186 V205`}),svg('rect',{x:boxX,y:205,width:boxWidth,height:30,rx:6}));
      source.append(svg('text',{x:boxX+boxWidth/2,y:225,'text-anchor':'middle'},rawMode?`sem XOR: sinal ${t.calculation.raw} → ${f.result}`:`ΣMSB ${t.calculation.raw} XOR V ${t.calculation.overflow} = ${f.result}`));
      const path=svg('path',{d:`M${boxX+boxWidth/2} 235 V265 H${x(0)+42} V186`,class:`alu-feedback${f.result!==t.calculation.less?' is-wrong':''}`,'marker-end':'url(#alu-carry-arrow)'});
      graph.append(source,path,svg('text',{x:W/2,y:291,'text-anchor':'middle',class:'alu-feedback-label'},t.w===1?`Less = ${f.result} → bit 0`:`Less = ${f.result} → bit 0; demais bits recebem 0`));
    }
    $('[data-direction]').textContent=t.logical?'Colunas independentes: AND/OR não esperam a propagação do carry.':`← O carry sai do bit 0, à direita, e segue até o bit ${t.w-1}, à esquerda.`;
  }
  function drawDetail(t,f){
    const host=$('[data-cell-detail]');host.replaceChildren();
    const label=t.logical?'Palavra lógica em construção':t.sub?'Soma interna A − B (ainda não é a saída SLT)':'Soma interna em construção';
    host.append(el('span',t.op==='SUB'?'Subtração em construção':label,'alu-kicker'));
    const word=el('code',f.cells.slice().reverse().map(row=>row.known?row.selected:'?').join(''),'alu-partial-word');word.dataset.partialWord='';host.append(word);
    if(f.stage.kind==='bit'){
      const row=f.cells[f.stage.bit],line=el('p',undefined,'alu-equation');
      if(t.logical)line.textContent=`${row.a} ${t.op==='AND'?'E':'OU'} ${row.inputB} = ${row.selected}`;
      else line.textContent=`${row.a} + ${row.b} + ${row.cin} = ${row.a+row.b+row.cin} → guarda ${row.s}, transporta ${row.cout}`;
      host.append(line);
    }
  }
  function drawOverflow(t,f){
    const host=$('[data-overflow]');host.replaceChildren();host.hidden=!f.flagsReady;
    if(!f.flagsReady)return;
    const r=t.calculation;
    host.append(el('strong',t.logical?'Flags do somador paralelo':'O que aconteceu no bit de sinal?'));
    const carries=el('div',undefined,'alu-xor-chain');
    for(const [label,value]of[[`C${t.w-1} entra no MSB`,r.rows.at(-1).cin],[`C${t.w} sai do MSB`,r.carry],['Overflow (V)',r.overflow]]){
      const item=el('div',undefined,'alu-xor-value');item.append(el('small',label),el('strong',value));carries.append(item);
      if(carries.children.length===1)carries.append(el('span','XOR','alu-operator'));else if(carries.children.length===3)carries.append(el('span','=','alu-operator'));
    }
    carries.lastChild.dataset.overflowValue=r.overflow;host.append(carries);
    if(t.op!=='SLT'||!f.rawReady)return;
    const comparison=el('div',undefined,'alu-comparison');
    for(const [label,value,correct]of[['Só o sinal bruto',r.raw,r.raw===r.less],['Referência A < B',r.less,true]]){
      const card=el('div',undefined,`alu-comparison-card ${correct?'is-correct':'is-wrong'}`);
      card.append(el('span',label),el('strong',value?'1 · sim':'0 · não'),el('small',correct?'✓ Resposta correta':'! Resposta incorreta'));
      if(label==='Só o sinal bruto')card.dataset.rawLess=r.raw;else card.dataset.referenceLess=r.less;comparison.append(card);
    }
    host.append(comparison);
    if(f.correctionReady){
      const equation=el('p',`Less corrigido = ${r.raw} XOR ${r.overflow} = ${r.less}`,'alu-corrected-equation');equation.dataset.correctedLess=r.less;host.append(equation);
      host.append(el('p',r.overflow?'O overflow inverteu a interpretação do sinal. A XOR desfaz essa inversão.':'Sem overflow, a XOR com 0 mantém a resposta do sinal.','alu-help'));
    }
  }
  function drawResult(t,f){
    const host=$('[data-alu-result]');host.replaceChildren();
    host.append(el('span','Saída selecionada da ULA','alu-kicker'));
    const word=el('output',f.outputReady?bits(f.result,t.w):'?'.repeat(t.w),'alu-final-word');word.dataset.resultWord='';host.append(word);
    if(!f.outputReady){host.append(el('p','A palavra final será montada na última etapa.','alu-help'));return;}
    const caption=t.op==='SLT'?`A < B: ${f.result?'verdadeiro':'falso'}`:`${f.result} sem sinal · ${M.signed(f.result,t.w)} em C2`;
    host.append(el('p',caption,'alu-result-caption'));
    const flags=el('div',undefined,'alu-result-flags');
    for(const text of [`Zero = ${f.result===0?1:0}`,`Cout = ${t.calculation.carry}`,`Overflow = ${t.calculation.overflow}`])flags.append(el('span',text));host.append(flags);
    if(t.op==='SLT')host.append(el('p',f.result===t.calculation.less?'✓ A saída coincide com a comparação com sinal.':'! O experimento com sinal bruto deu uma resposta errada. Selecione a ligação corrigida para comparar.',f.result===t.calculation.less?'alu-verdict is-correct':'alu-verdict is-wrong'));
    if(t.logical)host.append(el('p','Cout e overflow acima pertencem ao somador paralelo; AND/OR não dependem desses sinais.','alu-help'));
  }
  function drawTable(t,f){
    const host=$('[data-bit-table]');host.replaceChildren();const table=el('table'),head=el('thead'),tr=el('tr');
    for(const text of ['Bit','Ai',t.sub&&f.index>0?'B′i':'Bi','Cin','Soma','Cout',t.logical?t.op:'Estado']){const th=el('th',text);th.scope='col';tr.append(th);}head.append(tr);table.append(head);
    if(t.logical)table.prepend(el('caption','Cin, soma e Cout pertencem ao somador paralelo; não controlam AND/OR.'));
    const body=el('tbody');for(const row of f.cells){const tr=el('tr');
      const arithmeticKnown=t.logical?f.outputReady:row.known;
      [row.bit,row.a,t.sub&&f.index>0?row.b:row.inputB,arithmeticKnown?row.cin:'?',arithmeticKnown?row.s:'?',arithmeticKnown?row.cout:'?',t.logical?(row.known?row.selected:'?'):row.active?'Nesta etapa':row.known?'Resolvido':'Aguardando'].forEach(v=>tr.append(el('td',String(v))));body.append(tr);
    }table.append(body);host.append(table);
  }
  function centerCell(f){
    requestAnimationFrame(()=>{
      const wrap=$('.alu-diagram-scroll'),graph=$('[data-alu-svg]'),width=trace.w*112+90,left=50+(trace.w-1-f.focusBit)*112;
      const physicalWidth=graph.getBoundingClientRect().width;
      graph.style.setProperty('--alu-type-scale',Math.max(1,Math.min(1.5,width/physicalWidth)).toFixed(3));
      if(f.focusBit!==null)wrap.scrollLeft=(left+42)/width*physicalWidth-wrap.clientWidth/2;
    });
  }
  function presentationFocus(){
    if(document.fullscreenElement!==lab&&!lab.classList.contains('aoc-expanded'))return;
    requestAnimationFrame(()=>{lab.scrollTop+=($('.alu-toolbar').getBoundingClientRect().top-lab.getBoundingClientRect().top)-65;});
  }
  function render(){
    const error=$('[data-alu-error]');error.hidden=true;
    try{
      const w=Number(field('width').value),a=readOperand('a',w),b=readOperand('b',w);
      trace=M.aluTrace(a,b,w,field('operation').value);index=Math.min(index,trace.steps.length-1);
      $('.sim-title').textContent=`Abra a ULA: ${w} ${w===1?'célula':'células'}, uma operação`;
      const frame=M.aluFrame(trace,index,field('slt').value==='raw');
      lab.dataset.aluStage=frame.stage.kind;lab.dataset.aluStep=index;
      $('[data-slt-control]').hidden=trace.op!=='SLT';
      for(const name of ['a','b']){field(name).min=-(2**(w-1));field(name).max=2**w-1;}
      $('#alu-input-help').textContent=`Em ${w} bits, digite ${-(2**(w-1))} a ${2**w-1}. Valores negativos são convertidos em complemento de dois. Clique em um bit abaixo para trocá-lo.`;
      updateWords(trace);
      $('[data-step-label]').textContent=`Etapa ${index+1} de ${trace.steps.length}`;
      $('[data-stage-counter]').textContent=`ETAPA ${index+1} / ${trace.steps.length}`;
      $('[data-stage-title]').textContent=frame.stage.title;$('[data-stage-description]').textContent=description(trace,frame);
      $('[data-prev]').disabled=index===0;$('[data-next]').disabled=index===trace.steps.length-1;$('[data-finish]').disabled=frame.outputReady;
      const range=$('[data-alu-progress]');range.max=trace.steps.length-1;range.value=index;range.disabled=false;range.setAttribute('aria-valuetext',`${index+1} de ${trace.steps.length}: ${frame.stage.title}`);
      $('[data-alu-notice]').hidden=!notice;$('[data-alu-notice]').textContent=notice;
      $('[data-output]').hidden=false;$('[data-alu-words]').hidden=false;
      drawControlPath(trace,frame);drawCells(trace,frame);drawDetail(trace,frame);drawOverflow(trace,frame);drawResult(trace,frame);drawTable(trace,frame);centerCell(frame);
    }catch(e){
      error.textContent=e.message;error.hidden=false;$('[data-output]').hidden=true;$('[data-alu-words]').hidden=true;
      for(const selector of ['[data-prev]','[data-next]','[data-finish]','[data-alu-progress]'])$(selector).disabled=true;
      $('[data-stage-title]').textContent='Confira os valores de entrada';$('[data-stage-description]').textContent='Corrija o campo indicado para recomeçar a demonstração.';
    }
  }
  function loadExample(name){
    if(!examples[name])return;
    const[op,a,b]=examples[name];field('operation').value=op;field('a').value=a;field('b').value=b;field('width').value=8;field('slt').value='corrected';field('example').value=name;
    index=0;notice='';render();
  }
  $('[data-next]').addEventListener('click',()=>{index++;render();presentationFocus();});$('[data-prev]').addEventListener('click',()=>{index--;render();});
  $('[data-reset]').addEventListener('click',()=>{index=0;notice='';render();});$('[data-finish]').addEventListener('click',()=>{index=trace.steps.length-1;render();});
  $('[data-alu-progress]').addEventListener('input',event=>{index=Number(event.target.value);render();});
  lab.querySelectorAll('.alu-controls input,.alu-controls select').forEach(input=>input.addEventListener('change',()=>{
    if(input.name==='example'){if(input.value==='custom')$('.alu-settings').open=true;else loadExample(input.value);return;}
    if(input.name==='slt'){render();return;}
    index=0;notice='';field('example').value='custom';
    if(input.name==='width'){
      const w=Number(input.value),min=-(2**(w-1)),max=2**w-1;
      if(['a','b'].some(n=>!field(n).value.trim()||Number(field(n).value)<min||Number(field(n).value)>max)){
        field('a').value=2**(w-1)-1;field('b').value=field('operation').value==='SLT'?-1:1;
        notice=`Largura alterada para ${w} bits. Carregamos A=${field('a').value} e B=${field('b').value} para que o exemplo caiba na nova palavra.`;
      }
    }render();
  }));
  $('[data-alu-words]').addEventListener('click',event=>{
    const button=event.target.closest('[data-operand-bit]');if(!button||!trace)return;
    const name=button.dataset.operand,bit=Number(button.dataset.operandBit);field(name).value=trace[name]^(1<<bit);field('example').value='custom';index=0;notice='';render();
  });
  document.querySelectorAll('[data-load-alu]').forEach(link=>link.addEventListener('click',()=>loadExample(link.dataset.loadAlu)));
  $('[data-configure]').addEventListener('click',()=>{lab.scrollTop=0;field('example').focus({preventScroll:true});});
  document.addEventListener('fullscreenchange',()=>{if(trace)centerCell(M.aluFrame(trace,index,field('slt').value==='raw'));presentationFocus();});
  new MutationObserver(()=>{if(lab.classList.contains('aoc-expanded'))presentationFocus();}).observe(lab,{attributes:true,attributeFilter:['class']});
  new ResizeObserver(()=>{if(trace)centerCell(M.aluFrame(trace,index,field('slt').value==='raw'));}).observe($('.alu-diagram-scroll'));
  render();
})();
