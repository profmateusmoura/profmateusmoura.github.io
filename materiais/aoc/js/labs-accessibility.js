(() => {
const host=document.querySelector('.aoc-content'); if(!host)return;
function improve(){
 host.querySelectorAll('input,select').forEach((e)=>{if(!e.getAttribute('aria-label')&&!e.closest('label'))e.setAttribute('aria-label',(e.id||'Controle do laboratório').replaceAll('-',' '));});
 host.querySelectorAll('button').forEach((e)=>{e.type='button';if(!e.getAttribute('aria-label')&&e.title)e.setAttribute('aria-label',e.title);});
 host.querySelectorAll('.svg-wrap').forEach((e)=>{e.tabIndex=0;e.setAttribute('aria-label','Diagrama com rolagem horizontal');});
 host.querySelectorAll('svg').forEach((e)=>{if(!e.getAttribute('aria-label')){e.setAttribute('role','img');e.setAttribute('aria-label',e.closest('.sim-box')?.querySelector('.sim-title')?.textContent||'Diagrama do laboratório');}});
}
improve(); new MutationObserver(improve).observe(host,{childList:true,subtree:true});
})();
