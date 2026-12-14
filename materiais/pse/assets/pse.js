(() => {
  'use strict';
  // Tabelas navegáveis por teclado, sem obrigar a página toda a transbordar.
  document.querySelectorAll('.pse-content table').forEach(table => {
    let wrap = table.parentElement;
    if (!wrap.matches('.table-wrap,.table-scroll')) {
      wrap = document.createElement('div');
      wrap.className = 'table-scroll';
      table.before(wrap);
      wrap.append(table);
    }
    wrap.tabIndex = 0;
    wrap.setAttribute('role', 'region');
    wrap.setAttribute('aria-label', table.caption?.textContent || 'Tabela; use as setas para rolar horizontalmente');
  });
  const printButton = document.getElementById('print-sheet');
  if (printButton) {
    printButton.addEventListener('click', () => {
      document.body.classList.add('print-sheet');
      window.print();
    });
    window.addEventListener('afterprint', () => document.body.classList.remove('print-sheet'));
  }
})();

document.querySelectorAll('.eps-lab').forEach(lab=>{
let count=0;const trace=lab.querySelector('[data-rastro]');
lab.querySelector('[data-avancar]').addEventListener('click',()=>{count++;const present=lab.querySelector('[data-presenca]').value==='1';const line=document.createElement('li');line.textContent=`Leitura ${count}: ${present?'peça presente':'sem peça'} → decisão ${present?'Sim':'Não'} → LED ${present?'aceso':'apagado'}.`;trace.append(line);if(trace.children.length>21)trace.children[1].remove();line.scrollIntoView({block:'nearest'});});
lab.querySelector('[data-reset]').addEventListener('click',()=>{count=0;trace.replaceChildren();const line=document.createElement('li');line.textContent='Configuração: indicador apagado. Aguardando a primeira leitura.';trace.append(line);});});
document.getElementById('print-pins')?.addEventListener('click',()=>{document.body.classList.add('print-pins');window.print();});window.addEventListener('afterprint',()=>document.body.classList.remove('print-pins'));
