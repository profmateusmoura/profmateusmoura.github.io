const assert=require('node:assert/strict');
const M=require('../assets/poo-labs-model.js');
let cases=0;
for(const [key,conf] of Object.entries(M.config)){
  for(const [mode] of conf.modes){
    const input={mode};for(const [k,,def] of conf.fields)input[k]=def;
    const before=JSON.stringify(input),a=M.simulate(Number(key),input),b=M.simulate(Number(key),input);
    assert.deepEqual(a,b);assert.equal(JSON.stringify(input),before);
    assert.ok(Number.isInteger(a.answer));assert.ok(a.frames.length>=3);
    for(const f of a.frames){assert.ok(f.message&&f.code&&f.cards.length);for(const c of f.cards)assert.ok(c.title&&c.lines.length);}
    cases++;
  }
}
for(let a=0;a<=10;a++)for(let q=-1;q<=12;q++){
  assert.equal(M.simulate(1,{saldo:a,q}).answer,q>0&&q<=a?a-q:a);
  assert.equal(M.simulate(2,{saldo:a,q,mode:'alias'}).answer,q);
  assert.equal(M.simulate(2,{saldo:a,q,mode:'novo'}).answer,a);
  assert.equal(M.simulate(5,{saldo:a,q,mode:'setter'}).answer,q>=0?q:a);
  assert.equal(M.simulate(5,{saldo:a,q,mode:'direto'}).answer,q);
  for(let d=0;d<5;d++){
    assert.equal(M.simulate(17,{saldo:a,q,destino:d,mode:'distintos'}).answer,q>0&&q<=a?a-q:a);
    assert.equal(M.simulate(17,{saldo:a,q,destino:d,mode:'mesmo'}).answer,a);cases+=2;
  }
  cases+=5;
}
assert.equal(M.simulate(4,{mode:'alias'}).answer,1);assert.equal(M.simulate(4,{mode:'erro'}).answer,0);
assert.equal(M.simulate(6,{saldo:1000,q:2,novo:1500,mode:'captura'}).answer,2000);
assert.equal(M.simulate(6,{saldo:1000,q:2,novo:1500,mode:'vivo'}).answer,3000);
assert.equal(M.simulate(10,{mode:'base'}).answer,0);assert.equal(M.simulate(10,{mode:'concreta',saldo:-1}).answer,1);
assert.equal(M.simulate(11,{mode:'acoplado',saldo:2000,q:123}).answer,2500);
assert.equal(M.simulate(11,{mode:'injetado',saldo:2000,q:123}).answer,2123);
assert.equal(M.simulate(13,{mode:'erro'}).answer,-1);
assert.equal(M.simulate(14,{mode:'dois'}).answer,2);assert.equal(M.simulate(14,{mode:'cancelar'}).answer,1);assert.equal(M.simulate(14,{mode:'falha'}).answer,1);
assert.equal(M.simulate(14,{q:9}).answer,0);
assert.equal(M.simulate(15,{mode:'singleton'}).answer,1);assert.equal(M.simulate(15,{mode:'comum'}).answer,2);
assert.equal(M.simulate(16,{saldo:-1}).answer,0);
assert.throws(()=>M.simulate(1,{saldo:NaN}));assert.throws(()=>M.simulate(1,{mode:'inventado'}));
console.log(`OK: ${cases} cenários, todos os modos dos 17 laboratórios, preservação de entrada, limites e contratos.`);
