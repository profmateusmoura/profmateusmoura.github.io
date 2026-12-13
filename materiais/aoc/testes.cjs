const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),fixtures=require('./fixtures-testes.json');
let actions=0,initializers=0;
function setup(n){
 const map=new Map(),events=[];class Element{constructor(d={}){Object.assign(this,{value:d.value||'0',style:{},textContent:'',children:[],attrs:d,listeners:{},className:'',disabled:false});this.classList={toggle(){},add(){},remove(){}};}set innerHTML(s){this.html=String(s);this.children=[];}get innerHTML(){return this.html||'';}addEventListener(k,fn){this.listeners[k]=fn;}setAttribute(k,v){this.attrs[k]=v;}getAttribute(k){return this.attrs[k]||null;}appendChild(e){this.children.push(e);}append(...e){this.children.push(...e);}querySelectorAll(){return [];}querySelector(){return null;}}
 for(const [id,d]of Object.entries(fixtures[n-1].ids))map.set(id,new Element(d));
 const get=id=>map.get(id)||null,ctx={console,ArrayBuffer,DataView,Math,Number,Object,parseInt,parseFloat,isNaN,Map,Set,Infinity,setInterval:()=>1,clearInterval(){},setTimeout:()=>1,clearTimeout(){},document:{hidden:false,getElementById:get,addEventListener:(t,f)=>{if(t==='DOMContentLoaded')events.push(f);},createElement:()=>new Element(),querySelectorAll:()=>[]}};
 ctx.window=ctx;vm.createContext(ctx);vm.runInContext(fs.readFileSync(__dirname+'/js/cap'+n+'-sims.js','utf8'),ctx);
 for(const f of events){f();initializers+=6;}
 return {ctx,get};
}
for(let n=1;n<=8;n++){
 const {ctx,get}=setup(n);
 for(const action of fixtures[n-1].actions){if(/^\s*(?:window\.)?(?:lab\d|runLab)/.test(action)){vm.runInContext(action,ctx);actions++;}}
 console.log('Capítulo',n,'inicialização e ações estáticas OK');
}
const {ctx:c,get:g}=setup(7);
assert.equal(c.encodeRV32I('ADD',3,1,2,0),0x002081b3);
assert.equal(c.encodeRV32I('SW',0,1,2,8),0x0020a423);
const sign=(v,w)=>(v<<(32-w))>>(32-w);
function decode(word,op){if(op==='ADDI')return word>>20;if(op==='SW')return sign(((word>>>25)<<5)|((word>>>7)&31),12);if(op==='BEQ')return sign(((word>>>31)<<12)|(((word>>>7)&1)<<11)|(((word>>>25)&63)<<5)|(((word>>>8)&15)<<1),13);return sign(((word>>>31)<<20)|(((word>>>12)&255)<<12)|(((word>>>20)&1)<<11)|(((word>>>21)&1023)<<1),21);}
let enc=0;
for(const [op,min,max,step]of [['ADDI',-2048,2047,1],['SW',-2048,2047,1],['BEQ',-4096,4094,2],['JAL',-1048576,1048574,512]]){for(let i=min;i<=max;i+=step){assert.equal(decode(c.encodeRV32I(op,1,2,3,i),op),i);enc++;}for(const v of [min,max])assert.equal(decode(c.encodeRV32I(op,1,2,3,v),op),v);}
assert.throws(()=>c.encodeRV32I('ADDI',1,0,0,2048));assert.throws(()=>c.encodeRV32I('BEQ',0,1,2,3));assert.throws(()=>c.encodeRV32I('ADD',32,1,2,0));
for(const [prog,address,result]of [['loop','00',6],['logic','04',6],['jal','08',30]]){c.lab75LoadProg(prog);for(let k=0;k<40;k++)c.lab75Step();assert.ok(g('lab75-ram').innerHTML.includes('RAM[0x'+address+']</div><div class="readout-val">'+result));assert.ok(g('lab75-regs').innerHTML.includes('x31'));}
const {ctx:f,get:fg}=setup(1);
for(const [word,kind]of [[0,'Zero Positivo'],[0x80000000,'Zero Negativo'],[1,'Subnormal'],[0x3f800000,'Normalizado'],[0x7f800000,'Infinito'],[0x7fc00000,'NaN']]){f.lab16Preset(word);assert.ok(fg('lab16-class').textContent.includes(kind));}
const {ctx:p,get:pg}=setup(8);p.lab86ResetBHT();p.lab86RunLoopBHT();assert.ok(pg('bht-stats').innerHTML.includes('(9/12)'));assert.ok(pg('bht-stats').innerHTML.includes('(7/12)'));
console.log('OK:',initializers,'inicializadores,',actions,'ações,',enc,'codificações/decodificações de imediatos, três programas e binary32/BHT.');

