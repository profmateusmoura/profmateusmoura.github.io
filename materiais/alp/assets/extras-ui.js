(() => {
  'use strict';
  const M=window.ALPExtras;if(!M)return;
  const make=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n;};
  function code(target,lines,blocks=false){
    target.replaceChildren();let previous=null,group=target;
    lines.forEach((item,i)=>{
      if(blocks&&item.block){if(previous!==item.block){group=make('span','x-block x-block-'+item.block);group.setAttribute('aria-label','Nível 1 · '+item.block);target.append(group);}}
      else group=target;
      const line=make('span','x-code-line',item.text+'\n');line.dataset.sync=item.token;line.dataset.line=String(i);line.dataset.number=String(i+1);line.tabIndex=0;line.setAttribute('role','button');line.setAttribute('aria-label','Linha '+(i+1)+': '+item.text.trim());group.append(line);previous=item.block||null;
    });
  }
  function synchronize(root){
    const link=key=>root.querySelectorAll('[data-sync]').forEach(n=>n.classList.toggle('x-linked',n.dataset.sync===key));
    root.addEventListener('mouseover',e=>{const n=e.target.closest?.('[data-sync]');if(n&&root.contains(n)&&!root.classList.contains('x-syntax-error')){link(n.dataset.sync);if(n.classList.contains('x-code-line'))follow(root,true);}});
    root.addEventListener('focusin',e=>{const n=e.target.closest?.('[data-sync]');if(n&&root.contains(n)&&!root.classList.contains('x-syntax-error')){link(n.dataset.sync);if(n.classList.contains('x-code-line'))follow(root,true);}});
    root.addEventListener('click',e=>{const n=e.target.closest?.('[data-sync]');if(n&&root.contains(n)&&!root.classList.contains('x-syntax-error')){link(n.dataset.sync);if(n.classList.contains('x-code-line'))follow(root,true);}});
    root.addEventListener('mouseleave',()=>link(null));root.addEventListener('focusout',e=>{if(!root.contains(e.relatedTarget))link(null);});
    root.addEventListener('keydown',e=>{if(['Enter',' '].includes(e.key)){const n=e.target.closest?.('[data-sync]');if(n){e.preventDefault();link(n.dataset.sync);}}});
  }
  const mark=(root,token)=>root.querySelectorAll('[data-sync]').forEach(n=>{const yes=n.dataset.sync===token;n.classList.toggle('x-current',yes);if(yes)n.setAttribute('aria-current','step');else n.removeAttribute('aria-current');});
  function follow(root,linked=false){const n=root.querySelector(linked?'.x-svg-node.x-linked':'.x-svg-node.x-current'),v=n?.closest('.x-diagram-viewport');if(!v||!n.getBoundingClientRect)return;const a=n.getBoundingClientRect(),b=v.getBoundingClientRect();if(a.top<b.top||a.bottom>b.bottom)v.scrollTop+=a.top-b.top-v.clientHeight/2+a.height/2;if(a.left<b.left||a.right>b.right)v.scrollLeft+=a.left-b.left-v.clientWidth/2+a.width/2;}
  function steps(root,build,render){
    const find=s=>root.querySelector('[data-x-'+s+']');let index=0,data=build();
    const show=(scroll=false)=>{render(data,index);if(scroll)follow(root);find('back').disabled=index===0;find('next').disabled=index===data.frames.length-1;};
    find('back').addEventListener('click',()=>{if(index>0){index--;show(true);}});find('next').addEventListener('click',()=>{if(index<data.frames.length-1){index++;show(true);}});
    const reset=()=>{root.querySelectorAll('.x-linked').forEach(n=>n.classList.remove('x-linked'));data=build();index=0;root.querySelectorAll('.x-diagram-viewport').forEach(v=>{v.scrollTop=0;v.scrollLeft=0;});show(true);};find('reset').addEventListener('click',reset);reset();return reset;
  }
  function slotSymbol(kind){
    const ns='http://www.w3.org/2000/svg',svg=document.createElementNS(ns,'svg');svg.setAttribute('viewBox','0 0 260 105');svg.setAttribute('role','img');svg.setAttribute('aria-label',M.shapes.find(x=>x[0]===kind)?.[1]||'Escolha uma forma');svg.classList.add('x-slot-icon');svg.classList.add('x-kind-'+kind);
    if(!kind)return svg;
    function add(tag,attrs){const el=document.createElementNS(ns,tag);Object.entries(attrs).forEach(([k,v])=>el.setAttribute(k,String(v)));el.classList.add('x-symbol-shape');svg.append(el);return el;}
    const x=15,y=15,w=230,h=75;
    if(kind==='terminal')add('rect',{x,y,width:w,height:h,rx:38});
    else if(kind==='connector'){add('circle',{cx:130,cy:52,r:37});const t=add('text',{x:130,y:58,'text-anchor':'middle'});t.textContent='A';}
    else if(kind==='process'||kind==='subprogram'){add('rect',{x,y,width:w,height:h});if(kind==='subprogram')add('path',{d:'M27,15 V90 M233,15 V90',fill:'none'});}
    else if(kind==='comment')add('path',{d:'M245,15 H50 V90 H245 M15,52 H50',fill:'none','stroke-dasharray':'6 4'});
    else add('path',{d:kind==='manual'?'M15,32 L245,15 V90 H15 Z':kind==='preparation'?'M39,15 H221 L245,52 L221,90 H39 L15,52 Z':kind==='display'?'M32,15 H225 Q260,52 225,90 H32 L15,52 Z':'M130,15 L245,52 L130,90 L15,52 Z'});
    return svg;
  }
  document.querySelectorAll('[data-x-lab]').forEach(root=>{
    const find=key=>root.querySelector('[data-x-'+key+']');synchronize(root);
    if(root.dataset.xLab==='simple'){
      const reset=steps(root,()=>{const d=M.simple(Number(find('scenario').value));const label=root.querySelector('svg [data-sync="prepare"] text');if(label)label.textContent='quantidade ← '+find('scenario').value;code(find('code'),d.code);code(find('pseudo'),d.pseudo);return d;},(d,i)=>{const f=d.frames[i];mark(root,f.token);root.querySelectorAll('.x-branch-v,.x-branch-f').forEach(n=>n.classList.toggle('x-route-taken',i>=2&&n.classList.contains(Number(find('scenario').value)>0?'x-branch-v':'x-branch-f')));find('status').textContent=`Etapa ${i+1}/${d.frames.length} · ${f.message}`;find('output').textContent=f.out.join('\n')||'Nenhuma mensagem exibida.';});find('scenario').addEventListener('change',reset);
    }else if(root.dataset.xLab==='memory'){
      code(find('code'),M.memoryCode.map((text,i)=>({text,token:'memory-'+i})));
      steps(root,()=>({frames:M.memory()}),(d,i)=>{const f=d.frames[i],prior=d.frames[i-1];mark(root,f.line===null?null:'memory-'+f.line);find('status').textContent=`Etapa ${i+1}/${d.frames.length} · ${f.message}`;find('output').textContent=f.out.join('\n')||'Nenhuma saída.';const cards=find('memory');cards.replaceChildren();
        Object.entries(f.vars).forEach(([name,value])=>{const changed=f.changed.includes(name),card=make('article','x-memory-card'+(changed?' x-overwritten':''));card.append(make('strong','',name),make('span','x-type-badge',f.types[name]),make('code','x-value',M.format(value,f.types[name])));if(changed){const old=prior&&name in prior.vars?M.format(prior.vars[name],prior.types[name]):'sem valor';card.append(make('p','x-change','Mudou: '+old+' → '+M.format(value,f.types[name])));}else card.append(make('p','x-change','Preservado'));cards.append(card);});if(!Object.keys(f.vars).length)cards.append(make('p','',f.ended?'Nomes da execução encerrada não são restaurados numa nova execução.':'Nenhum nome recebeu valor.'));
      });
    }else if(root.dataset.xLab==='slots'){
      const rows=[];M.slots.forEach((slot,i)=>{const row=make('fieldset','x-slot'),legend=make('legend','',`${i+1} · ${slot.where}`);row.append(legend);const preview=make('div','x-slot-preview'),text=make('p','x-slot-instruction','Escolha a instrução.'),feedback=make('p','x-slot-feedback');feedback.setAttribute('role','status');
        const select=(title,options)=>{const label=make('label','alp-field',title),s=make('select');s.setAttribute('aria-label',title);const empty=make('option','','Selecione');empty.value='';s.append(empty);options.forEach(([value,title])=>{const o=make('option','',title);o.value=value;s.append(o);});label.append(s);row.append(label);return s;};
        const geometry=select('Forma da posição '+(i+1),M.shapes),instruction=select('Instrução da posição '+(i+1),M.instructions);row.append(preview,text,feedback);find('slots').append(row);
        const update=()=>{preview.replaceChildren(slotSymbol(geometry.value));text.textContent=M.instructions.find(x=>x[0]===instruction.value)?.[1]||'Escolha a instrução.';feedback.textContent='';row.classList.remove('x-slot-ok');find('status').textContent='Montagem alterada. Confira novamente quando terminar.';};geometry.addEventListener('change',update);instruction.addEventListener('change',update);rows.push({geometry,instruction,row,feedback,update});update();
      });
      find('check').addEventListener('click',()=>{const result=M.checkSlots(rows.map(r=>({shape:r.geometry.value,instruction:r.instruction.value})));result.forEach((v,i)=>{rows[i].row.classList.toggle('x-slot-ok',v.shape&&v.instruction);rows[i].feedback.textContent=v.shape&&v.instruction?'Forma e instrução corretas.':!v.shape&&!v.instruction?'Reveja a forma e a instrução desta ação.':!v.shape?'A instrução está adequada. Reveja a forma.':'A forma está adequada. Reveja a instrução.';});const correct=result.filter(v=>v.shape&&v.instruction).length;find('status').textContent=correct===rows.length?'7/7 posições conferidas. Agora conecte V e F no caderno e teste os dois caminhos.':correct+'/7 posições completas. Use a função da ação para revisar as demais.';});
      const reset=()=>{rows.forEach(r=>{r.geometry.value='';r.instruction.value='';r.update();});find('status').textContent='Escolha forma e instrução em cada posição. A posição 5 pertence somente ao ramo V.';};find('reset').addEventListener('click',reset);reset();
    }else if(root.dataset.xLab==='conversion'){
      const update=()=>{const a=M.convert(find('value-a').value,find('type-a').value),b=M.convert(find('value-b').value,find('type-b').value);for(const [key,value] of [['a',a],['b',b]])find('converted-'+key).textContent=value.ok?'Resultado: '+M.format(value.value,value.type)+' · tipo '+value.type:value.error+': '+value.message;const sum=M.addition(a,b);find('output').textContent=sum.ok?M.format(a.value,a.type)+' + '+M.format(b.value,b.type)+' → '+M.format(sum.value,sum.type)+'\nTipo do resultado: '+sum.type:'Nenhum resultado válido para esta combinação.';find('status').textContent=sum.ok?(sum.type==='str'?'Texto: + concatena, preservando os caracteres.':'Números: + realiza uma soma numérica.'):(a.ok?(b.ok?sum.error+': '+sum.message:'Entrada B · '+b.error+': '+b.message):'Entrada A · '+a.error+': '+a.message);};
      for(const key of ['value-a','value-b'])find(key).addEventListener('input',update);for(const key of ['type-a','type-b'])find(key).addEventListener('change',update);
      function as(type){find('type-a').value=type;find('type-b').value=type;update();}find('text').addEventListener('click',()=>as('str'));find('number').addEventListener('click',()=>as('int'));find('reset').addEventListener('click',()=>{find('value-a').value='10';find('value-b').value='5';as('str');});update();
    }else if(root.dataset.xLab==='blocks'){
      const reset=steps(root,()=>{const d=M.blocks(Number(find('scenario').value),find('mode').value);const label=root.querySelector('svg [data-sync="quantity"] text');if(label)label.textContent='quantidade ← '+find('scenario').value;code(find('code'),d.code,true);root.classList.toggle('x-syntax-error',!!d.syntax);root.querySelectorAll('svg [data-sync]').forEach(n=>{n.tabIndex=d.syntax?-1:0;n.setAttribute('aria-disabled',String(!!d.syntax));});const branch=root.querySelector('[data-x-branch-f]');if(branch)branch.setAttribute('d',find('mode').value==='logical'?'M535,555 V718 H420':'M535,555 V620 H475');return d;},(d,i)=>{const f=d.frames[i];mark(root,f.token);if(d.syntax)root.querySelectorAll('svg [data-sync]').forEach(n=>{n.classList.remove('x-current');n.removeAttribute('aria-current');});find('status').textContent=`Etapa ${i+1}/${d.frames.length} · ${f.message}`;find('values').textContent=Object.entries(f.vars).map(([k,v])=>k+' = '+v).join(' · ')||'Nenhuma variável recebeu valor.';find('output').textContent=f.out.join('\n')||'Nenhuma saída.';});find('scenario').addEventListener('change',reset);find('mode').addEventListener('change',reset);const boundaries=()=>root.classList.toggle('x-show-boundaries',find('boundaries').checked);find('boundaries').addEventListener('change',boundaries);boundaries();
    }else if(root.dataset.xLab==='subprogram'){
      const update=()=>{const values=[[1200,10],[10000,15],[1200,0]][Number(find('scenario').value)],d=M.discount(...values);code(find('definition'),[{token:'function',text:'def calcular_desconto(preco, percentual):'},{token:'return',text:'    return preco * percentual // 100'}]);code(find('code'),[{token:'prepare',text:'preco = '+d.price},{token:'prepare',text:'percentual = '+d.rate},{token:'call',text:'desconto = calcular_desconto(preco, percentual)'},{token:'total',text:'total = preco - desconto'}]);find('status').textContent=`Argumentos: preco=${d.price}, percentual=${d.rate}. Retorno: ${d.discount}. O principal continua com total=${d.total}.`;find('output').textContent='Nenhuma saída: estes trechos calculam e retornam valores, mas não executam print.\nEstado final do principal: desconto = '+d.discount+'; total = '+d.total;};find('scenario').addEventListener('change',update);update();
    }
  });
})();
