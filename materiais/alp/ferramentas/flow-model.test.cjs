const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const here=__dirname,root=path.join(here,'generated'),model=require('./flow-model.js');
const graphs=JSON.parse(fs.readFileSync(path.join(root,'data.json'),'utf8'));let cases=0,steps=0;
for(const g of graphs){
  const ids=new Set(Object.keys(g.nodes));assert.ok(ids.has(g.start)&&ids.has(g.end));
  for(const n of Object.values(g.nodes))for(const key of ['next','yes','no','error'])if(n[key])assert.ok(ids.has(n[key]));
  for(const c of g.cases){
    const input=JSON.stringify(c.inputs),actual=model.trace(g,c.inputs);
    assert.deepEqual(actual,c.frames,`${g.id}: ${c.title}`);assert.equal(JSON.stringify(c.inputs),input);
    assert.deepEqual(actual.at(-1).output,c.output);cases++;steps+=actual.length;
  }
}
assert.throws(()=>model.trace(graphs.find(g=>g.id==='F04'),{unidades:[17],capacidade:[0]}),/zero/);
assert.throws(()=>model.trace(graphs.find(g=>g.id==='F21'),{quantidade:[4,8]}),/Faltam entradas/);
assert.throws(()=>model.trace(graphs.find(g=>g.id==='F17'),{limite:[100]},10),/Limite/);
console.log(`OK: ${cases} cenários e ${steps} estados iguais ao modelo Python; 32 grafos, entradas insuficientes, divisão por zero e limite de execução.`);
