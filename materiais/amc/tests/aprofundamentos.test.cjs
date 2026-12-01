const assert=require('node:assert/strict');
const M=require('../assets/aprofundamentos-modelos.js');
for(let value=0;value<100000;value++)assert.equal(M.sorobanValue(M.sorobanDigits(value)),value);
for(let d=0;d<10;d++)for(let column=0;column<5;column++){
  const digits=[0,0,0,0,0];digits[column]=d;const before=JSON.stringify(digits);
  const upper=M.moveBead(digits,column,'upper');assert.equal(upper[column],d+(d>=5?-5:5));
  for(let j=1;j<=4;j++){
    const next=M.moveBead(digits,column,'lower',j),lower=next[column]%5;
    assert.equal(lower,j<=d%5?j-1:j);assert.equal(next[column]>=5,d>=5);
    assert.ok(lower>=0&&lower<=4);
  }
  assert.equal(JSON.stringify(digits),before);
}
let d=M.sorobanDigits(27);d=M.moveBead(d,3,'lower',3);d=M.moveBead(d,4,'upper');assert.equal(M.sorobanValue(d),32);
d=M.sorobanDigits(7);d=M.moveBead(d,4,'upper');d=M.moveBead(d,4,'lower',4);assert.equal(M.sorobanValue(d),4);
for(const bad of[-1,100000,.5,NaN])assert.throws(()=>M.sorobanDigits(bad));
const samples=[[0x012A4020,'add','R'],[0x01095021,'addu','R'],[0x010A4022,'sub','R'],[0x8E0B0004,'lw','I'],[0xAE080008,'sw','I'],[0x1109FFFF,'beq','I'],[0x08000004,'j','J']];
for(const[word,name,format]of samples){const r=M.decodeMIPS(word);assert.equal(r.name,name);assert.equal(r.format,format);assert.equal(r.fields.map(x=>x.bits).join(''),word.toString(2).padStart(32,'0'));assert.equal(r.fields.reduce((a,x)=>a+x.width,0),32);}
for(let i=0;i<4096;i++){const word=Math.imul(i+33,2654435761)>>>0;assert.equal(M.decodeMIPS(word).fields.map(x=>x.bits).join(''),word.toString(2).padStart(32,'0'));}
assert.match(M.decodeMIPS(0x1109FFFF,100).explanation,/0x00000064/);
assert.equal(M.decodeMIPS(0x08000004,0x81234560).assembly,'j 0x80000010');
assert.equal(M.decodeMIPS(0x08000004,0x0ffffffc).assembly,'j 0x10000010');
assert.equal(M.decodeMIPS(0x010A4062).canonical,false);assert.equal(M.decodeMIPS(0xfc000000).name,null);
assert.throws(()=>M.decodeMIPS(0x100000000));assert.throws(()=>M.decodeMIPS(0,3));
for(const scenario of['alu','load','independent'])for(const fwd of[true,false])for(const same of[true,false]){
  const p=M.pipelineSchedule(scenario,fwd,same),stalls=scenario==='independent'?0:fwd?(scenario==='load'?1:0):(same?2:3);
  assert.equal(p.stalls,stalls);assert.equal(p.total,6+stalls);assert.equal(p.consumer[1],'IF');assert.equal(p.consumer[p.ex-1],'EX');assert.equal(p.consumer.at(-1),'WB');
  assert.equal(p.bubbles.filter(x=>x.includes('Bolha')).length,stalls);
  if(scenario!=='independent'){
    if(fwd)assert.ok(p.ex>(scenario==='load'?4:3));
    else assert.ok(p.ex-1>=(same?5:6));
  }
}
console.log('OK: 100.000 valores de soroban, movimentos agrupados e trocas; exemplos e 4.096 palavras MIPS, campos, alvos e casos inválidos; 12 configurações de pipeline e disponibilidade dos dados.');
