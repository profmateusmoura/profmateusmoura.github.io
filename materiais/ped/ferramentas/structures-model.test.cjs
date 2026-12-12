const M=require('../assets/structures-model.js'),assert=require('node:assert/strict');
assert.deepEqual(M.reachable(M.references('insert').at(-1).nodes,'A'),['A','D','B','C']);assert.deepEqual(M.reachable(M.references('unsafe').at(-1).nodes,'A'),['A','D']);assert.deepEqual(M.reachable(M.references('remove').at(-1).nodes,'A'),['A','C']);
let checks=0;
for(const mode of ['chain','linear'])for(const size of [5,7,11]){
 let t=M.table(size,mode),expected=new Set();
 for(const k of ['A','H','O','V','AC','AJ','AQ','AX','BE','BL','BS','BZ']){const before=JSON.stringify(t),r=M.hashOperation(t,k);assert.equal(JSON.stringify(t),before);t=r.table;if(r.result==='inserted')expected.add(k);assert.deepEqual(M.keys(t).slice().sort(),[...expected].sort());checks++;}
 for(const k of [...expected]){const r=M.hashOperation(t,k,'search');assert.equal(r.result,'found');checks++;}
 const first=[...expected][0];t=M.hashOperation(t,first,'remove').table;expected.delete(first);for(const k of expected)assert.equal(M.hashOperation(t,k,'search').result,'found');assert.equal(M.hashOperation(t,first,'search').result,'absent');
 const duplicate=[...expected][0];assert.equal(M.hashOperation(t,duplicate).result,'found');assert.deepEqual(M.keys(t).slice().sort(),[...expected].sort());
 if(expected.size<=5){const moved=M.rehash(t,5,'linear');assert.deepEqual(M.keys(moved.table).slice().sort(),[...expected].sort());}
}
assert.throws(()=>M.hashOperation(M.table(),'SKU_1'));assert.throws(()=>M.rehash(M.rehash(M.table(),7,'chain').table,6,'linear'));
let seed=17;function random(){seed=(seed*1664525+1013904223)>>>0;return seed/2**32;}
for(const values of [[30,20,10],[10,20,30],[30,10,20],[10,30,20]]){const r=M.treeSequence(values,'avl');assert.equal(r.root.value,20);assert.equal(r.frames.filter(f=>f.rotation).length,values[1]===20?1:2);for(const f of r.frames)M.validateTree(f.root);checks++;}
const chain=M.treeSequence([10,20,30,40,50,60,70]);assert.equal(M.height(chain.root),7);const balanced=M.treeOperation(chain.root,0,'avl','balance');assert.ok(M.validateTree(balanced.root).balanced);assert.deepEqual(M.traversal(chain.root).map(x=>x.value),M.traversal(balanced.root).map(x=>x.value));
for(let trial=0;trial<100;trial++){
 const values=[...Array(15)].map((_,i)=>i*3+1).sort(()=>random()-.5);let tree=null;const expected=new Set();
 for(const v of values){const before=JSON.stringify(tree),r=M.treeOperation(tree,v,'avl');assert.equal(JSON.stringify(tree),before);tree=r.root;expected.add(v);for(const f of r.frames)M.validateTree(f.root);const valid=M.validateTree(tree);assert.ok(valid.balanced);assert.deepEqual(valid.values,[...expected].sort((a,b)=>a-b));checks++;}
 const duplicate=M.treeOperation(tree,values[0],'avl');assert.deepEqual(duplicate.root,tree);
 for(const v of values.slice().sort(()=>random()-.5)){const r=M.treeOperation(tree,v,'avl','remove');tree=r.root;expected.delete(v);for(const f of r.frames)M.validateTree(f.root);assert.ok(M.validateTree(tree).balanced);assert.deepEqual(M.traversal(tree).map(x=>x.value),[...expected].sort((a,b)=>a-b));checks++;}
 assert.equal(tree,null);
}
const small=M.treeSequence([20,10,30]).root;assert.deepEqual(M.traversal(small,'pre').map(x=>x.value),[20,10,30]);assert.deepEqual(M.traversal(small,'post').map(x=>x.value),[10,30,20]);assert.equal(M.treeSearch(small,25).found,false);assert.equal(M.treeSearch(small,30).found,true);assert.throws(()=>M.treeOperation(small,-1));
console.log(`OK: referências, hash/remoção/rehash e ${checks} verificações de árvores e tabelas; todas as etapas preservam a ordenação da ABB.`);
