const assert=require('node:assert/strict'),M=require('./js/extensions-model.js');
let vectors=0;
for(const w of [1,4,8])for(let a=0;a<2**w;a++)for(let b=0;b<2**w;b++){
 const mask=2**w-1,sa=M.signed(a,w),sb=M.signed(b,w),min=-(2**(w-1)),max=2**(w-1)-1;
 let r=M.alu(a,b,w,'ADD');assert.equal(r.result,(a+b)&mask);assert.equal(r.carry,Math.floor((a+b)/2**w));assert.equal(r.overflow,sa+sb<min||sa+sb>max?1:0);
 r=M.alu(a,b,w,'SUB');assert.equal(r.result,(a-b)&mask);assert.equal(r.overflow,sa-sb<min||sa-sb>max?1:0);assert.equal(r.less,sa<sb?1:0);
 assert.equal(M.alu(a,b,w,'SLT').result,sa<sb?1:0);assert.equal(M.alu(a,b,w,'AND').result,a&b);assert.equal(M.alu(a,b,w,'OR').result,a|b);vectors++;
}
assert.equal(M.alu(7,15,4,'SLT').raw,1);assert.equal(M.alu(7,15,4,'SLT').less,0);
for(let v=0;v<4096;v++){const s=M.extend(v,12,32,true),z=M.extend(v,12,32,false);assert.equal(M.signed(s,32),M.signed(v,12));assert.equal(z,v);}
for(let a=0;a<2;a++)for(let b=0;b<2;b++)assert.equal(M.nandXor(a,b)[3],a^b);
for(const ways of [1,2]){const c=new M.Cache({ways});const hits=[4,5,20,4].map(a=>c.access(a).hit);assert.deepEqual(hits,ways===1?[false,true,false,false]:[false,true,false,true]);}
const c=new M.Cache({lines:2,block:4,ways:2});c.access(0);c.access(4);c.access(0);const ev=c.access(8);assert.equal(ev.evicted.tag,1,'LRU expulsa 4 após revisitar 0');
const wb=new M.Cache({lines:1});wb.access(0,true);assert.equal(wb.memoryWrites,0);wb.access(4);assert.equal(wb.writebacks,1);assert.equal(wb.memoryWrites,1);
const wt=new M.Cache({write:'WT',allocate:false});wt.access(0,true);assert.equal(wt.memoryWrites,1);assert.equal(wt.sets.flat().filter(l=>l.valid).length,0);wt.access(0);wt.access(0,true);assert.equal(wt.memoryWrites,2);assert.equal(wt.sets.flat().find(l=>l.valid).dirty,false);
for(const [column,hits]of[[false,12],[true,0]]){const cache=new M.Cache({lines:2,block:16});M.matrixTrace(column).forEach(a=>cache.access(a));assert.equal(cache.hits,hits);assert.equal(cache.misses,16-hits);}
assert.deepEqual(M.cacheBits(16384,64),{lines:256,sets:256,offset:6,index:8,tag:18});assert.deepEqual(M.cacheBits(32768,32),{lines:1024,sets:1024,offset:5,index:10,tag:17});assert.equal(M.cacheBits(16384,64,4).index,6);
assert.equal(M.amat(1,.04,50),3);assert.equal(M.amat(1,.02,50),2);assert.equal(M.cpu(1e9,1.2,2),.6);assert.ok(Math.abs(M.cpu(1.2e9,2.2,4)-.66)<1e-12);assert.ok(Math.abs(M.amdahl(.8,4).speedup-2.5)<1e-12);assert.equal(M.amdahl(1,4).limit,Infinity);assert.equal(M.amdahl(0,100).speedup,1);
const vm=new M.Translation();assert.equal(vm.access(4).hit,false);assert.equal(vm.access(4).hit,true);assert.equal(vm.access(4).physical,52);assert.equal(vm.access(0x24).physical,null);assert.equal(vm.access(0x34).physical,0x44);const bad=vm.access(0x34,true);assert.equal(bad.hit,true);assert.equal(bad.physical,null);assert.match(bad.status,/não permitida/);
for(const fail of[()=>M.extend(16,4,8,true),()=>M.alu(16,0,4,'ADD'),()=>M.cacheBits(17000,32),()=>M.amat(1,4,50),()=>M.cpu(1,1,0),()=>M.amdahl(1.1,4),()=>vm.access(256)])assert.throws(fail);
console.log('OK:',vectors,'pares de operandos para ULA; 4096 extensões; NAND, LRU, políticas, matrizes, AMAT, CPU, Amdahl, TLB e domínios.');
