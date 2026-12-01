(() => {
  'use strict';
  const M=window.AMCModels;
  if(!M)return;
  const bits=(v,n)=>v.toString(2).padStart(n,'0');
  const make=(tag,text,cls)=>{const el=document.createElement(tag);if(text!==undefined)el.textContent=text;if(cls)el.className=cls;return el;};
  const button=(text,fn,parent)=>{const b=make('button',text);b.type='button';b.addEventListener('click',fn);parent.append(b);return b;};
  function select(label,options,parent,change){const wrap=make('label',label),el=make('select');for(const [value,text]of options)el.append(new Option(text,value));el.addEventListener('change',change);wrap.append(el);parent.append(wrap);return el;}
  function number(label,value,min,max,parent,change){const wrap=make('label',label),el=make('input');el.type='number';el.min=min;el.max=max;el.value=value;el.step='1';el.addEventListener('input',change);wrap.append(el);parent.append(wrap);return el;}
  function output(parent){const el=make('div',undefined,'amc-output');el.setAttribute('role','status');el.setAttribute('aria-live','polite');parent.append(el);return el;}
  function bitButton(label,value,parent,change){let current=value;const b=button('',()=>{current^=1;paint();change();},parent);function paint(){b.textContent=label+': '+current;b.setAttribute('aria-pressed',String(Boolean(current)));}paint();return{get value(){return current;}};}
  function rowTable(head,rows,parent,current=-1){const wrap=make('div',undefined,'table-scroll');wrap.tabIndex=0;const table=make('table'),thead=make('thead'),tr=make('tr');head.forEach(x=>tr.append(make('th',x)));thead.append(tr);table.append(thead);const body=make('tbody');rows.forEach((row,i)=>{const tr=make('tr');if(i===current)tr.className='amc-current';row.forEach(x=>tr.append(make('td',x)));body.append(tr);});table.append(body);wrap.append(table);parent.append(wrap);}
  for(const lab of document.querySelectorAll('[data-lab]')){
    const type=lab.dataset.lab;
    const controls=make('div',undefined,'amc-controls'),result=make('div');
    lab.querySelector('.amc-lab-loading')?.remove();lab.append(controls,result);
    if(type==='bases'){
      let value=45;const cards=make('div',undefined,'amc-bits'),report=output(result);controls.append(cards);
      function render(){cards.replaceChildren();for(let i=7;i>=0;i--){const on=Boolean(value&(1<<i));const b=button('',()=>{value^=1<<i;render();},cards);b.append(make('small','peso '+2**i),make('strong',Number(on)));b.setAttribute('aria-pressed',String(on));b.setAttribute('aria-label','Bit de peso '+2**i+': '+Number(on));}report.textContent=bits(value,8)+'₂ = '+value+'₁₀ = '+value.toString(16).toUpperCase().padStart(2,'0')+'₁₆. Pesos ativos: '+(Array.from({length:8},(_,i)=>7-i).filter(i=>value>>i&1).map(i=>2**i).join(' + ')||'nenhum')+'.';}render();
    }
    if(type==='float'){
      let field;const report=output(result);
      const render=()=>{if(field.value===''||Number.isNaN(Number(field.value))){report.textContent='Informe um número para observar o formato.';return;}const f=M.float32(Number(field.value));result.replaceChildren(report);const pattern=make('div',undefined,'amc-float');pattern.append(make('span',f.bits[0],'amc-sign'),make('span',f.bits.slice(1,9),'amc-exp'),make('span',f.bits.slice(9),'amc-fraction'));result.prepend(pattern);report.textContent='Sinal '+f.sign+' · Expoente armazenado '+f.exponent+' · Fração inteira '+f.fraction+' · Classe: '+f.category+'. Valor efetivamente guardado: '+f.value+'. Hex: 0x'+f.raw.toString(16).toUpperCase().padStart(8,'0')+'.';};
      field=number('Número decimal',6.5,'','',controls,render);field.step='any';render();
    }
    if(type==='portas'){
      let gate,a,b;const report=output(result),table=make('div');result.append(table);
      const render=()=>{if(!gate||!a||!b)return;const fn=M.gates[gate.value];report.textContent=gate.value+'('+a.value+(gate.value==='NOT'?'':', '+b.value)+') = '+fn(a.value,b.value)+(gate.value==='NOT'?'. NOT usa somente A.':'.');table.replaceChildren();const pairs=gate.value==='NOT'?[[0],[1]]:[[0,0],[0,1],[1,0],[1,1]];rowTable(gate.value==='NOT'?['A','Saída']:['A','B','Saída'],pairs.map(row=>[...row,fn(...row)]),table,gate.value==='NOT'?a.value:a.value*2+b.value);};
      gate=select('Porta',Object.keys(M.gates).map(x=>[x,x]),controls,render);a=bitButton('A',0,controls,render);b=bitButton('B',1,controls,render);render();
    }
    if(['aritmetica','somador','ula'].includes(type)){
      let width,a,b,operation,step=0;const report=output(result),detail=make('div');result.append(detail);
      function render(){if(!a||!b||!width||!operation)return;const n=Number(width.value),max=2**n-1;a.max=b.max=max;
        const values=[a,b].map(x=>Number(x.value));
        if([a,b].some((x,i)=>x.value===''||!Number.isInteger(values[i])||values[i]<0||values[i]>max)){report.textContent='Informe inteiros de 0 a '+max+' (padrões sem sinal).';detail.replaceChildren();return;}
        const [av,bv]=values,op=operation.value,r=M.alu(av,bv,n,op);detail.replaceChildren();
        if(type==='ula'){
          report.textContent='A '+bits(av,n)+' ('+M.signed(av,n)+' com sinal), B '+bits(bv,n)+' ('+M.signed(bv,n)+' com sinal) → '+bits(r.result,n)+'. Sem sinal: '+r.result+'; complemento de dois: '+M.signed(r.result,n)+'. Z='+r.zero+' · N='+r.negative+' · C='+(r.carry??'não aplicável')+' · V='+(r.overflow??'não aplicável')+'.';
          if(op==='SLT')detail.append(make('p','SLT com sinal usa N XOR V da subtração e devolve um bit lógico 0 ou 1 na posição menos significativa. Em largura de um bit, o padrão 1 não representa +1 em complemento de dois.'));
        }else{
          step=Math.min(step,n);const partial=bits(r.result,n).split('').map((x,i)=>n-1-i<step?x:'?').join('');
          report.textContent='A='+bits(av,n)+'; B='+bits(bv,n)+'; operação '+op+'. '+step+'/'+n+' posições resolvidas. Resultado parcial: '+partial+'.'+(step===n?' Resultado sem sinal '+r.result+'; com sinal '+M.signed(r.result,n)+'; carry '+r.carry+'; overflow '+r.overflow+'.':'');
          rowTable(['Bit','A','B original','B usado','Cin','S','Cout'],r.trace.slice(0,step).map(t=>[t.bit,t.a,t.originalB,t.b,t.cin,t.sum,t.cout]),detail,step-1);
          if(!step)detail.append(make('p','Comece pelo bit 0, o mais à direita. Na subtração, B será invertido e o transporte inicial será 1.'));
          const actions=make('div',undefined,'amc-controls');detail.append(actions);const prev=button('← Voltar uma posição',()=>{step--;render();},actions),next=button('Resolver próxima posição →',()=>{step++;render();},actions);prev.disabled=step===0;next.disabled=step===n;
        }
      }
      const reset=()=>{step=0;render();};
      width=select('Largura',Array.from({length:8},(_,i)=>[String(i+1),(i+1)+' bit(s)']),controls,()=>{const max=2**Number(width.value)-1;for(const x of[a,b])if(Number(x.value)>max)x.value=max;reset();});width.value=type==='ula'?'8':'4';
      a=number('A (sem sinal)',5,0,255,controls,reset);b=number('B (sem sinal)',3,0,255,controls,reset);
      operation=select('Operação',(type==='ula'?['AND','OR','XOR','ADD','SUB','SLT']:['ADD','SUB']).map(x=>[x,x]),controls,reset);operation.value=type==='aritmetica'?'SUB':type==='ula'?'AND':'ADD';render();
    }
    if(type==='mux'){
      let d=[],s0,s1;const report=output(result),table=make('div');result.append(table);
      const render=()=>{if(d.length!==4||!s0||!s1)return;const index=s1.value*2+s0.value;report.textContent='S1S0='+s1.value+s0.value+' → seleciona D'+index+' → Y='+d[index].value+'. As demais entradas não determinam a saída.';table.replaceChildren();rowTable(['Entrada','Valor','Caminho'],d.map((x,i)=>['D'+i,x.value,i===index?'Selecionado → Y':'Não selecionado']),table,index);};
      for(let i=0;i<4;i++)d.push(bitButton('D'+i,i%2,controls,render));s1=bitButton('S1',0,controls,render);s0=bitButton('S0',0,controls,render);render();
    }
    if(type==='registro'){
      let q=0,d,en;const report=output(result);const render=(captured=false)=>{if(!d||!en)return;report.textContent='Q guardado = '+bits(q,8)+' ('+q+'). D preparado = '+d.value+'. Escrita '+(en.value?'habilitada':'desabilitada')+'. '+(captured?'A borda de subida ocorreu.':'Mudar D não altera Q antes da borda.');};
      d=number('D (0 a 255)',5,0,255,controls,()=>render());en=bitButton('Habilitar escrita',0,controls,()=>render());button('Aplicar borda de subida ↑',()=>{const v=Number(d.value);if(d.value===''||!Number.isInteger(v)||v<0||v>255){report.textContent='Informe D inteiro de 0 a 255.';return;}if(en.value)q=v;render(true);},controls);button('Reiniciar',()=>{q=0;render();},controls);render();
    }
    if(type==='cpu'){
      const states=[M.cpuInitial()];let pos=0;const report=output(result),detail=make('div');result.append(detail);
      const phaseNames=['Busca','Decodificação','Execução','Memória','Escrita'];
      const prev=button('← Passo anterior',()=>{pos--;render();},controls),next=button('Próxima etapa →',()=>{states.splice(pos+1);states.push(M.cpuStep(states[pos]));pos++;render();},controls);
      button('Reiniciar programa',()=>{states.splice(0,states.length,M.cpuInitial());pos=0;render();},controls);
      function render(){const s=states[pos];report.textContent=s.message;detail.replaceChildren();detail.append(make('p','PC atual: '+s.pc+'. '+(s.halted?'Programa concluído.':'Próxima etapa: '+phaseNames[s.phase]+'.')));
        rowTable(['Endereço','Instrução'],M.program.map((ins,i)=>[i*4,ins.text]),detail,s.pc/4);
        rowTable(['Registrador','Valor'],Object.entries(s.regs).map(([name,value])=>['$'+name,value]),detail);
        rowTable(['Endereço de dados','Palavra'],s.memory.map((value,i)=>[i*4,value]),detail);
        prev.disabled=pos===0;next.disabled=s.halted;
      }render();
    }
  }
})();
