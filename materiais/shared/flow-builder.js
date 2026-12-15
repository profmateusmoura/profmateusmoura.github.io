(()=>{
'use strict';
const M=window.FlowBuilderModel,bank=window.FLOW_QUESTION_BANK,$=id=>document.getElementById(id),NS='http://www.w3.org/2000/svg';
if(!M||!bank||!$('fb-canvas'))return;
let graph={version:1,nodes:[],edges:[]},selected=null,question=bank[0].id,excerpt='',history=[],drag=null;
const svg=$('fb-canvas'),surface=$('fb-surface');
function status(s){$('fb-status').textContent=s;}
function key(){return'flow-builder-v1:'+question;}
function persist(){try{localStorage.setItem(key(),JSON.stringify({...graph,prompt:$('fb-prompt').value}));status('Rascunho salvo neste navegador.');}catch{status('Não foi possível salvar no navegador. Baixe o JSON para guardar o trabalho.');}}
function checkpoint(){history.push(JSON.stringify(graph));if(history.length>40)history.shift();}
function el(name,attrs={},text){const n=document.createElementNS(NS,name);for(const[k,v]of Object.entries(attrs))n.setAttribute(k,v);if(text!==undefined)n.textContent=text;return n;}
function shape(type){
 const common={fill:'var(--paper,#fff)',stroke:'currentColor','stroke-width':2};
 if(type==='decision')return el('polygon',{...common,points:'110,0 220,55 110,110 0,55'});
 if(type==='input')return el('polygon',{...common,points:'25,10 220,10 195,100 0,100'});
 if(type==='manual')return el('polygon',{...common,points:'0,28 220,5 220,100 0,100'});
 if(type==='output')return el('path',{...common,d:'M25 10 H185 Q235 55 185 100 H25 L0 55 Z'});
 if(type==='preparation')return el('polygon',{...common,points:'25,10 195,10 220,55 195,100 25,100 0,55'});
 if(type==='delay')return el('path',{...common,d:'M0 10 H165 A45 45 0 0 1 165 100 H0 Z'});
 if(type==='storage')return el('path',{...common,d:'M0 25 C0 0 220 0 220 25 V85 C220 115 0 115 0 85 Z M0 25 C0 50 220 50 220 25'});
 if(type==='connector')return el('circle',{...common,cx:110,cy:55,r:48});
 const rect=el('rect',{...common,x:0,y:10,width:220,height:90,rx:type==='terminal'?38:2});
 if(type!=='subroutine')return rect;
 const group=el('g');group.append(rect,el('path',{d:'M15 10 V100 M205 10 V100',stroke:'currentColor','stroke-width':2}));return group;
}
function words(text,max=24){const lines=[];let line='';for(const word of text.split(/\s+/)){if((line+' '+word).trim().length>max&&line){lines.push(line);line=word;}else line=(line+' '+word).trim();}if(line)lines.push(line);return lines.slice(0,4);}
function draw(){
 svg.replaceChildren();const defs=el('defs'),marker=el('marker',{id:'fb-arrow',viewBox:'0 0 10 10',refX:9,refY:5,markerWidth:8,markerHeight:8,orient:'auto-start-reverse'});marker.append(el('path',{d:'M0 0 L10 5 L0 10 Z',fill:'currentColor'}));defs.append(marker);svg.append(defs);
 const width=Math.max(1200,...graph.nodes.map(n=>n.x+310)),height=Math.max(850,...graph.nodes.map(n=>n.y+210));svg.setAttribute('viewBox',`0 0 ${width} ${height}`);svg.style.width=width+'px';svg.style.height=height+'px';
 graph.edges.forEach((e,i)=>{const a=graph.nodes.find(n=>n.id===e.from),b=graph.nodes.find(n=>n.id===e.to);let path;
 if(b.x>a.x+230&&Math.abs(a.y-b.y)<80){const gap=(a.x+220+b.x)/2;path=`M${a.x+220} ${a.y+55} H${gap} V${b.y+55} H${b.x}`;}
 else if(b.y>a.y+115&&Math.abs(a.x-b.x)<180){const mid=(a.y+110+b.y)/2;path=`M${a.x+110} ${a.y+110} V${mid} H${b.x+110} V${b.y}`;}
 else{const lane=Math.max(a.x,b.x)+250+(i%5)*14;path=`M${a.x+220} ${a.y+55} H${lane} V${b.y-18} H${b.x+110} V${b.y}`;}
 svg.append(el('path',{d:path,fill:'none',stroke:'currentColor','stroke-width':2,'marker-end':'url(#fb-arrow)'}));
 if(e.label)svg.append(el('text',{x:a.x+123,y:a.y+130,fill:'currentColor','font-size':14,'paint-order':'stroke',stroke:'var(--paper,#fff)','stroke-width':5},e.label));
 });
 for(const n of graph.nodes){const g=el('g',{transform:`translate(${n.x},${n.y})`,tabindex:0,role:'button','aria-label':`${n.id}: ${M.types[n.type]}. ${n.label}. Enter para editar.`,'data-node':n.id});g.append(shape(n.type));
 const lines=words(n.label),text=el('text',{x:110,y:55-(lines.length-1)*9,'text-anchor':'middle',fill:'currentColor','font-size':14,'pointer-events':'none'});lines.forEach((line,i)=>text.append(el('tspan',{x:110,dy:i?18:0},line)));g.append(text,el('title',{},`${M.types[n.type]}: ${n.label}\nTrecho original: ${n.origin||'bloco criado livremente'}`));if(n.id===selected)g.setAttribute('class','fb-selected');
 g.addEventListener('click',()=>pick(n.id));g.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();pick(n.id);}if(e.key.startsWith('Arrow')){e.preventDefault();checkpoint();n.x=Math.max(0,Math.min(3500,n.x+(e.key==='ArrowRight'?20:e.key==='ArrowLeft'?-20:0)));n.y=Math.max(0,Math.min(3500,n.y+(e.key==='ArrowDown'?20:e.key==='ArrowUp'?-20:0)));pick(n.id);persist();svg.querySelector(`[data-node="${n.id}"]`)?.focus();}});
 g.addEventListener('pointerdown',e=>{if(e.button!==0)return;checkpoint();drag={id:n.id,x:e.clientX,y:e.clientY,ox:n.x,oy:n.y};g.setPointerCapture(e.pointerId);});
 g.addEventListener('pointermove',e=>{if(!drag||drag.id!==n.id)return;n.x=Math.max(0,Math.min(3500,drag.ox+e.clientX-drag.x));n.y=Math.max(0,Math.min(3500,drag.oy+e.clientY-drag.y));g.setAttribute('transform',`translate(${n.x},${n.y})`);});
 g.addEventListener('pointerup',()=>{if(drag){drag=null;pick(n.id);persist();}});svg.append(g);
 }
 for(const name of ['fb-from','fb-to','fb-node']){const select=$(name),old=select.value;select.replaceChildren();select.append(new Option(name==='fb-node'?'Escolha um bloco':'Selecione', ''));for(const n of graph.nodes)select.append(new Option(`${n.id} · ${n.label.slice(0,40)}`,n.id));if(graph.nodes.some(n=>n.id===old))select.value=old;}
 $('fb-delete').disabled=!selected;$('fb-update').disabled=!selected;$('fb-undo').disabled=!history.length;
 const connections=$('fb-connections');connections.replaceChildren();graph.edges.forEach((edge,i)=>{const row=document.createElement('li'),button=document.createElement('button');row.textContent=`${edge.from} → ${edge.to}${edge.label?' · '+edge.label:''} `;button.type='button';button.textContent='Remover conexão';button.addEventListener('click',()=>{checkpoint();graph.edges.splice(i,1);draw();persist();});row.append(button);connections.append(row);});
}
function pick(id){selected=id;const n=graph.nodes.find(n=>n.id===id);if(!n)return;$('fb-label').value=n.label;$('fb-type').value=n.type;$('fb-origin').textContent=n.origin||'Sem trecho associado.';$('fb-x').value=n.x;$('fb-y').value=n.y;draw();$('fb-node').value=id;status('Bloco selecionado. Edite o texto ou símbolo e clique em Atualizar.');}
function capture(){const selection=window.getSelection();if(selection&&selection.rangeCount&&$('fb-text').contains(selection.anchorNode)&&$('fb-text').contains(selection.focusNode)&&selection.toString().trim()){excerpt=selection.toString().trim().slice(0,4000);$('fb-selection').textContent=excerpt;}}
function load(id){$('fb-review').replaceChildren();question=id;selected=null;history=[];excerpt='';graph={version:1,nodes:[],edges:[]};const q=bank.find(q=>q.id===id);$('fb-text').textContent=q.text;$('fb-prompt').value=q.text;$('fb-selection').textContent='Selecione um trecho do enunciado acima.';$('fb-label').value='';$('fb-origin').textContent='Sem trecho associado.';
 try{const saved=JSON.parse(localStorage.getItem(key())||'null');if(saved){graph=M.validate(saved);if(id==='livre'&&typeof saved.prompt==='string'&&saved.prompt.length<=20000){$('fb-text').textContent=saved.prompt;$('fb-prompt').value=saved.prompt;}}}catch{status('Rascunho inválido; abra seu JSON de backup ou comece novamente.');}
 draw();status('Questão aberta. Seu rascunho é separado dos demais.');}
