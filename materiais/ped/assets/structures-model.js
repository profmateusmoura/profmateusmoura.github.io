(function(root,factory){const api=factory();if(typeof module==='object'&&module.exports)module.exports=api;else root.PEDStructures=api;})(typeof window==='undefined'?this:window,()=>{
 'use strict';const clone=x=>JSON.parse(JSON.stringify(x));
 function references(kind='insert'){
  const nodes={A:{value:10,next:'B'},B:{value:20,next:'C'},C:{value:30,next:null}},frames=[];
  const save=(line,message,refs={head:'A'},changed=[])=>frames.push({nodes:clone(nodes),refs:clone(refs),line,message,changed});
  save(0,'Cabeça aponta para A. Os endereços são simbólicos, não posições reais de RAM.');
  if(kind==='remove'){
   save(1,'Guarde anterior=A e atual=B antes de desligar o nó.',{head:'A',anterior:'A',atual:'B'});
   nodes.A.next='C';save(2,'A passa a apontar para C. B saiu da cadeia, mas atual ainda o referencia.',{head:'A',anterior:'A',atual:'B'},['A']);
   save(3,'Ao abandonar atual, B deixa de ser alcançável pelas referências deste modelo.',{head:'A',anterior:'A',atual:null});
  }else{
   nodes.D={value:15,next:null};save(1,'Crie D e preserve uma referência em novo.',{head:'A',novo:'D'});
   if(kind==='unsafe'){nodes.A.next='D';save(2,'Ordem incorreta: A perdeu sua ligação com B. B e C não são mais alcançáveis pela cabeça.',{head:'A',novo:'D'},['A']);}
   else{nodes.D.next='B';save(2,'Primeiro: novo.proximo recebe o antigo sucessor de A.',{head:'A',novo:'D'},['D']);nodes.A.next='D';save(3,'Depois: A.proximo recebe novo. A cadeia é A → D → B → C.',{head:'A',novo:'D'},['A']);}
  }return frames;
 }
 function reachable(nodes,head){const seen=[];while(head!==null){if(seen.includes(head))throw Error('Ciclo detectado');if(!nodes[head])throw Error('Referência inválida');seen.push(head);head=nodes[head].next;}return seen;}
 const hash=key=>Array.from(key).reduce((sum,c)=>sum+c.codePointAt(0),0);
 function table(size=7,mode='chain'){if(![5,7,11].includes(size)||!['chain','linear'].includes(mode))throw Error('Configuração inválida');return {size,mode,buckets:Array.from({length:size},()=>mode==='chain'?[]:null)};}
 const deleted=x=>!!x&&typeof x==='object'&&x.deleted===true;
 function keys(t){return t.mode==='chain'?t.buckets.flat():t.buckets.filter(x=>x!==null&&!deleted(x));}
 function hashOperation(input,raw,operation='insert'){
  const key=String(raw).trim().toUpperCase();if(!/^[A-Z0-9-]{1,18}$/.test(key))throw Error('Use um SKU de 1 a 18 letras, dígitos ou hífens.');
  if(!['insert','search','remove'].includes(operation))throw Error('Operação inválida');
  const t=clone(input),frames=[],home=hash(key)%t.size;let result='absent',tombstone=-1;
  const save=(slot,message)=>frames.push({table:clone(t),slot,key,hash:hash(key),home,message});
  save(home,`h(${key}) = ${hash(key)}; ${hash(key)} % ${t.size} = ${home}.`);
  if(t.mode==='chain'){
   const bucket=t.buckets[home];let found=-1;
   for(let j=0;j<bucket.length;j++){save(home,`Compare ${key} com ${bucket[j]} no balde ${home}. Colisão não implica igualdade.`);if(bucket[j]===key){found=j;break;}}
   if(found>=0){result='found';if(operation==='remove'){bucket.splice(found,1);result='removed';}save(home,operation==='insert'?'Chave já cadastrada: não duplicar.':operation==='remove'?'Chave removida; as demais permanecem.':'Chave encontrada.');}
   else if(operation==='insert'){if(keys(t).length>=20)throw Error('Limite didático de 20 chaves.');bucket.push(key);result='inserted';save(home,'Acrescente ao encadeamento do balde.');}else save(home,'Fim do encadeamento: chave ausente.');
  }else{
   let empty=-1,found=-1;
   for(let step=0;step<t.size;step++){
    const slot=(home+step)%t.size,value=t.buckets[slot];save(slot,`Sondagem ${step}: (${home} + ${step}) % ${t.size} = ${slot}.`);
    if(deleted(value)){if(tombstone<0)tombstone=slot;save(slot,'Marcador de remoção: continue a busca; esta posição poderá ser reutilizada.');}
    else if(value===key){found=slot;break;}
    else if(value===null){empty=slot;break;}
    else save(slot,`Colisão com ${value}. Siga para a próxima posição, com retorno ao início.`);
   }
   if(found>=0){result='found';if(operation==='remove'){t.buckets[found]={deleted:true};result='removed';}save(found,operation==='remove'?'Marque a remoção sem interromper buscas futuras.':operation==='insert'?'Chave já cadastrada: não duplicar.':'Chave encontrada.');}
   else if(operation==='insert'){
    const slot=tombstone>=0?tombstone:empty;
    if(slot<0){result='full';save(home,'Tabela cheia: nenhuma chave foi sobrescrita.');}else{t.buckets[slot]=key;result='inserted';save(slot,'Posição disponível: chave inserida.');}
   }else save(home,'Chave ausente após o percurso necessário.');
  }return {table:t,frames,result};
 }
 function rehash(input,size,mode){const values=keys(input);if(mode==='linear'&&values.length>size)throw Error('As chaves não cabem nessa tabela. A configuração anterior foi preservada.');let t=table(size,mode);const frames=[];for(const key of values){const r=hashOperation(t,key);t=r.table;frames.push(...r.frames);}return {table:t,frames};}
 const height=n=>n?1+Math.max(height(n.left),height(n.right)):0;
 const balance=n=>n?height(n.left)-height(n.right):0;
 function traversal(n,order='in'){if(!n)return [];if(!['in','pre','post'].includes(order))throw Error('Percurso inválido');const item={id:n.id,value:n.value};return [...(order==='pre'?[item]:[]),...traversal(n.left,order),...(order==='in'?[item]:[]),...traversal(n.right,order),...(order==='post'?[item]:[])];}
 function treeSearch(root,value){const path=[];let node=root;while(node){path.push(node.id);if(value===node.value)return {path,found:true};node=value<node.value?node.left:node.right;}return {path,found:false};}
 function treeOperation(input,value,mode='bst',operation='insert'){
  if(!Number.isInteger(value)||value<0||value>999)throw Error('Use um inteiro de 0 a 999.');if(!['bst','avl'].includes(mode))throw Error('Modo inválido');
  let root=clone(input);const frames=[];let serial=Math.max(0,...traversal(root).map(n=>Number(n.id.slice(1))))+1;
  const save=(message,active=[],rotation=false)=>frames.push({root:clone(root),message,active:active.slice(),rotation});
  save('Antes da operação.');const search=treeSearch(root,value);
  for(const id of search.path)save(`Compare ${value} com o nó destacado.`,[id]);
  if(operation==='search'){save(search.found?'Valor encontrado.':'Valor ausente.',search.path.slice(-1));return {root,frames,found:search.found};}
  if(operation==='insert'){
   if(search.found){save('Valor repetido: este TAD não insere duplicatas.');return {root,frames};}
   if(traversal(root).length>=15)throw Error('Limite visual de 15 nós.');
   const insert=n=>{if(!n)return {id:'n'+serial++,value,left:null,right:null};if(value<n.value)n.left=insert(n.left);else n.right=insert(n.right);return n;};root=insert(root);save('Novo nó conectado pela regra de ordenação da ABB.',[treeSearch(root,value).path.at(-1)]);
  }else if(operation==='remove'){
   if(!search.found){save('Valor ausente: nada a remover.');return {root,frames};}
   const remove=(n,v)=>{if(!n)return null;if(v<n.value)n.left=remove(n.left,v);else if(v>n.value)n.right=remove(n.right,v);else{if(!n.left)return n.right;if(!n.right)return n.left;let successor=n.right;while(successor.left)successor=successor.left;save(`Dois filhos: sucessor em ordem = ${successor.value}. Seu valor substituirá ${n.value}.`,[n.id,successor.id]);n.value=successor.value;n.right=remove(n.right,successor.value);}return n;};root=remove(root,value);save('Remoção concluída: preserve os filhos e a ordenação.');
  }else if(operation!=='balance')throw Error('Operação inválida');
  if(mode==='avl'||operation==='balance'){
   const at=path=>path.reduce((node,key)=>node[key],root);
   const rotate=(path,direction)=>{const a=at(path),b=direction==='left'?a.right:a.left;if(direction==='left'){a.right=b.left;b.left=a;}else{a.left=b.right;b.right=a;}if(!path.length)root=b;else at(path.slice(0,-1))[path.at(-1)]=b;save(`Rotação à ${direction==='left'?'esquerda':'direita'} em ${a.value}. Subárvores são religadas; a ordem em-ordem permanece.`,[a.id,b.id],true);};
   const imbalance=(n,path=[])=>{if(!n)return null;return imbalance(n.left,[...path,'left'])||imbalance(n.right,[...path,'right'])||(Math.abs(balance(n))>1?{path,bf:balance(n)}:null);};
   let next,guard=0;while((next=imbalance(root))){if(guard++>100)throw Error('Não foi possível balancear.');const n=at(next.path);save(`Desequilíbrio em ${n.value}: fator ${next.bf}. Identifique a rotação.`,[n.id]);if(next.bf>1){if(balance(n.left)<0)rotate([...next.path,'left'],'left');rotate(next.path,'right');}else{if(balance(n.right)>0)rotate([...next.path,'right'],'right');rotate(next.path,'left');}}
   save('Propriedade AVL conferida: todo fator de balanceamento está entre −1 e 1.');
  }return {root,frames};
 }
 function treeSequence(values,mode='bst'){let root=null,frames=[];for(const v of values){const r=treeOperation(root,v,mode);root=r.root;frames.push(...r.frames);}return {root,frames};}
 function validateTree(root){const ids=new Set(),values=[];function walk(n,min,max){if(!n)return;if(ids.has(n.id)||n.value<=min||n.value>=max)throw Error('ABB inválida');ids.add(n.id);walk(n.left,min,n.value);values.push(n.value);walk(n.right,n.value,max);}walk(root,-Infinity,Infinity);return {values,height:height(root),balanced:traversal(root).every(x=>{function find(n){if(!n)return null;return n.id===x.id?n:find(n.left)||find(n.right);}return Math.abs(balance(find(root)))<=1;})};}
 return {clone,references,reachable,hash,table,keys,deleted,hashOperation,rehash,height,balance,traversal,treeSearch,treeOperation,treeSequence,validateTree};
});
