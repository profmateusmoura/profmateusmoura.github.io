// DOM mínimo para conferir eventos e estados. Não substitui inspeção visual no navegador.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const assets=path.resolve(__dirname,'../assets'),model=require(path.join(assets,'poo-labs-model.js'));
let active=null;
const all=e=>e.children.flatMap(x=>[x,...all(x)]);
function matches(e,sel){return sel.split(',').some(s=>{s=s.trim();if(s.startsWith('[')){const m=s.match(/^\[data-([\w-]+)\]$/);return m&&m[1].replace(/-([a-z])/g,(_,c)=>c.toUpperCase()) in e.dataset;}return e.tagName===s;});}
class E{
 constructor(tag){this.tagName=tag;this.children=[];this.dataset={};this.listeners={};this.style={};this.attributes={};this._text='';this._value='';this.disabled=false;this.className='';this.classList={add:n=>{this.className+=' '+n;},remove:n=>{this.className=this.className.split(' ').filter(x=>x!==n).join(' ');}};}
 set value(v){this._value=String(v);}get value(){return this._value;}
 get valueAsNumber(){return this.value.trim()===''?NaN:Number(this.value);}
 set textContent(v){this._text=String(v);this.children=[];}get textContent(){return this._text+this.children.map(c=>c.textContent).join('');}
 append(...nodes){for(const n of nodes){n.parent=this;this.children.push(n);if(this.tagName==='select'&&this.children.length===1)this.value=n.value;}}
 replaceChildren(...nodes){this._text='';this.children=[];this.append(...nodes);}
 addEventListener(k,fn){(this.listeners[k]??=[]).push(fn);}
 emit(k,event={}){if(k==='click'&&this.disabled)return;for(const f of this.listeners[k]||[])f(event);this.parent?.emit(k,event);}
 querySelectorAll(s){return all(this).filter(e=>matches(e,s));}querySelector(s){return this.querySelectorAll(s)[0]||null;}
 setAttribute(k,v){this.attributes[k]=v;}removeAttribute(k){delete this.attributes[k];}
 focus(){active=this;}
}
function node(root,tag,key){const e=new E(tag);if(key)e.dataset[key]='';root.append(e);return e;}
const roots=Object.keys(model.config).map(n=>{const r=new E('section');r.dataset.pooLab=n;node(r,'h3');for(const key of ['expand','back','next','reset','check'])node(r,'button',key);for(const key of ['controls','cards','status','operation','prompt','stepCount','feedback'])node(r,'div',key);node(r,'input','prediction');node(r,'details');return r;});
const quizzes=[1,2,3].map(n=>{const r=new E('section');r.dataset.codeChallenge='';r.dataset.expected=n===1?'True\nFalse':n===2?'500':'0';node(r,'textarea');node(r,'p','feedback');node(r,'button','check');node(r,'button','reset');node(r,'details');return r;});
const body=new E('body');body.append(...roots,...quizzes);
const document={createElement:t=>new E(t),body,get activeElement(){return active;},listeners:{},addEventListener(k,fn){(this.listeners[k]??=[]).push(fn);},querySelectorAll:s=>all(body).filter(e=>matches(e,s))};
const context=vm.createContext({window:{POOLabs:model},document});vm.runInContext(fs.readFileSync(path.join(assets,'poo.js'),'utf8'),context);
const click=(r,key)=>r.querySelector(`[data-${key}]`).emit('click');
for(const r of roots){
 const topic=Number(r.dataset.pooLab),conf=model.config[topic];assert.equal(r.querySelector('[data-back]').disabled,true);assert.match(r.querySelector('[data-status]').textContent,/Etapa 1\//);
 click(r,'check');assert.match(r.querySelector('[data-feedback]').textContent,/Registre/);
 const prediction=r.querySelector('[data-prediction]');prediction.value=model.simulate(topic).answer;click(r,'check');assert.equal(r.querySelector('[data-feedback]').dataset.correct,'true');
 prediction.value='1.5';prediction.emit('input');assert.equal(r.querySelector('[data-feedback]').textContent,'');assert.equal(r.querySelector('[data-feedback]').dataset.correct,undefined);click(r,'check');assert.match(r.querySelector('[data-feedback]').textContent,/inteiro/);prediction.value=model.simulate(topic).answer;click(r,'check');
 click(r,'reset');const length=model.simulate(topic).frames.length;for(let step=1;step<length;step++)click(r,'next');assert.equal(r.querySelector('[data-next]').disabled,true);assert.ok(r.querySelector('[data-cards]').children.length>=2);click(r,'back');assert.ok(r.querySelector('[data-status]').textContent.startsWith('Etapa '+(length-1)));
 const select=r.querySelector('select');for(const [mode] of conf.modes){select.value=mode;select.emit('change');assert.match(r.querySelector('[data-status]').textContent,/Etapa 1/);}
 const field=r.querySelector('[data-controls]').querySelector('input');if(field){field.value='';field.emit('input');assert.equal(r.querySelector('[data-next]').disabled,true);assert.equal(r.querySelector('[data-feedback]').textContent,'');assert.equal(r.querySelector('[data-feedback]').dataset.correct,undefined);assert.equal(r.querySelector('[data-step-count]').textContent,'—');click(r,'check');assert.match(r.querySelector('[data-feedback]').textContent,/Corrija/);}
 click(r,'reset');assert.match(r.querySelector('[data-status]').textContent,/Etapa 1/);assert.equal(prediction.value,'');assert.equal(select.value,conf.modes[0][0]);assert.equal(r.querySelector('[data-feedback]').dataset.correct,undefined);
 click(r,'expand');assert.match(r.className,/poo-expanded/);assert.equal(body.style.overflow,'hidden');for(const f of document.listeners.keydown)f({key:'Escape'});assert.doesNotMatch(r.className,/poo-expanded/);assert.equal(body.style.overflow,'');assert.equal(active,r.querySelector('[data-expand]'));
}
for(const r of quizzes){click(r,'check');assert.match(r.querySelector('[data-feedback]').textContent,/Escreva/);r.querySelector('textarea').value='errado';click(r,'check');assert.equal(r.querySelector('details').open,true);r.querySelector('textarea').value=r.dataset.expected+'\n';click(r,'check');assert.equal(r.querySelector('[data-feedback]').dataset.correct,'true');click(r,'reset');assert.equal(r.querySelector('textarea').value,'');assert.equal(r.querySelector('details').open,false);}
// Trocar de atividade ampliada mantém apenas uma e restaura foco ao fechar.
click(roots[0],'expand');click(roots[1],'expand');assert.doesNotMatch(roots[0].className,/poo-expanded/);click(roots[1],'expand');assert.equal(body.style.overflow,'');
console.log('OK: eventos dos 17 laboratórios, modos, previsão, erros, retorno, reset, ampliação, Escape/foco e desafios de saída com DOM simulado.');
