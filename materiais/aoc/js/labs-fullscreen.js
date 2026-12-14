(() => {
  'use strict';
  document.querySelectorAll('.aoc-content .sim-box').forEach((panel, index) => {
    if (panel.querySelector('.aoc-expand-button')) return;
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'aoc-expand-button';
    panel.id ||= 'aoc-laboratorio-' + (index + 1);
    button.setAttribute('aria-controls', panel.id);
    button.setAttribute('aria-expanded', 'false');
    let previousFocus, busy = false, wasOpen = false;
    const open = () => document.fullscreenElement === panel || panel.classList.contains('aoc-expanded');
    function update() {
      const expanded = open();
      button.textContent = expanded ? 'Voltar ao material' : 'Abrir em tela inteira';
      button.setAttribute('aria-expanded', String(expanded));
      document.body.classList.toggle('aoc-expanded-open', Boolean(document.querySelector('.aoc-expanded')));
      if (expanded && !wasOpen) button.focus();
      if (!expanded && wasOpen) previousFocus?.focus();
      wasOpen = expanded;
    }
    async function close() {
      if (document.fullscreenElement === panel) await document.exitFullscreen();
      panel.classList.remove('aoc-expanded');
      update();
    }
    button.addEventListener('click', async () => {
      if (busy) return;
      busy = true;
      try {
        if (open()) { await close(); return; }
        previousFocus = document.activeElement;
        if (panel.requestFullscreen) {
          try { await panel.requestFullscreen(); update(); return; } catch { /* Embedded/offline restrictions: expand within the page. */ }
        }
        panel.classList.add('aoc-expanded');
        update();
      } finally { busy = false; }
    });
    panel.addEventListener('keydown', event => {
      if (!open()) return;
      if (event.key === 'Escape' && panel.classList.contains('aoc-expanded')) {
        event.preventDefault(); close(); return;
      }
      if (event.key === 'Tab') {
        const controls = [...panel.querySelectorAll('button:not(:disabled),input:not(:disabled),select:not(:disabled),textarea:not(:disabled),summary,a[href],[tabindex="0"]')]
          .filter(node => node.getClientRects().length && !node.closest('[hidden]'));
        const first = controls[0], last = controls.at(-1);
        if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last?.focus(); }
        else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first?.focus(); }
      }
    });
    document.addEventListener('fullscreenchange', update);
    panel.prepend(button);
    update();
  });
})();

