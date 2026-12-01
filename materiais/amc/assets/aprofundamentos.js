(() => {
  'use strict';
  const M=window.AMCExtensions;if(!M)return;
  const make=(tag,text,cls)=>{const el=document.createElement(tag);if(text!==undefined)el.textContent=text;if(cls)el.className=cls;return el;};
  const button=(text,fn,parent)=>{const el=make('button',text);el.type='button';el.addEventListener('click',fn);parent.append(el);return el;};
  const select=(label,options,parent,fn)=>{const wrap=make('label',label),el=make('select');options.forEach(([v,t])=>el.append(new Option(t,v)));el.addEventListener('change',fn);wrap.append(el);parent.append(wrap);return el;};
  const input=(label,type,value,parent)=>{const wrap=make('label',label),el=make('input');el.type=type;el.value=value;wrap.append(el);parent.append(wrap);return el;};
  const output=parent=>{const el=make('div',undefined,'amc-output');el.setAttribute('role','status');el.setAttribute('aria-live','polite');parent.append(el);return el;};
  const hex=v=>'0x'+v.toString(16).toUpperCase().padStart(8,'0');
  document.querySelectorAll('[data-amc-extension]').forEach(lab=>{
    const type=lab.dataset.amcExtension;lab.querySelector('.amc-lab-loading')?.remove();
    const controls=make('div',undefined,'amc-controls');lab.append(controls);
    if(type==='soroban'){
      const names=['Dezenas de milhar','Unidades de milhar','Centenas','Dezenas','Unidades'];
      const tasks=[
        ['Representar 3',0,3,'Aproxime três contas inferiores da barra na coluna das unidades.'],
        ['Representar 7',0,7,'Ative a conta superior (5) e duas inferiores (2) nas unidades.'],
        ['Representar 14',0,14,'Ative uma conta inferior nas dezenas e quatro nas unidades.'],
        ['Representar 27',0,27,'Duas dezenas e sete unidades: 2×10 + 7×1.'],
        ['4 + 1: troca de cinco',4,5,'Afaste as quatro contas inferiores e aproxime a superior: o novo valor é cinco.'],
        ['9 + 1: troca de ordem',9,10,'Zere as unidades e avance uma conta na coluna das dezenas.'],
        ['27 + 5: completar dez',27,32,'Use +10 −5: avance uma dezena e afaste a conta superior das unidades.'],
        ['7 − 3: desfazer cinco',7,4,'Use −5 +2: afaste a conta superior e complete quatro contas inferiores ativas.'],
        ['32 − 5: emprestar uma dezena',32,27,'Use −10 +5: retire uma dezena e ative a conta superior das unidades.'],
        ['99 + 1: chegar à centena',99,100,'Zere unidades e dezenas e ative uma conta na coluna das centenas.']
      ];
      let digits=M.sorobanDigits(0),history=[],task=-1;
      const mode=select('Atividade',[['livre','Exploração livre'],...tasks.map((t,i)=>[String(i),t[0]])],controls,()=>{task=mode.value==='livre'?-1:Number(mode.value);digits=M.sorobanDigits(task<0?0:tasks[task][1]);history=[];feedback.textContent='';render();});
      const valueInput=input('Número para representar','number','0',controls);valueInput.min=0;valueInput.max=99999;valueInput.step=1;
      button('Representar número',()=>{const v=Number(valueInput.value);if(valueInput.value===''||!Number.isInteger(v)||v<0||v>99999){feedback.textContent='Use um inteiro de 0 a 99999.';return;}history.push([...digits]);digits=M.sorobanDigits(v);feedback.textContent='Número carregado. Explore as contas ou escolha um desafio para montar manualmente.';render();},controls);
      const undo=button('Desfazer movimento',()=>{if(history.length){digits=history.pop();feedback.textContent='Movimento desfeito.';render();}},controls);
      button('Zerar soroban',()=>{history.push([...digits]);digits=M.sorobanDigits(0);feedback.textContent='Contas afastadas da barra: valor zero.';render();},controls);
      const instruction=make('p',undefined,'amc-soroban-task');lab.append(instruction);
      const scroll=make('div',undefined,'amc-soroban-scroll');scroll.tabIndex=0;scroll.setAttribute('aria-label','Soroban de cinco ordens. Use Tab para escolher as contas e Enter ou Espaço para movê-las.');
      const board=make('div',undefined,'amc-soroban');scroll.append(board);lab.append(scroll);
      const rods=[];
      names.forEach((name,column)=>{
        const rod=make('div',undefined,'amc-soroban-rod');rod.append(make('strong',name,'amc-soroban-name'));
        const top=make('div',undefined,'amc-soroban-upper'),beam=make('div',undefined,'amc-soroban-beam'),bottom=make('div',undefined,'amc-soroban-lower');beam.setAttribute('aria-hidden','true');
        const change=(kind,index)=>{history.push([...digits]);digits=M.moveBead(digits,column,kind,index);feedback.textContent='';render();};
        const upper=button('5',()=>change('upper'),top);upper.className='amc-soroban-bead';
        const lower=[];for(let j=1;j<=4;j++){const bead=button('1',()=>change('lower',j),bottom);bead.className='amc-soroban-bead';lower.push(bead);}
        const digit=make('output','0','amc-soroban-digit');rod.append(top,beam,bottom,digit,make('small','peso '+10**(4-column)));board.append(rod);rods.push({upper,lower,digit});
      });
      const report=output(lab),feedback=output(lab),actions=make('div',undefined,'amc-controls');lab.append(actions);
      button('Conferir desafio',()=>{if(task<0){feedback.textContent='Escolha uma atividade para conferir uma representação.';return;}const actual=M.sorobanValue(digits);feedback.textContent=actual===tasks[task][2]?'Correto! '+tasks[task][0]+' → '+actual+'. Explique a troca antes de avançar.':'O soroban representa '+actual+'. O desafio pede '+tasks[task][2]+'. '+tasks[task][3];},actions);
      button('Reiniciar desafio',()=>{digits=M.sorobanDigits(task<0?0:tasks[task][1]);history=[];feedback.textContent='';render();},actions);
      const next=button('Próximo desafio →',()=>{if(task<tasks.length-1){task++;mode.value=String(task);digits=M.sorobanDigits(tasks[task][1]);history=[];feedback.textContent='';render();}},actions);
      function render(){
        const value=M.sorobanValue(digits);valueInput.value=value;undo.disabled=!history.length;next.disabled=task===tasks.length-1;
        instruction.textContent=task<0?'Só contam as contas aproximadas da barra central: a superior vale 5 e cada inferior vale 1, multiplicados pelo peso da coluna. Clique ou use Enter/Espaço.':tasks[task][0]+'. '+tasks[task][3];
        rods.forEach((rod,i)=>{const d=digits[i],upper=d>=5,lower=d%5;rod.upper.style.top=upper?'46px':'6px';rod.upper.setAttribute('aria-pressed',String(upper));rod.upper.setAttribute('aria-label',names[i]+': conta superior de valor 5 '+(upper?'ativa, afastar':'inativa, aproximar da barra'));rod.digit.textContent=d;
          rod.lower.forEach((bead,j)=>{const active=j<lower;bead.style.top=((j*35)+(active?6:48))+'px';bead.setAttribute('aria-pressed',String(active));bead.setAttribute('aria-label',names[i]+': conta inferior '+(j+1)+' '+(active?'ativa, afastar este grupo':'inativa, aproximar este grupo'));});
        });
        report.textContent='Valor decimal: '+value+'. '+(digits.map((d,i)=>d?d+' × '+10**(4-i):'').filter(Boolean).join(' + ')||'Nenhuma conta ativa')+' = '+value+'.';
      }render();
    }
    if(type==='decoder'){
      const examples=[['012A4020','add $t0, $t1, $t2'],['01095021','addu $t2, $t0, $t1'],['010A4022','sub $t0, $t0, $t2'],['8E0B0004','lw $t3, 4($s0)'],['AE080008','sw $t0, 8($s0)'],['1109FFFF','beq $t0, $t1, −1'],['08000004','j (índice 4)']];
      let word=0x012A4020;
      const example=select('Exemplo',[...examples,['custom','Personalizado']],controls,()=>{if(example.value!=='custom'){word=parseInt(example.value,16);field.value=hex(word);render();}});
      const field=input('Instrução hexadecimal','text',hex(word),controls),pc=input('PC em decimal','number','0',controls);field.maxLength=10;field.spellcheck=false;pc.min=0;pc.max=4294967292;pc.step=4;
      const report=output(lab),fields=make('div',undefined,'amc-decoder-fields');lab.append(fields);
      field.addEventListener('input',()=>{example.value='custom';render();});pc.addEventListener('input',render);
      function render(){
        const raw=field.value.trim().replace(/^0x/i,'');
        if(!/^[0-9a-f]{1,8}$/i.test(raw)||pc.value===''||!Number.isInteger(Number(pc.value))||Number(pc.value)<0||Number(pc.value)>4294967292||Number(pc.value)%4){fields.replaceChildren();report.textContent='Use até oito dígitos hexadecimais e um PC inteiro de 0 a 4294967292, múltiplo de quatro.';return;}
        word=parseInt(raw,16)>>>0;const decoded=M.decodeMIPS(word,Number(pc.value));fields.replaceChildren();
        report.textContent=hex(word)+' · Formato '+decoded.format+' · '+decoded.assembly+'. '+decoded.explanation+' Este painel decodifica; não executa a instrução.';
        decoded.fields.forEach((f,i)=>{const group=make('section',undefined,'amc-decoder-field amc-field-'+i);group.setAttribute('aria-label','Campo '+f.name);group.append(make('h3',f.name+' · '+f.width+' bits'),make('small','Posições '+(f.start+f.width-1)+' a '+f.start));
          const bitrow=make('div',undefined,'amc-decoder-bits');
          for(let j=0;j<f.width;j++){const position=f.start+f.width-1-j,on=word>>>position&1;const b=button(String(on),()=>{word=(word^(2**position))>>>0;field.value=hex(word);example.value='custom';render();fields.querySelector('[data-bit="'+position+'"]')?.focus();},bitrow);b.dataset.bit=String(position);b.setAttribute('aria-label',f.name+', bit '+position+': '+on);b.setAttribute('aria-pressed',String(Boolean(on)));}
          group.append(bitrow,make('p','Valor '+f.value+(['rs','rt','rd'].includes(f.name)?' · $'+decoded.registers[f.value]:f.name==='imediato'?' · com sinal '+decoded.signedImmediate:'')));fields.append(group);
        });
      }render();
    }
    if(type==='pipeline'){
      let cycle=1;
      const scenario=select('Sequência',[['alu','Soma → subtração dependente'],['load','Carga → uso imediato'],['independent','Duas instruções independentes']],controls,()=>{cycle=1;render();});
      const forwarding=select('Forwarding',[['on','Com forwarding'],['off','Sem forwarding']],controls,()=>{cycle=1;render();});
      const timing=select('Banco de registradores',[['same','WB escreve antes de ID ler no mesmo ciclo'],['next','ID só lê após o ciclo de WB']],controls,()=>{cycle=1;render();});
      const report=output(lab),wrap=make('div',undefined,'table-scroll');wrap.tabIndex=0;wrap.setAttribute('aria-label','Diagrama temporal: cada coluna é um ciclo de clock.');lab.append(wrap);
      const actions=make('div',undefined,'amc-controls');lab.append(actions);const prev=button('← Ciclo anterior',()=>{cycle--;render();},actions),next=button('Próximo ciclo →',()=>{cycle++;render();},actions);button('Reiniciar ciclos',()=>{cycle=1;render();},actions);
      function render(){
        const p=M.pipelineSchedule(scenario.value,forwarding.value==='on',timing.value==='same');cycle=Math.min(cycle,p.total);wrap.replaceChildren();
        const table=make('table',undefined,'amc-pipeline-table'),head=make('thead'),tr=make('tr');tr.append(make('th','Instrução / atividade'));
        for(let c=1;c<=p.total;c++){const th=make('th');th.scope='col';const b=button('CC'+c,()=>{cycle=c;render();wrap.querySelector('[data-cycle="'+c+'"]')?.focus();},th);b.dataset.cycle=String(c);b.setAttribute('aria-label','Inspecionar ciclo '+c);b.setAttribute('aria-pressed',String(c===cycle));tr.append(th);}head.append(tr);table.append(head);
        const body=make('tbody');[[p.instructions[0],p.producer],[p.instructions[1],p.consumer],['Bolhas introduzidas em EX',p.bubbles]].forEach(([label,cells],rowIndex)=>{const tr=make('tr'),th=make('th',label);th.scope='row';tr.append(th);cells.forEach((text,i)=>{const td=make('td',text);if(i===cycle-1)td.className='amc-current';if(text.includes('espera')||text.includes('Bolha'))td.className=(td.className||'')+' amc-stall';if(rowIndex===0&&i+1===p.sourceCycle){td.className=(td.className||'')+' amc-forward-source';td.textContent+=' · fonte';}if(rowIndex===1&&i+1===p.targetCycle){td.className=(td.className||'')+' amc-forward-target';td.textContent+=' · uso';}tr.append(td);});body.append(tr);});table.append(body);wrap.append(table);
        const available=p.scenario==='load'?'fim de MEM (CC4)':'fim de EX (CC3)';
        report.textContent='CC'+cycle+': primeira instrução em '+p.producer[cycle-1]+'; segunda em '+p.consumer[cycle-1]+'. Total: '+p.total+' ciclos, '+p.stalls+' bolha(s). '+p.path+(p.scenario==='independent'?'':' O valor da primeira fica disponível ao '+available+'.')+' Modelo de duas instruções, memórias sem conflito e cinco estágios; não é um emulador de valores.';
        prev.disabled=cycle===1;next.disabled=cycle===p.total;
      }render();
    }
  });
  // Visão das etapas também acompanha o executador numérico já existente.
  document.querySelectorAll('[data-lab="cpu"]').forEach(lab=>{
    const controls=lab.querySelector('.amc-controls'),stages=make('ol',undefined,'amc-stage-strip');
    ['IF · Busca','ID · Decodificação','EX · Execução','MEM · Memória','WB · Escrita'].forEach(name=>stages.append(make('li',name)));
    controls.before(stages);
    const update=()=>{const text=lab.querySelector('.amc-output')?.textContent||'';const index=text.startsWith('Memória')?3:['Busca:','Decodificação:','Execução:','Memória:','Escrita:'].findIndex(name=>text.startsWith(name));stages.querySelectorAll('li').forEach((el,i)=>{el.classList.toggle('amc-current',i===index);if(i===index)el.setAttribute('aria-current','step');else el.removeAttribute('aria-current');});};
    controls.addEventListener('click',update);update();
  });
})();
