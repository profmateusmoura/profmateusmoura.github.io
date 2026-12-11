(() => {
  'use strict';
  const create=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n;};
  let expanded=null,focusBefore=null;
  function close(){if(!expanded)return;expanded.classList.remove('alp-expanded');expanded.removeAttribute('role');expanded.removeAttribute('aria-modal');expanded.querySelector('[data-expand]').textContent='Ampliar atividade';document.body.style.overflow='';focusBefore?.focus();expanded=null;}
  document.addEventListener('keydown',e=>{if(e.key==='Escape')close();if(expanded&&(e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k')close();if(e.key==='Tab'&&expanded){const list=[...expanded.querySelectorAll('button,input,select,textarea,summary,a[href]')].filter(n=>!n.disabled&&n.getClientRects().length);if(!list.length)return;const first=list[0],last=list.at(-1);if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus();}else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus();}}},true);
  document.querySelectorAll('[data-flow-lab]').forEach(root=>{
    const graph=window.ALP_FLOW_DATA[root.dataset.flowLab];if(!graph)return;
    const find=s=>root.querySelector(s),select=find('[data-scenario]'),inputs=find('[data-inputs]'),status=find('[data-status]'),next=find('[data-next]'),back=find('[data-back]'),feedback=find('[data-feedback]'),options=find('[data-options]'),requirePrediction=find('[data-require-prediction]');
    const diagram=find('[data-diagram]'),zoom=find('[data-zoom]');
    function resize(){if(diagram){const width=Number(diagram.getAttribute('viewBox').split(/\s+/)[2]);diagram.style.width=(width*Number(zoom.value)/100)+'px';}find('[data-zoom-label]').textContent=zoom.value+'%';followActive();}
    zoom.addEventListener('input',resize);find('[data-focus]').addEventListener('click',followActive);
    let index=0,frames=null,dirty=false,selected=false;const fields={};
    graph.scenarios.forEach((c,i)=>{const o=create('option','',c.title);o.value=String(i);select.append(o);});
    const keys=[...new Set(Object.values(graph.nodes).filter(n=>n.op==='read').map(n=>n.statement.inputKey||n.statement.name))];
    keys.forEach(key=>{const label=create('label','alp-field',key.replaceAll('_',' ')+' · uma resposta por linha'),field=create('textarea');field.rows=2;field.maxLength=1200;field.name=key;label.append(field);inputs.append(label);fields[key]=field;});
    if(!keys.length)inputs.append(create('p','alp-small','Este roteiro usa dados fixos e não solicita teclado.'));
    const inputValues=()=>Object.fromEntries(keys.map(k=>[k,fields[k].value===''?[]:fields[k].value.replace(/\r/g,'').split('\n').map(x=>x==='[vazio]'?'':x)]));
    function followActive(){const block=root.querySelector('.flow-node.active'),viewport=find('[data-viewport]');if(!block?.getBoundingClientRect||!viewport?.getBoundingClientRect)return;const a=block.getBoundingClientRect(),b=viewport.getBoundingClientRect();if(a.top<b.top||a.bottom>b.bottom)viewport.scrollTop+=a.top-b.top-viewport.clientHeight/2+a.height/2;if(a.left<b.left||a.right>b.right)viewport.scrollLeft+=a.left-b.left-viewport.clientWidth/2+a.width/2;}
    function render(scroll=false){
      if(!frames)return;const f=frames[index],node=graph.nodes[f.node];selected=false;feedback.textContent='';
      root.querySelectorAll('[data-node]').forEach(n=>{const active=n.dataset.node===f.node;n.classList.toggle('active',active);if(active)n.setAttribute('aria-current','step');else n.removeAttribute('aria-current');});
      root.querySelectorAll('[data-from]').forEach(e=>e.classList.toggle('active',e.dataset.from===f.node&&e.dataset.to===f.next));
      status.textContent=`Etapa ${index+1}/${frames.length} · ${node.label}. `+(f.error?'A conversão falhou; seguir a conexão ValueError.':f.branch!==null?'Resposta da condição: '+(f.branch?'Sim.':'Não.'):f.next===null?'Percurso concluído.':'Estado após este bloco.');
      find('[data-code]').textContent=root.dataset.representation==='plan'?node.label:(node.code||node.label);
      const tbody=find('[data-vars]');tbody.replaceChildren();
      Object.entries(f.variables).forEach(([name,value])=>{const row=create('tr',f.changed.includes(name)?'changed':'');row.append(create('th','',name),create('td','',window.ALPFlowModel.display(value,f.types[name])),create('td','',f.types[name]),create('td','',f.changed.includes(name)?'Mudou':'Preservado'));tbody.append(row);});
      if(!Object.keys(f.variables).length){const row=create('tr');const td=create('td','','Nenhuma variável recebeu valor.');td.colSpan=4;row.append(td);tbody.append(row);}
      find('[data-output]').textContent=f.output.length?f.output.join('\n'):'Nenhuma saída produzida por print até aqui.';
      find('[data-call]').textContent=f.call?'Chamada '+f.call.name+' · argumentos: '+Object.entries(f.call.params).map(([k,v])=>k+'='+v).join(', ')+' · retorno: '+f.call.result:'Chamadas aparecem aqui quando o bloco executado usa uma função.';
      options.replaceChildren();
      if(f.next!==null){
        const candidates=[f.next,...Object.keys(graph.nodes).filter(k=>k!==f.next&&k!==f.node).sort((a,b)=>Number(a.slice(1))-Number(b.slice(1))).slice(0,2)].sort((a,b)=>Number(a.slice(1))-Number(b.slice(1)));
        candidates.forEach(key=>{const b=create('button','alp-choice',graph.nodes[key].label);b.type='button';b.addEventListener('click',()=>{if(dirty)return;selected=key===f.next;feedback.textContent=selected?'Correto. Agora avance e confira o estado.':'Reveja o destino das setas e o resultado da condição. Tente novamente.';feedback.dataset.correct=String(selected);next.disabled=dirty||index===frames.length-1||(requirePrediction.checked&&!selected);});options.append(b);});
      }else options.append(create('p','','O terminal Fim não possui próximo bloco.'));
      back.disabled=dirty||index===0;next.disabled=dirty||index===frames.length-1||requirePrediction.checked;
      if(scroll)followActive();
    }
    function load(){try{frames=window.ALPFlowModel.trace(graph,inputValues(),800);index=0;dirty=false;render(true);}catch(e){frames=null;root.querySelectorAll('[data-node],[data-from]').forEach(n=>{n.classList.remove('active');n.removeAttribute('aria-current');});find('[data-vars]').replaceChildren();find('[data-output]').textContent='Nenhum percurso válido para estas entradas.';find('[data-code]').textContent='';find('[data-call]').textContent='';status.textContent=e.message;next.disabled=true;back.disabled=true;feedback.textContent='Confira o domínio, a quantidade de respostas e a condição de parada. Depois aplique as entradas.';options.replaceChildren();}}
    function scenario(){const c=graph.scenarios[Number(select.value)];keys.forEach(k=>fields[k].value=(c.inputs[k]||[]).map(v=>v===''?'[vazio]':String(v)).join('\n'));load();}
    select.addEventListener('change',scenario);find('[data-apply]').addEventListener('click',load);
    inputs.addEventListener('input',()=>{dirty=true;next.disabled=true;back.disabled=true;status.textContent='Entradas editadas. Clique em Aplicar entradas para construir um novo percurso.';});
    next.addEventListener('click',()=>{if(!frames||dirty||index===frames.length-1||(requirePrediction.checked&&!selected))return;index++;render(true);});
    back.addEventListener('click',()=>{if(frames&&!dirty&&index>0){index--;render(true);}});
    find('[data-reset]').addEventListener('click',()=>{if(dirty)load();else if(frames){index=0;render();}});
    find('[data-default]').addEventListener('click',scenario);
    requirePrediction.addEventListener('change',()=>{next.disabled=dirty||!frames||index===frames.length-1||(requirePrediction.checked&&!selected);});
    find('[data-expand]').addEventListener('click',()=>{if(expanded===root){close();return;}close();expanded=root;focusBefore=find('[data-expand]');root.classList.add('alp-expanded');root.setAttribute('role','dialog');root.setAttribute('aria-modal','true');document.body.style.overflow='hidden';focusBefore.textContent='Voltar ao caderno';focusBefore.focus();followActive();});
    resize();scenario();
  });
  document.querySelectorAll('[data-symbol-question]').forEach(root=>{root.querySelectorAll('[data-answer]').forEach(b=>b.addEventListener('click',()=>{const ok=b.dataset.answer===root.dataset.symbolQuestion;const feedback=root.querySelector('[data-feedback]');feedback.textContent=ok?'Correto. Explique a ação antes de escolher o formato.':'Reveja a legenda: dispositivo de entrada, transformação e saída têm funções diferentes.';feedback.dataset.correct=String(ok);}));});
})();
