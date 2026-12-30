(function(root){'use strict';
const assert=(ok,msg)=>{if(!ok)throw Error(msg);};
const signed=(v,w)=>v>=2**(w-1)?v-2**w:v;
function extend(v,from,to,sign){assert(Number.isInteger(from)&&from>=1&&from<=16&&Number.isInteger(to)&&to>=from&&to<=32,'Larguras inválidas');assert(Number.isInteger(v)&&v>=0&&v<2**from,'Valor fora da largura original');return sign&&v>=2**(from-1)?v+2**to-2**from:v;}
function nand(a,b){return 1-(a&b);}
function nandXor(a,b){const t=nand(a,b),p=nand(a,t),q=nand(b,t);return[t,p,q,nand(p,q)];}
function alu(a,b,w,op,invertA=false){assert(['AND','OR','ADD','SUB','SLT'].includes(op),'Operação inválida');assert([1,4,8].includes(w),'Largura inválida');const mask=2**w-1;assert(Number.isInteger(a)&&Number.isInteger(b)&&a>=0&&b>=0&&a<=mask&&b<=mask,'Operandos fora da largura');const aa=invertA?a^mask:a,sub=op==='SUB'||op==='SLT',bb=sub?b^mask:b;let carry=sub?1:0,rows=[],sum=0,carryInto=0;
for(let i=0;i<w;i++){const x=(aa>>i)&1,y=(bb>>i)&1,cin=carry,s=x^y^cin;carry=(x&y)|(cin&(x^y));if(i===w-1)carryInto=cin;sum|=s<<i;rows.push({bit:i,a:x,b:y,cin,s,cout:carry});}
const overflow=carryInto^carry,raw=(sum>>(w-1))&1,less=raw^overflow;
const result=op==='AND'?aa&b:op==='OR'?aa|b:op==='SLT'?less:sum;
return{result,zero:result===0?1:0,carry,overflow,raw,less,signed:signed(result,w),rows,sum};}
function aluTrace(a,b,w,op){
const calculation=alu(a,b,w,op),sub=op==='SUB'||op==='SLT',logical=op==='AND'||op==='OR';
const steps=[{kind:'setup',title:'Leia as entradas e escolha o caminho'},{kind:'prepare',title:sub?'Inverta B e prepare o +1':logical?'Cada coluna lógica é independente':'Prepare o primeiro carry: C0 = 0'}];
for(let bit=0;bit<w;bit++)steps.push({kind:'bit',bit,title:logical?`Aplique ${op} no bit ${bit}`:`Resolva a soma do bit ${bit}`});
if(!logical)steps.push({kind:'flags',title:'Separe carry de overflow'});
if(op==='SLT')steps.push({kind:'raw',title:'O sinal bruto responde corretamente?'},{kind:'correction',title:'Corrija o sinal com XOR'},{kind:'less',title:'Devolva Less ao bit 0'});
steps.push({kind:'output',title:'Monte a palavra de saída'});
return{a,b,w,op,sub,logical,calculation,steps};
}
function aluFrame(trace,index,rawMode=false){
assert(Number.isInteger(index)&&index>=0&&index<trace.steps.length,'Etapa inválida');
const stage=trace.steps[index],r=trace.calculation,w=trace.w;
const resolved=stage.kind==='setup'||stage.kind==='prepare'?0:stage.kind==='bit'?stage.bit+1:w;
const revealed=['flags','raw','correction','less','output'].includes(stage.kind);
const outputReady=stage.kind==='output',result=trace.op==='SLT'&&rawMode?r.raw:r.result;
return{stage,index,resolved,result,outputReady,flagsReady:revealed,rawReady:['raw','correction','less','output'].includes(stage.kind),correctionReady:['correction','less','output'].includes(stage.kind),lessReady:['less','output'].includes(stage.kind),
focusBit:stage.kind==='bit'?stage.bit:['flags','raw','correction'].includes(stage.kind)?w-1:['setup','prepare','less'].includes(stage.kind)?0:null,
cells:r.rows.map(row=>({...row,inputB:(trace.b>>row.bit)&1,known:row.bit<resolved,active:stage.kind==='bit'&&stage.bit===row.bit,
selected:trace.op==='AND'?row.a&((trace.b>>row.bit)&1):trace.op==='OR'?row.a|((trace.b>>row.bit)&1):row.s}))};
}

class Cache{
constructor({lines=4,block=4,ways=1,write='WB',allocate=true}={}){assert([1,2,4].includes(lines)&&[1,2,4,16,32,64].includes(block)&&[1,2,4].includes(ways)&&lines%ways===0,'Geometria inválida');assert(['WB','WT'].includes(write),'Política inválida');Object.assign(this,{lines,block,ways,write,allocate,clock:0,hits:0,misses:0,memoryWrites:0,writebacks:0});this.sets=Array.from({length:lines/ways},()=>Array.from({length:ways},()=>({valid:false,tag:0,dirty:false,used:0})));}
access(address,writing=false){assert(Number.isInteger(address)&&address>=0&&address<=0xffffffff,'Endereço inválido');this.clock++;const block=Math.floor(address/this.block),index=block%this.sets.length,tag=Math.floor(block/this.sets.length),offset=address%this.block,set=this.sets[index];let way=set.findIndex(l=>l.valid&&l.tag===tag),hit=way>=0,evicted=null;
if(hit)this.hits++;else this.misses++;
if(!hit&&writing&&!this.allocate){this.memoryWrites++;return{address,index,tag,offset,hit,way:-1,evicted,allocated:false};}
if(!hit){way=set.findIndex(l=>!l.valid);if(way<0){way=set.reduce((best,l,i)=>l.used<set[best].used?i:best,0);evicted={...set[way]};if(evicted.dirty){this.writebacks++;this.memoryWrites++;}}set[way]={valid:true,tag,dirty:false,used:this.clock};}
set[way].used=this.clock;if(writing){if(this.write==='WT')this.memoryWrites++;else set[way].dirty=true;}
return{address,index,tag,offset,hit,way,evicted,allocated:true};}}
function matrixTrace(column=false){const seq=[];for(let i=0;i<4;i++)for(let j=0;j<4;j++)seq.push((column?j*4+i:i*4+j)*4);return seq;}
function cacheBits(capacity,block,ways=1,bits=32){const sets=capacity/(block*ways);assert([capacity,block,ways,sets].every(n=>Number.isInteger(n)&&n>0&&Math.log2(n)%1===0),'Use potências de dois e geometria válida');const offset=Math.log2(block),index=Math.log2(sets),tag=bits-offset-index;assert(tag>=0,'Endereço pequeno demais');return{lines:capacity/block,sets,offset,index,tag};}
function amat(hit,miss,penalty){assert(Number.isFinite(hit)&&Number.isFinite(miss)&&Number.isFinite(penalty)&&hit>=0&&penalty>=0&&miss>=0&&miss<=1,'Parâmetros inválidos');return hit+miss*penalty;}
function cpu(instructions,cpi,ghz){assert([instructions,cpi,ghz].every(Number.isFinite)&&instructions>=0&&cpi>0&&ghz>0,'Parâmetros inválidos');return instructions*cpi/(ghz*1e9);}
function amdahl(f,s){assert(Number.isFinite(f)&&f>=0&&f<=1&&Number.isFinite(s)&&s>=1,'Parâmetros inválidos');return{speedup:1/(1-f+f/s),limit:f===1?Infinity:1/(1-f)};}
class Translation{
constructor(){this.tlb=[];this.table={0:{ppn:3,write:true},1:{ppn:1,write:true},2:null,3:{ppn:4,write:false}};}
access(address,writing=false){assert(Number.isInteger(address)&&address>=0&&address<=255,'Endereço de 8 bits necessário');const vpn=address>>4,offset=address&15,index=this.tlb.findIndex(e=>e.vpn===vpn),hit=index>=0,pte=hit?this.tlb[index]:this.table[vpn];if(!pte)return{vpn,offset,hit,status:'PAGE FAULT: página ausente ou não mapeada',physical:null};if(writing&&!pte.write)return{vpn,offset,hit,status:'PAGE FAULT: escrita não permitida',physical:null};if(hit)this.tlb.splice(index,1);this.tlb.push({vpn,...pte});if(this.tlb.length>2)this.tlb.shift();return{vpn,offset,hit,status:hit?'TLB HIT':'TLB MISS: tabela válida; preencher TLB',physical:pte.ppn*16+offset,ppn:pte.ppn};}}
const stall=[['lw','IF','ID','EX','MEM','WB','—','—'],['add','—','IF','ID','ID retido','EX ← MEM/WB','MEM','WB'],['Bolha','—','—','—','EX (controle=0)','MEM','WB','—']];
const api={signed,extend,nandXor,alu,aluTrace,aluFrame,Cache,matrixTrace,cacheBits,amat,cpu,amdahl,Translation,stall};if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.AOCExt=api;
})(typeof window!=='undefined'?window:globalThis);
