const assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs');
function make(native){
 const events={},body={classList:{toggle(){}}};
 let doc;
 class Node{
  constructor(){this.classes=new Set();this.classList={contains:k=>this.classes.has(k),add:k=>this.classes.add(k),remove:k=>this.classes.delete(k)};this.attrs={};this.events={};this.children=[];this.id='';}
  setAttribute(k,v){this.attrs[k]=v;} addEventListener(k,f){this.events[k]=f;}focus(){doc.activeElement=this;}getClientRects(){return [1];}closest(){return null;}
  querySelector(){return this.children.find(x=>x.className==='aoc-expand-button')||null;}
  querySelectorAll(){return this.children;}
  prepend(n){this.children.unshift(n);}
 }
 const panels=Array.from({length:48},()=>new Node()),origin=new Node();
 doc={body,activeElement:origin,fullscreenElement:null,querySelectorAll:()=>panels,querySelector:()=>panels.find(p=>p.classes.has('aoc-expanded')),createElement:()=>new Node(),addEventListener:(k,f)=>(events[k]||=[]).push(f)};
 function change(){(events.fullscreenchange||[]).forEach(f=>f());}
 doc.exitFullscreen=async()=>{doc.fullscreenElement=null;change();};
 panels.forEach(p=>{if(native!==undefined)p.requestFullscreen=async()=>{if(!native)throw Error('Blocked');doc.fullscreenElement=p;change();};});
 const context={document:doc};vm.createContext(context);
 const source=fs.readFileSync(__dirname+'/js/labs-fullscreen.js','utf8');
 vm.runInContext(source,context);vm.runInContext(source,context);
 return {doc,panels,origin,change};
}
(async()=>{
 for(const native of [true,false,undefined]){
  const {doc,panels,origin,change}=make(native);
  for(const panel of panels){
   assert.equal(panel.children.length,1,'exactly one control');
   const button=panel.children[0];doc.activeElement=origin;
   await button.events.click();
   assert.equal(button.attrs['aria-expanded'],'true');assert.equal(doc.activeElement,button);
   assert.equal(button.textContent,'Voltar ao material');
   const last={getClientRects:()=>[1],closest:()=>null,focus(){doc.activeElement=this;}};
   panel.children.push(last);doc.activeElement=last;let trapped=false;
   panel.events.keydown({key:'Tab',preventDefault(){trapped=true;}});
   assert.ok(trapped);assert.equal(doc.activeElement,button);
   if(native){await button.events.click();}
   else {panel.events.keydown({key:'Escape',preventDefault(){}});}
   assert.equal(button.attrs['aria-expanded'],'false');assert.equal(doc.activeElement,origin);
   assert.equal(button.textContent,'Abrir em tela inteira');
   panel.children.pop();
  }
 }
 console.log('OK: 48 laboratórios × nativo, bloqueado e indisponível; abertura, saída, Escape, foco, Tab e controle único.');
})().catch(e=>{console.error(e);process.exitCode=1;});

