(() => {
  'use strict';const M=window.AMCCPU3;if(!M)return;
  const make=(tag,text,cls)=>{const n=document.createElement(tag);if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n;};
  const button=(text,fn,parent)=>{const n=make('button',text);n.type='button';n.addEventListener('click',fn);parent.append(n);return n;};
  const bin=v=>v.toString(2).padStart(3,'0'),byte=v=>v.toString(2).padStart(8,'0'),hex=v=>'0x'+v.toString(16).toUpperCase().padStart(2,'0');
  const examples=[
    ['Soma e subtração','LDI R0, 2\nLDI R1, 1\nMOV R2, R0\nADD R2, R1\nSUB R2, R1'],
    ['Portas lógicas','LDI R0, 5\nLDI R1, 3\nMOV R2, R0\nAND R2, R1\nMOV R2, R0\nOR R2, R1\nXOR R2, R1\nNOT R3, R2'],
    ['Transporte sem sinal','LDI R0, 7\nLDI R1, 1\nADD R0, R1'],
    ['Resultado negativo','LDI R0, 1\nLDI R1, 3\nSUB R0, R1'],
    ['Overflow com sinal','LDI R0, 3\nLDI R1, 1\nADD R0, R1']
  ];
  document.querySelectorAll('[data-cpu3]').forEach(lab=>{
    lab.querySelector('.amc-lab-loading')?.remove();
    const controls=make('div',undefined,'amc-controls'),label=make('label','Programa de exemplo'),choice=make('select');examples.forEach(([name],i)=>choice.append(new Option(name,String(i))));label.append(choice);controls.append(label);lab.append(controls);
    const editorLabel=make('label','Programa Assembly da CPU3'),editor=make('textarea');editor.rows=7;editor.spellcheck=false;editor.value=examples[0][1];editor.className='amc-cpu3-editor';editorLabel.append(editor);lab.append(editorLabel);
    const actions=make('div',undefined,'amc-controls');lab.append(actions);
    const status=make('div',undefined,'amc-output');status.setAttribute('role','status');status.setAttribute('aria-live','polite');lab.append(status);
    const stages=make('ol',undefined,'amc-stage-strip');['Busca','Decodificação','Execução','Gravação'].forEach(x=>stages.append(make('li',x)));lab.append(stages);
    const view=make('div');lab.append(view);let rows=[],history=[],position=0,dirty=false,error='';
    button('Montar e carregar',load,actions);
    const prev=button('← Etapa anterior',()=>{if(position){position--;render();}},actions);
    const next=button('Executar próxima etapa →',()=>{const s=history[position];if(!dirty&&s&&!s.finished){history.splice(position+1);history.push(M.step(s));position++;render();}},actions);
    button('Reiniciar execução',()=>{if(history.length){history=[M.initial(rows.map(x=>x.byte))];position=0;error='';render();}},actions);
    choice.addEventListener('change',()=>{editor.value=examples[Number(choice.value)][1];load();});
    editor.addEventListener('input',()=>{dirty=true;error='';render();});
    function load(){try{const assembled=M.assemble(editor.value);rows=assembled;history=[M.initial(rows.map(x=>x.byte))];position=0;dirty=false;error='';}catch(e){dirty=true;error=e.message;}render();}
    function table(head,body,parent,current=-1){const wrap=make('div',undefined,'table-scroll'),t=make('table'),thead=make('thead'),tr=make('tr');wrap.tabIndex=0;head.forEach(h=>tr.append(make('th',h)));thead.append(tr);t.append(thead);const tbody=make('tbody');body.forEach((row,i)=>{const tr=make('tr');if(i===current)tr.className='amc-current';row.forEach(v=>tr.append(make('td',v)));tbody.append(tr);});t.append(tbody);wrap.append(t);parent.append(wrap);}
    function render(){
      const s=history[position];prev.disabled=dirty||!position;next.disabled=dirty||!s||s.finished;view.replaceChildren();
      status.textContent=error||(dirty?'Programa editado. Clique em Montar e carregar para validar e iniciar esta versão.':s?.message||'Carregue um programa.');
      stages.querySelectorAll('li').forEach((n,i)=>{n.classList.toggle('amc-current',!dirty&&i===s?.lastPhase);if(!dirty&&i===s?.lastPhase)n.setAttribute('aria-current','step');else n.removeAttribute('aria-current');});
      if(!s)return;
      view.append(make('p','PC: '+s.pc+' · IR: '+(s.ir===null?'ainda não carregado':byte(s.ir)+' / '+hex(s.ir))+' · '+s.completed+'/'+rows.length+' instruções concluídas. Próxima etapa: '+(s.finished?'encerrado':['busca','decodificação','execução','gravação'][s.phase])+'.'));
      if(s.latch.instruction){const ins=s.latch.instruction;const fields=make('div',undefined,'amc-cpu3-fields');ins.fields.forEach(([name,value,width])=>{const cell=make('div');cell.append(make('strong',name),make('code',value.toString(2).padStart(width,'0')));fields.append(cell);});view.append(fields,make('p',ins.assembly+'. Destino: R'+ins.dest+'. '+(s.latch.path?'Caminho: '+s.latch.path+'.':'A seleção prepara os operandos; a escrita só acontece na etapa Gravação.')));}
      table(['Registrador','Bits','Hex','Sem sinal','Complemento de dois'],s.regs.map((v,i)=>['R'+i,bin(v),hex(v),v,v>=4?v-8:v]),view,s.lastPhase===3&&!dirty?s.latch.instruction.dest:-1);
      view.append(make('p','Flags gravadas: '+Object.entries(s.flags).map(([k,v])=>k.toUpperCase()+'='+(v===null?'—':v)).join(' · ')+'.'+(s.latch.pendingFlags&&s.lastPhase===2?' As novas flags estão preparadas e serão gravadas junto do resultado.':'')));
      const program=make('div',undefined,'amc-cpu3-program');view.append(make('h3','Memória de programa · um byte por instrução'),program);
      table(['Endereço','Assembly','Byte em bits','Hex'],rows.map(row=>[row.address,row.assembly,byte(row.byte),hex(row.byte)]),program,dirty?-1:s.finished?s.latch.address:s.pc);
      if(dirty)view.append(make('p','O quadro acima mostra o último programa carregado; a edição ainda não foi aplicada.'));
    }load();
  });
})();
