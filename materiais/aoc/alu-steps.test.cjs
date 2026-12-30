const assert=require('node:assert/strict'),M=require('./js/extensions-model.js');
const cases=[
 [8,255,1,'ADD',0,1,0],[8,127,1,'ADD',128,0,1],
 [8,5,3,'SUB',2,1,0],[8,3,5,'SUB',254,0,0],
 [8,127,255,'SLT',0,0,1],[8,128,1,'SLT',1,1,1],
 [8,3,5,'SLT',1,0,0],[8,170,15,'AND',10,0,0],[8,160,15,'OR',175,0,0],
 [4,7,15,'SLT',0,0,1],[4,8,1,'SLT',1,1,1],[1,0,1,'SLT',0,0,1]
];
for(const[w,a,b,op,result,carry,overflow]of cases){
 const trace=M.aluTrace(a,b,w,op),before=JSON.stringify(trace);
 assert.equal(trace.calculation.result,result);assert.equal(trace.calculation.carry,carry);assert.equal(trace.calculation.overflow,overflow);
 assert.equal(trace.steps.length,w+(trace.logical?3:op==='SLT'?7:4));
 assert.deepEqual(trace.steps.filter(s=>s.kind==='bit').map(s=>s.bit),Array.from({length:w},(_,i)=>i));
 for(let index=0;index<trace.steps.length;index++){
  const frame=M.aluFrame(trace,index);
  assert.equal(frame.outputReady,index===trace.steps.length-1);
  assert.equal(frame.cells.filter(c=>c.active).length,frame.stage.kind==='bit'?1:0);
  if(frame.stage.kind==='bit'){
   assert.equal(frame.focusBit,frame.stage.bit);
   assert.deepEqual(frame.cells.filter(c=>c.known).map(c=>c.bit),Array.from({length:frame.stage.bit+1},(_,i)=>i));
   const row=frame.cells[frame.stage.bit],sum=row.a+row.b+row.cin;
   assert.equal(row.s,sum%2);assert.equal(row.cout,Math.floor(sum/2));
  }
  if(index<2)assert.equal(frame.resolved,0);
  if(frame.lessReady)assert.equal(op==='SLT'||frame.stage.kind==='output',true);
 }
 assert.equal(M.aluFrame(trace,trace.steps.length-1).result,result);
 if(op==='SLT')assert.equal(M.aluFrame(trace,trace.steps.length-1,true).result,(a-b)&(1<<(w-1))?1:0);
 assert.equal(JSON.stringify(trace),before,'O modelo de apresentação não deve alterar o cálculo');
 assert.throws(()=>M.aluFrame(trace,-1));assert.throws(()=>M.aluFrame(trace,trace.steps.length));
}
const chain=M.aluTrace(255,1,8,'ADD');
assert.deepEqual(chain.calculation.rows.map(row=>row.cout),[1,1,1,1,1,1,1,1]);
assert.deepEqual(chain.calculation.rows.map(row=>row.s),[0,0,0,0,0,0,0,0]);
console.log('OK: etapas e revelação progressiva em 1/4/8 bits; carry completo; overflow nos dois sentidos; AND/OR independentes; SLT bruto/corrigido.');
