const assert=require('node:assert/strict'),M=require('../assets/poo-labs-model.js');
let cases=0;
for(let a=0;a<=10;a++)for(let q=-1;q<=12;q++)for(const mode of ['alias','novo','copia','religar']){
 const result=M.simulate(2,{saldo:a,q,mode});const fs=result.frames,last=fs.at(-1).scene;
 assert.ok(fs.length>=10);assert.equal(fs[0].scene.objects.length,0);assert.deepEqual(fs[0].scene.refs,{});
 assert.equal(last.objects.length,mode==='alias'?1:2);assert.equal(last.refs.a,1);assert.equal(last.refs.b,mode==='alias'?1:2);
 assert.equal(last.objects[0].attrs.estoque,mode==='alias'?q:a);
 assert.equal(last.stdout[0],`${mode==='alias'?q:a} ${q} ${mode==='alias'?'True':'False'}`);
 for(let i=1;i<fs.length;i++){
  const before=fs[i-1].scene,current=fs[i].scene;
  if(fs[i].kind==='binding')for(const old of before.objects){assert.deepEqual(current.objects.find(x=>x.id===old.id).attrs,old.attrs,'Ligar nome não escreve atributos');}
  if(fs[i].kind!=='output')assert.deepEqual(current.stdout,[]);
  if(current.local)assert.ok(current.objects.some(o=>o.id===current.local.target));
 }
 if(mode==='copia')assert.equal(fs.filter(f=>f.scene.local?.target===2).length,0,'Cópia do exemplo não chama __init__');
 if(mode==='religar')assert.ok(fs.some(f=>f.scene.local?.target===2&&f.scene.refs.b===1),'Nome antigo permanece durante avaliação da direita');
 assert.deepEqual(fs[1].scene.objects[0].attrs,{},'Fotografia anterior não recebe mutações futuras');cases++;
}
for(let a=0;a<10;a++)for(let q=1;q<8;q++)for(const mode of ['repor','consultar','outro','classe']){
 const result=M.simulate(3,{saldo:a,q,outro:9,mode}),last=result.frames.at(-1).scene;
 const query=mode==='consultar',target=mode==='outro'?2:1;
 const calls=result.frames.filter(f=>f.scene.local?.method===(query?'disponivel':'repor'));
 assert.ok(calls.length>=3);assert.ok(calls.every(f=>f.scene.local.target===target&&f.scene.local.args.quantidade===q));
 const writes=result.frames.filter(f=>f.kind==='write'&&f.scene.local?.method==='repor');assert.equal(writes.length,query?0:1);
 assert.equal(last.objects[0].attrs.saldo,!query&&target===1?a+q:a);assert.equal(last.objects[1].attrs.saldo,target===2?9+q:9);
 assert.equal(last.caller.r,query?(a>=q?'True':'False'):'None');assert.equal(last.local,null);
 const ret=result.frames.find(f=>f.kind==='return');assert.ok(ret.scene.local);assert.equal(Object.hasOwn(ret.scene.caller,'r'),false);
 assert.equal(last.stdout[0],`${last.caller.r} ${last.objects[0].attrs.saldo} ${last.objects[1].attrs.saldo}`);cases++;
}
console.log(`OK: ${cases} percursos detalhados, identidade, religação, cópia, self, retorno, imutabilidade das fotografias e saída.`);
