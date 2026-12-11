// Uso: node render.cjs pasta_fluxos [caminho_para_@viz-js/viz]
const fs=require('node:fs'),path=require('node:path');
const {instance}=require(process.argv[3]||'@viz-js/viz');
(async()=>{const viz=await instance(),dir=process.argv[2];let n=0;
for(const name of fs.readdirSync(dir).filter(n=>n.endsWith('.dot'))){
 const svg=viz.renderString(fs.readFileSync(path.join(dir,name),'utf8'),{format:'svg'});
 fs.writeFileSync(path.join(dir,name.replace('.dot','.raw.svg')),svg);n++;
}console.log(n+' layouts calculados.');})();
