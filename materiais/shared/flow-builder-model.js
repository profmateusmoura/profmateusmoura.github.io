(function(root){
'use strict';
const types={terminal:'Início / Fim',input:'Entrada de dados',manual:'Entrada pelo teclado',output:'Saída no visor',process:'Processamento',decision:'Decisão',preparation:'Preparação',delay:'Espera',storage:'Armazenamento',connector:'Conector',subroutine:'Sub-rotina'};
function validate(value){
 if(!value||value.version!==1||!Array.isArray(value.nodes)||!Array.isArray(value.edges)||value.nodes.length>200||value.edges.length>400)throw Error('Arquivo de fluxograma inválido ou grande demais.');
 const ids=new Set();
 const nodes=value.nodes.map(n=>{if(!n||!/^n[0-9]{1,8}$/.test(n.id)||ids.has(n.id)||!Object.hasOwn(types,n.type)||typeof n.label!=='string'||n.label.length>220||typeof n.origin!=='string'||n.origin.length>4000||!Number.isFinite(n.x)||!Number.isFinite(n.y)||n.x<0||n.y<0||n.x>3500||n.y>3500)throw Error('Bloco inválido.');ids.add(n.id);return{id:n.id,type:n.type,label:n.label,origin:n.origin,x:n.x,y:n.y};});
 const seen=new Set();const edges=value.edges.map(e=>{if(!e||!ids.has(e.from)||!ids.has(e.to)||typeof e.label!=='string'||e.label.length>40||seen.has(e.from+'|'+e.to+'|'+e.label))throw Error('Conexão inválida ou repetida.');seen.add(e.from+'|'+e.to+'|'+e.label);return{from:e.from,to:e.to,label:e.label};});
 return{version:1,nodes,edges};
}
function remove(graph,id){return{version:1,nodes:graph.nodes.filter(n=>n.id!==id),edges:graph.edges.filter(e=>e.from!==id&&e.to!==id)};}
function review(graph){
 const messages=[];if(!graph.nodes.length)return['Adicione blocos antes de conferir.'];
 if(!graph.nodes.some(n=>n.type==='terminal'))messages.push('Inclua um terminal de início. Um fluxo de função também precisa do seu início e retorno independentes.');
 for(const n of graph.nodes){const exits=graph.edges.filter(e=>e.from===n.id);
 if(!n.label.trim())messages.push(n.id+': escreva um texto curto.');
 if(n.type==='decision'&&(!exits.some(e=>e.label.toLowerCase()==='sim')||!exits.some(e=>e.label.toLowerCase()==='não'||e.label.toLowerCase()==='nao')))messages.push(n.id+': identifique os caminhos Sim e Não da decisão.');
 if(graph.nodes.length>1&&!graph.edges.some(e=>e.from===n.id||e.to===n.id))messages.push(n.id+': bloco sem conexão.');
 }
 return messages.length?messages:['Estrutura básica conferida. Isso não valida a solução: execute os cenários do enunciado e revise a lógica com o professor.'];
}
const api={types,validate,remove,review};if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.FlowBuilderModel=api;
})(typeof window!=='undefined'?window:globalThis);
