const assert=require('node:assert/strict');
const net=require('../circuitos/cpu3-portas.json'),cpu=require('../assets/cpu3-model.js');
function evaluate(inputs){const signals={};net.inputs.forEach(k=>{assert.ok(inputs[k]===0||inputs[k]===1,'Entrada '+k);signals[k]=inputs[k];});for(const gate of net.gates){assert.ok(!(gate.out in signals),'Nome duplicado '+gate.out);const a=gate.inputs.map(k=>{assert.ok(k in signals,'Ligação ausente '+k);return signals[k];});signals[gate.out]=gate.op==='not'?a[0]^1:gate.op==='and'?Number(a.every(Boolean)):gate.op==='or'?Number(a.some(Boolean)):a.reduce((x,y)=>x^y,0);}return Object.fromEntries(Object.entries(net.outputs).map(([name,signal])=>[name,signals[signal]]));}
const input=()=>Object.fromEntries(net.inputs.map(k=>[k,0]));
const set=(s,prefix,value,n)=>{for(let j=0;j<n;j++)s[prefix+j]=value>>>j&1;};
const value=(s,prefix,n)=>Array.from({length:n},(_,j)=>s[prefix+j]<<j).reduce((a,b)=>a+b,0);
function clock(s){const o=evaluate(s),next={...s};for(let r=0;r<4;r++)for(let j=0;j<3;j++)next[`R${r}Q${j}`]=o[`R${r}D${j}`];for(const p of['IR','PC','T'])for(let j=0;j<(p==='T'?2:8);j++)next[p+j]=o[p+'D'+j];for(const f of['FC','FZ','FN','FV','VCV','VZN'])next[f]=o[f+'_D'];next.RUN=o.RUN_D;return next;}
function compare(source){const code=cpu.assemble(source).map(x=>x.byte);let ref=cpu.initial(code),s=input();set(s,'LAST',code.length-1,8);s.START=1;s=clock(s);s.START=0;assert.equal(s.RUN,1);
 let count=0;while(!ref.finished){set(s,'ROM',code[value(s,'PC',8)]||0,8);s=clock(s);ref=cpu.step(ref);assert.equal(value(s,'PC',8),ref.pc);assert.equal(value(s,'IR',8),ref.ir);assert.equal(value(s,'T',2),ref.phase);assert.deepEqual(Array.from({length:4},(_,r)=>value(s,`R${r}Q`,3)),ref.regs);
  assert.deepEqual({c:s.VCV?s.FC:null,v:s.VCV?s.FV:null,z:s.VZN?s.FZ:null,n:s.VZN?s.FN:null},ref.flags);assert.equal(s.RUN,Number(!ref.finished));count++;
 }const old={...s};s=clock(s);assert.deepEqual(s,old);return count;}
for(let byte=0;byte<256;byte++)for(let a=0;a<8;a++)for(let b=0;b<8;b++){
 const s=input();set(s,'IR',byte,8);set(s,'T',3,2);s.RUN=1;for(let r=0;r<4;r++)set(s,`R${r}Q`,[a,b,(a+b)&7,a^b][r],3);
 const out=evaluate(s),valid=byte>>>5===0||!(byte&1);assert.equal(out.VALID,Number(valid));assert.equal(out.WRITE,Number(valid));
 if(valid){const d=cpu.decode(byte),a=value(s,`R${d.dest}Q`,3),b=d.source===null?d.immediate:value(s,`R${d.source}Q`,3);const expected=[b,b,(a+b)&7,(a-b)&7,a&b,a|b,a^b,(~b)&7][d.opcode];assert.equal(out.Y0|(out.Y1<<1)|(out.Y2<<2),expected);for(let r=0;r<4;r++)assert.equal(out[`R${r}D0`]|out[`R${r}D1`]<<1|out[`R${r}D2`]<<2,r===d.dest?expected:value(s,`R${r}Q`,3));}
}
let steps=0;for(let seed=0;seed<16;seed++){const program=[];for(let k=0;k<12;k++){program.push(`LDI R${k%4}, ${(k+seed)%8}`);program.push(`${cpu.names[1+(k+seed)%7]} R${k%4}, R${(k+1)%4}`);}steps+=compare(program.join('\n'));}
steps+=compare(Array(256).fill('LDI R0, 7').join('\n'));
console.log(`OK: ${net.gates.length} portas conectadas, 16.384 combinações de byte/estado e ${steps} bordas comparadas à CPU, incluindo flags, memória de programa, fim e PC circular.`);
