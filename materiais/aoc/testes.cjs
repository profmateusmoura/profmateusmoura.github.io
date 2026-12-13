const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
class Element {constructor(){this.children=[];this.style={};this.value='0';this.textContent='';this.classList={toggle(){}};this.attrs={};}set innerHTML(v){this.html=v;this.children=[];}get innerHTML(){return this.html||'';}appendChild(e){this.children.push(e);}setAttribute(k,v){this.attrs[k]=v;}}
const elements=new Map(),get=id=>{if(!elements.has(id))elements.set(id,new Element());return elements.get(id);};
const ctx={window:{},document:{getElementById:get,createElement:()=>new Element()},ArrayBuffer,DataView,parseInt,parseFloat,isNaN,Math};
vm.createContext(ctx);vm.runInContext(fs.readFileSync(__dirname+'/js/sims.js','utf8'),ctx);const w=ctx.window;
get('m1-float-in').value='-13.625';w.initMod1Sim();
function bits(operand,n){for(let i=0;i<4;i++){const b=get('m1-bits-'+operand).children[i];if(Number(b.innerHTML[0])!==((n>>(3-i))&1))b.onclick();}}
for(let a=0;a<16;a++)for(let b=0;b<16;b++){bits('a',a);bits('b',b);const sa=a<8?a:a-16,sb=b<8?b:b-16;assert.equal(get('m1-ovf').textContent,'Carry='+Number(a+b>15)+' · Overflow com sinal='+Number(sa+sb < -8||sa+sb>7));assert.equal(get('m1-ext').textContent.length,32);}
for(const [v,hex,kind] of [['0','00000000','Zero'],['-0','80000000','Zero'],['1','3F800000','Normal'],['1.401298464324817e-45','00000001','Subnormal'],['Infinity','7F800000','Infinito'],['NaN',null,'NaN']]){get('m1-float-in').value=v;w.updateIEEE();if(hex)assert.equal(get('ieee-hex').textContent,'0x'+hex);assert.ok(get('ieee-exp').textContent.includes(kind));}
w.initMod2Sim();for(const gate of ['AND','OR','XOR','NAND','NOR','NOT'])w.setM2Gate(gate);assert.equal(get('m2-b').disabled,true);
w.initMod3Sim();get('m3-vin').value='5';w.updateM3();assert.ok(get('m3-vout').textContent.includes('0.2'));
w.initMod4Sim();get('m4-sel').value='2';w.updateM4();assert.equal(get('m4-mux-out').textContent,'D2 (1100)');
get('m5-a').value='2147483647';get('m5-b').value='1';get('m5-op').value='ADD';w.initMod5Sim();assert.ok(get('m5-res').textContent.startsWith('-2147483648'));
w.initMod6Sim();get('m6-d').value='1';w.pulseM6Clock();assert.equal(get('m6-q').textContent,1);
w.initMod7Sim();for(let i=0;i<7;i++)w.stepM7();assert.equal(get('m7-pc').textContent,28);assert.equal(get('m7-mem').textContent,'RAM[0] = 12');assert.ok(get('m7-regs').innerHTML.includes('x31'));w.resetM7();assert.equal(get('m7-pc').textContent,0);
w.initMod8Sim();for(let i=0;i<10;i++)w.stepM8();assert.equal(get('m8-cycle').textContent,8);assert.ok(get('m8-pipe').children.at(-1).innerHTML.includes('sem escrita'));
console.log('OK: oito inicializações, 256 pares de inteiros, seis classes binary32, ULA, clock, registradores e pipeline.');

