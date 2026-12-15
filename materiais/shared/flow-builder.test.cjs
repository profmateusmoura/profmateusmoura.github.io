const assert=require('node:assert/strict'),M=require('./flow-builder-model.js');
const node=(id,type='process')=>({id,type,label:'Texto',origin:'Trecho original',x:40,y:40});
const graph={version:1,nodes:[node('n1','terminal'),node('n2','decision'),node('n3','output')],edges:[{from:'n1',to:'n2',label:''},{from:'n2',to:'n3',label:'Sim'},{from:'n2',to:'n1',label:'Não'}]};
assert.deepEqual(M.validate(graph),graph);assert.equal(Object.keys(M.types).length,11);
assert.match(M.review(graph)[0],/Estrutura básica/);assert.match(M.review({...graph,edges:graph.edges.slice(0,2)}).join(' '),/Sim e Não/);
const reduced=M.remove(graph,'n2');assert.equal(reduced.edges.length,0);assert.equal(graph.edges.length,3);
for(const mutate of [g=>g.version=2,g=>g.nodes.push(node('n1')),g=>g.nodes[0].type='__proto__',g=>g.nodes[0].x=Infinity,g=>g.nodes[0].x=-1,g=>g.nodes[0].label='x'.repeat(221),g=>g.nodes[0].origin='x'.repeat(4001),g=>g.edges.push({from:'n1',to:'missing',label:''}),g=>g.edges.push({...g.edges[0]}),g=>g.nodes[0].id='n'+'9'.repeat(100)]){const g=structuredClone(graph);mutate(g);assert.throws(()=>M.validate(g));}
const escaped=structuredClone(graph);escaped.nodes[0].label='<script>alert(1)</script>';assert.equal(M.validate(escaped).nodes[0].label,escaped.nodes[0].label,'Texto é preservado; renderizador usa textContent');
assert.throws(()=>M.validate({version:1,nodes:Array.from({length:201},(_,i)=>node('n'+i)),edges:[]}));
console.log('OK: tipos, estrutura, cópia segura, exclusão de conexões, entradas inválidas e limites de importação.');
