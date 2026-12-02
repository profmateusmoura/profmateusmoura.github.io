const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path');
const M=require('../assets/cpu3-model.js');
function execute(source,regs=[0,0,0,0],flags={c:null,z:null,n:null,v:null}){let s=M.initial(M.assemble(source).map(x=>x.byte));s.regs=[...regs];s.flags={...flags};while(!s.finished){const before=JSON.stringify(s),next=M.step(s);assert.equal(JSON.stringify(s),before);if(s.phase<3){assert.deepEqual(next.regs,s.regs);assert.deepEqual(next.flags,s.flags);}s=next;}return s;}
let valid=0;
for(let byte=0;byte<256;byte++){
  if(byte>>>5&&byte&1){assert.throws(()=>M.decode(byte));continue;}
  const d=M.decode(byte);valid++;assert.equal(M.assemble(d.assembly)[0].byte,byte);assert.equal(d.fields.map(([,v,n])=>v.toString(2).padStart(n,'0')).join(''),byte.toString(2).padStart(8,'0'));
}
assert.equal(valid,144);
const signed=v=>v>=4?v-8:v;
for(const op of M.names)for(let a=0;a<8;a++)for(let b=0;b<8;b++){
  const originalFlags={c:1,z:0,n:1,v:1};const s=execute(op==='LDI'?`LDI R0, ${b}`:`${op} R0, R1`,[a,b,0,0],originalFlags);
  const expected={LDI:b,MOV:b,ADD:(a+b)&7,SUB:(a-b)&7,AND:a&b,OR:a|b,XOR:a^b,NOT:(~b)&7}[op];
  assert.equal(s.regs[0],expected);assert.equal(s.regs[1],b);
  if(['LDI','MOV'].includes(op))assert.deepEqual(s.flags,originalFlags);
  else{assert.equal(s.flags.z,Number(expected===0));assert.equal(s.flags.n,expected>>>2);
    if(op==='ADD'||op==='SUB'){const exact=signed(a)+(op==='ADD'?signed(b):-signed(b));assert.equal(s.flags.c,op==='ADD'?Number(a+b>7):Number(a>=b));assert.equal(s.flags.v,Number(exact < -4||exact>3));}
    else{assert.equal(s.flags.c,null);assert.equal(s.flags.v,null);}
  }
}
for(let r=0;r<4;r++)for(let a=0;a<8;a++){const regs=[0,0,0,0];regs[r]=a;assert.equal(execute(`ADD R${r}, R${r}`,regs).regs[r],a*2&7);assert.equal(execute(`SUB R${r}, R${r}`,regs).regs[r],0);}
for(const source of['','LDI R0, 8','LDI R0, R1','ADD R0, 4','NOT R4, R0','HALT','JMP 0'])assert.throws(()=>M.assemble(source));
assert.throws(()=>M.assemble(Array(257).fill('LDI R0, 0').join('\n')));
const max=execute(Array(256).fill('LDI R0, 1').join('\n'));assert.equal(max.pc,0);assert.equal(max.finished,true);assert.equal(max.completed,256);
assert.deepEqual(M.step(max),max);
for(const file of fs.readdirSync(path.join(__dirname,'../pratica/10_processador')).filter(x=>x.endsWith('.asm'))){const s=execute(fs.readFileSync(path.join(__dirname,'../pratica/10_processador',file),'utf8'));assert.ok(s.regs.every(v=>v>=0&&v<=7));}
console.log('OK: 144 codificações válidas, 512 casos de execução, aliases de registradores, flags, rejeições, programas distribuídos e encerramento no limite de 256 bytes.');
