const fs=require('fs'),vm=require('vm'),assert=require('assert/strict');
class Node{
 constructor(){this.children=[];this.events={};this.value='0';this.textContent='';}
 append(n){n.parent=this;this.children.push(n);}replaceChildren(){this.children=[];}remove(){this.parent.children.splice(this.parent.children.indexOf(this),1);}scrollIntoView(){}addEventListener(n,f){this.events[n]=f;}
}
const labs=Array.from({length:4},()=>{const root=new Node();root.nodes={};for(const name of ['data-rastro','data-presenca','data-avancar','data-reset'])root.nodes[name]=new Node();root.nodes['data-rastro'].append(new Node());root.querySelector=s=>root.nodes[s.slice(1,-1)];return root;});
const document={querySelectorAll:s=>s==='.eps-lab'?labs:[],getElementById:()=>null,createElement:()=>new Node()};
vm.runInNewContext(fs.readFileSync(process.argv[2],'utf8'),{document,window:{addEventListener(){}}});
for(const lab of labs){const n=lab.nodes; n['data-avancar'].events.click();assert.match(n['data-rastro'].children[1].textContent,/sem peça.*Não.*apagado/);n['data-presenca'].value='1';n['data-avancar'].events.click();assert.match(n['data-rastro'].children[2].textContent,/Leitura 2.*presente.*Sim.*aceso/);for(let i=0;i<30;i++)n['data-avancar'].events.click();assert.equal(n['data-rastro'].children.length,21);n['data-reset'].events.click();assert.equal(n['data-rastro'].children.length,1);assert.match(n['data-rastro'].children[0].textContent,/Configuração/);n['data-avancar'].events.click();assert.match(n['data-rastro'].children[1].textContent,/Leitura 1/);}
console.log('OK: quatro atividades EPS, caminhos, histórico limitado, reinício e contagem. Teste DOM; não substitui inspeção visual.');