for(const[type,label]of Object.entries(M.types)){const figure=document.createElement('figure'),preview=el('svg',{viewBox:'-5 -5 230 120',width:180,height:95,'aria-label':label,role:'img'});preview.append(shape(type));const caption=document.createElement('figcaption');caption.textContent=label;figure.append(preview,caption);$('fb-legend').append(figure);}
for(const q of bank)$('fb-question').append(new Option(`${q.id} · ${q.title}`,q.id));for(const[type,label]of Object.entries(M.types))$('fb-type').append(new Option(label,type));
$('fb-text').addEventListener('mouseup',capture);$('fb-text').addEventListener('keyup',capture);document.addEventListener('selectionchange',capture);
$('fb-use').addEventListener('click',()=>{capture();if(!excerpt)return status('Selecione um trecho dentro do enunciado.');$('fb-origin').textContent=excerpt;$('fb-label').value=excerpt.slice(0,220);$('fb-label').focus();status('Resuma com suas palavras: por exemplo, “Leia a temperatura do sensor” → “Ler temperatura”. O enunciado original permanece intacto.');});
$('fb-clear-selection').addEventListener('click',()=>{excerpt='';selected=null;$('fb-selection').textContent='Sem trecho associado; crie um bloco livre.';$('fb-origin').textContent='Sem trecho associado.';$('fb-label').value='';draw();$('fb-label').focus();});
$('fb-add').addEventListener('click',()=>{const label=$('fb-label').value.trim();if(!label)return status('Escreva um texto curto para o bloco.');if(graph.nodes.length>=200)return status('Limite de 200 blocos por questão.');checkpoint();let next=1;while(graph.nodes.some(n=>n.id==='n'+next))next++;const id='n'+next;graph.nodes.push({id,type:$('fb-type').value,label,origin:excerpt,x:40+(graph.nodes.length%3)*290,y:40+Math.floor(graph.nodes.length/3)*170});selected=id;draw();persist();pick(id);});
$('fb-update').addEventListener('click',()=>{const n=graph.nodes.find(n=>n.id===selected);if(!n)return;const label=$('fb-label').value.trim(),x=Number($('fb-x').value),y=Number($('fb-y').value);if(!label||!Number.isFinite(x)||!Number.isFinite(y)||x<0||x>3500||y<0||y>3500)return status('Informe texto e coordenadas de 0 a 3500.');checkpoint();Object.assign(n,{label,type:$('fb-type').value,x,y});draw();persist();});
$('fb-delete').addEventListener('click',()=>{if(!selected)return;checkpoint();graph=M.remove(graph,selected);selected=null;draw();persist();});
$('fb-node').addEventListener('change',e=>pick(e.target.value));
$('fb-connect').addEventListener('click',()=>{const e={from:$('fb-from').value,to:$('fb-to').value,label:$('fb-edge-label').value.trim()};if(!e.from||!e.to)return status('Escolha origem e destino.');try{const next=M.validate({...graph,edges:[...graph.edges,e]});checkpoint();graph=next;draw();persist();}catch(error){status(error.message);}});
$('fb-undo').addEventListener('click',()=>{if(!history.length)return;graph=JSON.parse(history.pop());selected=null;draw();persist();});
$('fb-question').addEventListener('change',e=>load(e.target.value));
$('fb-prompt-apply').addEventListener('click',()=>{if(question!=='livre')return status('Escolha “Texto livre” para criar um enunciado próprio.');$('fb-text').textContent=$('fb-prompt').value;persist();});
$('fb-check').addEventListener('click',()=>{const list=$('fb-review');list.replaceChildren();M.review(graph).forEach(message=>{const row=document.createElement('li');row.textContent=message;list.append(row);});});
function download(data,type,name){const url=URL.createObjectURL(new Blob([data],{type})),a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);}
$('fb-json').addEventListener('click',()=>download(JSON.stringify({...graph,prompt:$('fb-prompt').value},null,2),'application/json',question+'-fluxograma.json'));
$('fb-svg').addEventListener('click',()=>{const clone=svg.cloneNode(true);clone.querySelectorAll('[tabindex]').forEach(n=>{n.removeAttribute('tabindex');n.removeAttribute('class');});clone.setAttribute('xmlns',NS);clone.setAttribute('color','#183128');clone.querySelectorAll('[fill]').forEach(n=>{if(n.getAttribute('fill').includes('var('))n.setAttribute('fill','#fff');});clone.querySelectorAll('[stroke]').forEach(n=>{if(n.getAttribute('stroke').includes('var('))n.setAttribute('stroke','#fff');});clone.style.color='#183128';download(new XMLSerializer().serializeToString(clone),'image/svg+xml',question+'-fluxograma.svg');});
$('fb-file').addEventListener('change',async e=>{const file=e.target.files[0];if(!file)return;if(file.size>4000000)return status('Arquivo maior que 4 MB.');try{const data=JSON.parse(await file.text()),next=M.validate(data);checkpoint();graph=next;selected=null;if(question==='livre'&&typeof data.prompt==='string'&&data.prompt.length<=20000){$('fb-prompt').value=data.prompt;$('fb-text').textContent=data.prompt;}draw();persist();}catch(error){status(error.message);}finally{e.target.value='';}});
$('fb-expand').addEventListener('click',()=>{const expanded=surface.classList.toggle('fb-expanded');$('fb-expand').textContent=expanded?'Voltar à página':'Ampliar área de desenho';$('fb-expand').setAttribute('aria-expanded',String(expanded));});document.addEventListener('keydown',e=>{if(e.key==='Escape'&&surface.classList.contains('fb-expanded')){$('fb-expand').click();$('fb-expand').focus();}});
surface.addEventListener('keydown',e=>{if(e.key!=='Tab'||!surface.classList.contains('fb-expanded'))return;const focusable=[...surface.querySelectorAll('button,input,[tabindex]')].filter(n=>!n.disabled&&n.getClientRects().length);const first=focusable[0],last=focusable.at(-1);if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus();}else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus();}});
const requested=new URLSearchParams(location.search).get('questao');if(bank.some(q=>q.id===requested))question=requested;$('fb-question').value=question;load(question);
})();
