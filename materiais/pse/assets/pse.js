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
