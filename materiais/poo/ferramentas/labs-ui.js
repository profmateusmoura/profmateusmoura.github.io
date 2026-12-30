(() => {
  'use strict';
  const el=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n;};
  let expanded=null,previousFocus=null;
  function closeExpanded(){if(!expanded)return;const setup=expanded.querySelector('[data-trace-setup]');if(setup)setup.open=setup.dataset.wasOpen==='true';expanded.classList.remove('poo-expanded');expanded.removeAttribute('role');expanded.removeAttribute('aria-modal');expanded.querySelector('[data-expand]').textContent='Ampliar atividade';document.body.style.overflow='';previousFocus?.focus();expanded=null;}
  document.addEventListener('keydown',e=>{
    if(expanded&&(e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k')closeExpanded();
    if(e.key==='Escape')closeExpanded();
    if(e.key==='Tab'&&expanded){const nodes=[...expanded.querySelectorAll('button,input,select,summary')].filter(n=>!n.disabled);const first=nodes[0],last=nodes.at(-1);if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus();}else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus();}}
  },true);
  document.querySelectorAll('[data-poo-lab]').forEach(root=>{
    const topic=Number(root.dataset.pooLab),conf=window.POOLabs.config[topic];if(!conf)return;
    root.querySelector('h3').textContent=conf.title;
    let position=0,result;
    const controls=root.querySelector('[data-controls]');
    const fields={};
    conf.fields.forEach(([key,title,def])=>{const label=el('label','poo-field',title),input=el('input');input.type='number';input.step='1';input.min='-1000000';input.max='1000000';input.value=def;input.name=key;label.append(input);controls.append(label);fields[key]=input;});
    const modeLabel=el('label','poo-field','Cenário'),mode=el('select');mode.name='mode';conf.modes.forEach(([value,title])=>{const o=el('option','',title);o.value=value;mode.append(o);});modeLabel.append(mode);controls.append(modeLabel);
    const state=root.querySelector('[data-cards]'),status=root.querySelector('[data-status]'),code=root.querySelector('[data-operation]');
    const back=root.querySelector('[data-back]'),next=root.querySelector('[data-next]'),prediction=root.querySelector('[data-prediction]'),feedback=root.querySelector('[data-feedback]');
    const progress=root.querySelector('[data-trace-progress]'),finish=root.querySelector('[data-trace-finish]');
    if(progress)progress.addEventListener('input',()=>{if(result){position=Math.max(0,Math.min(result.frames.length-1,Number(progress.value)-1));draw();}});
    if(finish)finish.addEventListener('click',()=>{if(result){position=result.frames.length-1;draw();}});
    function draw(){const f=result.frames[position];state.replaceChildren();code.hidden=false;if(f.scene&&window.POOObjectView){window.POOObjectView.render(state,result,position);code.hidden=true;}else f.cards.forEach(c=>{const card=el('div','poo-object'+(c.changed?' changed':''));card.append(el('strong','',c.title));if(c.changed)card.append(el('span','poo-badge','Em foco nesta etapa'));c.lines.forEach(line=>card.append(el('span','',line)));state.append(card);});status.textContent=`Etapa ${position+1}/${result.frames.length}. ${f.message}`;code.textContent=f.code;back.disabled=position===0;next.disabled=position===result.frames.length-1;root.querySelector('[data-step-count]').textContent=`${position+1} de ${result.frames.length}`;if(progress){progress.disabled=false;progress.max=result.frames.length;progress.value=position+1;progress.setAttribute('aria-valuetext',`Etapa ${position+1} de ${result.frames.length}`);}if(finish)finish.disabled=position===result.frames.length-1;}
    function load(){feedback.textContent='';delete feedback.dataset.correct;prediction.value='';root.querySelector('[data-step-count]').textContent='—';try {const input=Object.fromEntries(Object.entries(fields).map(([k,n])=>[k,n.value.trim()===''?NaN:n.valueAsNumber]));input.mode=mode.value;result=window.POOLabs.simulate(topic,input);position=0;root.querySelector('[data-prompt]').textContent=result.prompt;feedback.textContent='';prediction.value='';draw();}catch(e){status.textContent=e.message;back.disabled=true;next.disabled=true;result=null;if(progress)progress.disabled=true;if(finish)finish.disabled=true;state.replaceChildren();code.hidden=false;code.textContent='Corrija os dados para iniciar.';}}
    controls.addEventListener('input',load);controls.addEventListener('change',load);
    back.addEventListener('click',()=>{if(result&&position>0){position--;draw();}});
    next.addEventListener('click',()=>{if(result&&position<result.frames.length-1){position++;draw();}});
    root.querySelector('[data-reset]').addEventListener('click',()=>{conf.fields.forEach(([key,,def])=>fields[key].value=def);mode.value=conf.modes[0][0];load();});
    prediction.addEventListener('input',()=>{feedback.textContent='';delete feedback.dataset.correct;});
    root.querySelector('[data-check]').addEventListener('click',()=>{delete feedback.dataset.correct;if(!result){feedback.textContent='Corrija as entradas primeiro.';return;}if(prediction.value.trim()===''){feedback.textContent='Registre sua previsão numérica antes de conferir.';return;}if(!Number.isInteger(prediction.valueAsNumber)){feedback.textContent='Use um número inteiro para registrar sua previsão.';return;}const ok=prediction.valueAsNumber===result.answer;feedback.textContent=ok?'Correto. Percorra as etapas e explique de onde veio o resultado.':`Ainda não. O resultado é ${result.answer}. Compare as etapas, identifique a primeira diferença e tente outro cenário.`;feedback.dataset.correct=String(ok);});
    const expand=root.querySelector('[data-expand]');expand.addEventListener('click',()=>{if(expanded===root){closeExpanded();return;}closeExpanded();expanded=root;previousFocus=expand;const setup=root.querySelector('[data-trace-setup]');if(setup){setup.dataset.wasOpen=String(setup.open);setup.open=false;}root.classList.add('poo-expanded');root.setAttribute('role','dialog');root.setAttribute('aria-modal','true');document.body.style.overflow='hidden';expand.textContent='Voltar ao caderno';expand.focus();});
    load();
  });
  document.querySelectorAll('[data-code-challenge]').forEach(root=>{
    const input=root.querySelector('textarea'),feedback=root.querySelector('[data-feedback]');
    const normalize=s=>s.replace(/\r/g,'').trim();
    input.addEventListener('input',()=>{feedback.textContent='';delete feedback.dataset.correct;});
    root.querySelector('[data-check]').addEventListener('click',()=>{delete feedback.dataset.correct;const answer=input.value;if(!answer.trim()){feedback.textContent='Escreva a saída prevista, uma linha por vez.';return;}const ok=normalize(answer)===normalize(root.dataset.expected);feedback.textContent=ok?'Previsão correta. Agora explique as instruções que produzem cada linha.':'Compare seu raciocínio com a saída comentada abaixo. Observe tipos, ordem e estado preservado.';feedback.dataset.correct=String(ok);root.querySelector('details').open=!ok;});
    root.querySelector('[data-reset]').addEventListener('click',()=>{input.value='';feedback.textContent='';delete feedback.dataset.correct;root.querySelector('details').open=false;});
  });
})();
