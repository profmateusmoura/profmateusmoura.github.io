// Eventos em DOM mínimo. Este teste não substitui inspeção visual no navegador.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const model=require('./flow-model.js'),graphs=JSON.parse(fs.readFileSync(path.join(__dirname,'generated/data.json'),'utf8'));
let active=null;const all=e=>e.children.flatMap(c=>[c,...all(c)]);
function matches(e,s){return s.split(',').some(q=>{q=q.trim();if(q.startsWith('[')){const m=q.match(/^\[data-([\w-]+)\]$/);if(m)return m[1].replace(/-([a-z])/g,(_,c)=>c.toUpperCase()) in e.dataset;return q==='a[href]'&&e.tagName==='a';}if(q.startsWith('.'))return q.slice(1).split('.').every(c=>e.className.split(' ').includes(c));return e.tagName===q;});}
class E{constructor(tag){this.tagName=tag;this.children=[];this.dataset={};this.listeners={};this.style={};this.attributes={};this._text='';this._value='';this.disabled=false;this.className='';this.classList={add:n=>{if(!this.className.split(' ').includes(n))this.className+=' '+n;},remove:n=>{this.className=this.className.split(' ').filter(v=>v!==n).join(' ');},toggle:(n,yes)=>{if(yes)this.classList.add(n);else this.classList.remove(n);}};}
set value(v){this._value=String(v);}get value(){return this._value;}
set textContent(v){this._text=String(v);this.children=[];}get textContent(){return this._text+this.children.map(c=>c.textContent).join('');}
append(...nodes){for(const n of nodes){n.parent=this;this.children.push(n);if(this.tagName==='select'&&this.children.length===1)this.value=n.value;}}
replaceChildren(...nodes){this._text='';this.children=[];this.append(...nodes);}
addEventListener(k,f){(this.listeners[k]??=[]).push(f);}emit(k,e={}){if(k==='click'&&this.disabled)return;for(const f of this.listeners[k]||[])f(e);this.parent?.emit(k,e);}
querySelectorAll(s){return all(this).filter(n=>matches(n,s));}querySelector(s){return this.querySelectorAll(s)[0]||null;}
getAttribute(k){return this.attributes[k];}setAttribute(k,v){this.attributes[k]=v;}removeAttribute(k){delete this.attributes[k];}focus(){active=this;}getClientRects(){return [{}];}}
function node(root,tag,key){const n=new E(tag);if(key)n.dataset[key]='';root.append(n);return n;}
const roots=graphs.map(g=>{const r=new E('section');r.dataset.flowLab=g.id;for(const k of ['expand','apply','default','next','back','reset','focus'])node(r,'button',k);node(r,'svg','diagram').setAttribute('viewBox','0 0 1000 1200');node(r,'input','zoom').value='90';node(r,'output','zoomLabel');node(r,'select','scenario');node(r,'input','requirePrediction').checked=true;for(const k of ['inputs','status','feedback','options','viewport','vars','output','call','code'])node(r,'div',k);for(const n of Object.values(g.nodes)){const e=node(r,'g');e.dataset.node=n.id;e.className='flow-node';for(const k of ['next','yes','no','error'])if(n[k]){const edge=node(r,'g');edge.dataset.from=n.id;edge.dataset.to=n[k];edge.className='flow-edge';}}return r;});
const quiz=new E('section');quiz.dataset.symbolQuestion='manual';for(const value of ['manual','display'])node(quiz,'button','answer').dataset.answer=value;node(quiz,'p','feedback');
const body=new E('body');body.append(...roots,quiz);const document={body,createElement:t=>new E(t),get activeElement(){return active;},listeners:{},addEventListener(k,f){(this.listeners[k]??=[]).push(f);},querySelectorAll:s=>all(body).filter(n=>matches(n,s))};
vm.runInNewContext(fs.readFileSync(path.join(__dirname,'flow-ui.js'),'utf8'),{document,window:{ALPFlowModel:model,ALP_FLOW_DATA:Object.fromEntries(graphs.map(g=>[g.id,g]))}});
const get=(r,k)=>r.querySelector(`[data-${k}]`),click=(r,k)=>get(r,k).emit('click'),key=k=>document.listeners.keydown.forEach(f=>f({key:k}));
let cases=0;
for(let i=0;i<roots.length;i++){
 const r=roots[i],g=graphs[i],select=get(r,'scenario');assert.equal(get(r,'diagram').style.width,'900px');get(r,'zoom').value='120';get(r,'zoom').emit('input');assert.equal(get(r,'diagram').style.width,'1200px');assert.equal(get(r,'zoom-label').textContent,'120%');click(r,'focus');
 for(let j=0;j<g.scenarios.length;j++){
  select.value=j;select.emit('change');const frames=model.trace(g,g.scenarios[j].inputs);assert.equal(get(r,'back').disabled,true);assert.equal(get(r,'next').disabled,true);
  for(let step=0;step<frames.length-1;step++){
   const buttons=get(r,'options').children,wrong=buttons.find(b=>b.textContent!==g.nodes[frames[step].next].label);if(wrong){wrong.emit('click');assert.equal(get(r,'next').disabled,true);}
   const right=buttons.find(b=>b.textContent===g.nodes[frames[step].next].label);assert.ok(right);right.emit('click');assert.equal(get(r,'next').disabled,false);click(r,'next');
   assert.equal(r.querySelector('.flow-node.active').dataset.node,frames[step+1].node);
  }
  assert.equal(get(r,'next').disabled,true);assert.equal(get(r,'output').textContent,frames.at(-1).output.join('\n')||'Nenhuma saída produzida por print até aqui.');
  click(r,'back');assert.equal(r.querySelector('.flow-node.active').dataset.node,frames.at(-2).node);click(r,'reset');assert.match(get(r,'status').textContent,/Etapa 1\//);cases++;
 }
 const free=get(r,'require-prediction');free.checked=false;free.emit('change');click(r,'next');assert.match(get(r,'status').textContent,/Etapa 2\//);
 const field=get(r,'inputs').querySelector('textarea');if(field){get(r,'inputs').querySelectorAll('textarea').forEach(f=>f.value='');field.emit('input');assert.equal(get(r,'next').disabled,true);click(r,'apply');assert.match(get(r,'status').textContent,/Faltam entradas/);assert.equal(r.querySelector('.flow-node.active'),null);click(r,'default');assert.match(get(r,'status').textContent,/Etapa 1\//);}
 click(r,'expand');assert.equal(r.attributes['aria-modal'],'true');assert.equal(body.style.overflow,'hidden');key('Escape');assert.equal(body.style.overflow,'');assert.equal(active,get(r,'expand'));
}
quiz.children[1].emit('click');assert.equal(get(quiz,'feedback').dataset.correct,'false');quiz.children[0].emit('click');assert.equal(get(quiz,'feedback').dataset.correct,'true');
click(roots[0],'expand');click(roots[1],'expand');assert.ok(!roots[0].className.includes('alp-expanded'));key('Escape');
console.log(`OK: 32 laboratórios, ${cases} percursos com previsão, voltar/reiniciar, edição, erro, exploração livre, ampliação e quiz. DOM mínimo; sem inspeção visual do navegador.`);
