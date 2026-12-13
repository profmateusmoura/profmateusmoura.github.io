/* Laboratorio Interativo Completo - Capitulo 2 (6 Simulacoes) */

document.addEventListener('DOMContentLoaded', () => {
  initLab21_Switches();
  initLab22_GatesAndNand();
  initLab23_DeMorgan();
  initLab24_Canonical();
  initLab25_KMap();
  initLab26_SevenSeg();
});

// =========================================================================
// LAB 2.1: Interruptores Eletricos (Serie AND, Paralelo OR, Inversor NOT)
// =========================================================================
function initLab21_Switches() {
  let mode = 'AND';
  let swA = 0, swB = 0;

  window.lab21SetMode = (m) => {
    mode = m;
    ['AND', 'OR', 'NOT'].forEach(k => {
      const b = document.getElementById(`lab21-m-${k}`);
      if (b) b.classList.toggle('active', k === m);
    });
    render();
  };
  window.lab21ToggleA = () => { swA = swA ? 0 : 1; render(); };
  window.lab21ToggleB = () => { swB = swB ? 0 : 1; render(); };

  function render() {
    const svg = document.getElementById('lab21-svg');
    if (!svg) return;
    let lamp = 0, expr = '';
    if (mode === 'AND') { lamp = swA & swB; expr = `Y = A · B = ${swA} · ${swB} = ${lamp}`; }
    if (mode === 'OR')  { lamp = swA | swB; expr = `Y = A + B = ${swA} + ${swB} = ${lamp}`; }
    if (mode === 'NOT') { lamp = swA ? 0 : 1; expr = `Y = ~A = ~${swA} = ${lamp}`; }

    const bA = document.getElementById('lab21-btn-a');
    const bB = document.getElementById('lab21-btn-b');
    bA.textContent = swA; bA.className = 'bit-btn' + (swA ? ' on' : '');
    bB.textContent = swB; bB.className = 'bit-btn' + (swB ? ' on' : '');
    bB.style.opacity = mode === 'NOT' ? '0.3' : '1';
    bB.disabled = mode === 'NOT';

    document.getElementById('lab21-expr').textContent = expr;

    const wOn = '#2563eb', wOff = '#94a3b8';
    const lampFill = lamp ? '#facc15' : 'none';
    const lampStroke = lamp ? '#eab308' : '#94a3b8';

    let html = '';
    // Battery left
    html += `<line x1="30" y1="50" x2="30" y2="130" stroke="${wOn}" stroke-width="3"/>`;
    html += `<line x1="18" y1="82" x2="42" y2="82" stroke="${wOn}" stroke-width="4"/>`;
    html += `<line x1="24" y1="94" x2="36" y2="94" stroke="${wOff}" stroke-width="3"/>`;
    html += `<text x="12" y="75" font-size="11" fill="currentColor" font-family="monospace">+5V</text>`;

    // Return wire bottom
    html += `<line x1="30" y1="130" x2="330" y2="130" stroke="${lamp ? wOn : wOff}" stroke-width="3"/>`;
    html += `<line x1="330" y1="98" x2="330" y2="130" stroke="${lamp ? wOn : wOff}" stroke-width="3"/>`;

    // Lamp right
    html += `<circle cx="330" cy="80" r="18" fill="${lampFill}" stroke="${lampStroke}" stroke-width="3"/>`;
    html += `<text x="330" y="84" font-size="12" font-weight="bold" text-anchor="middle" fill="${lamp ? '#0f172a' : 'currentColor'}">${lamp ? 'ON' : 'OFF'}</text>`;

    if (mode === 'AND') {
      html += `<line x1="30" y1="50" x2="90" y2="50" stroke="${wOn}" stroke-width="3"/>`;
      // Switch A
      html += `<circle cx="90" cy="50" r="4" fill="currentColor"/><circle cx="145" cy="50" r="4" fill="currentColor"/>`;
      html += `<line x1="90" y1="50" x2="145" y2="${swA ? 50 : 28}" stroke="${swA ? wOn : wOff}" stroke-width="3"/>`;
      html += `<text x="117" y="22" font-size="11" text-anchor="middle" fill="currentColor" font-family="monospace">A=${swA}</text>`;
      html += `<line x1="145" y1="50" x2="195" y2="50" stroke="${swA ? wOn : wOff}" stroke-width="3"/>`;
      // Switch B
      html += `<circle cx="195" cy="50" r="4" fill="currentColor"/><circle cx="250" cy="50" r="4" fill="currentColor"/>`;
      html += `<line x1="195" y1="50" x2="250" y2="${swB ? 50 : 28}" stroke="${(swA && swB) ? wOn : wOff}" stroke-width="3"/>`;
      html += `<text x="222" y="22" font-size="11" text-anchor="middle" fill="currentColor" font-family="monospace">B=${swB}</text>`;
      html += `<line x1="250" y1="50" x2="330" y2="50" stroke="${lamp ? wOn : wOff}" stroke-width="3"/>`;
      html += `<line x1="330" y1="50" x2="330" y2="62" stroke="${lamp ? wOn : wOff}" stroke-width="3"/>`;
    } else if (mode === 'OR') {
      html += `<line x1="30" y1="50" x2="90" y2="50" stroke="${wOn}" stroke-width="3"/>`;
      // Split
      html += `<line x1="90" y1="30" x2="90" y2="85" stroke="${wOn}" stroke-width="3"/>`;
      html += `<line x1="90" y1="30" x2="135" y2="30" stroke="${wOn}" stroke-width="3"/>`;
      html += `<line x1="90" y1="85" x2="135" y2="85" stroke="${wOn}" stroke-width="3"/>`;
      // Switch A top
      html += `<circle cx="135" cy="30" r="4" fill="currentColor"/><circle cx="195" cy="30" r="4" fill="currentColor"/>`;
      html += `<line x1="135" y1="30" x2="195" y2="${swA ? 30 : 12}" stroke="${swA ? wOn : wOff}" stroke-width="3"/>`;
      html += `<text x="165" y="10" font-size="10" text-anchor="middle" fill="currentColor" font-family="monospace">A=${swA}</text>`;
      // Switch B bottom
      html += `<circle cx="135" cy="85" r="4" fill="currentColor"/><circle cx="195" cy="85" r="4" fill="currentColor"/>`;
      html += `<line x1="135" y1="85" x2="195" y2="${swB ? 85 : 67}" stroke="${swB ? wOn : wOff}" stroke-width="3"/>`;
      html += `<text x="165" y="105" font-size="10" text-anchor="middle" fill="currentColor" font-family="monospace">B=${swB}</text>`;
      // Rejoin
      html += `<line x1="195" y1="30" x2="240" y2="30" stroke="${swA ? wOn : wOff}" stroke-width="3"/>`;
      html += `<line x1="195" y1="85" x2="240" y2="85" stroke="${swB ? wOn : wOff}" stroke-width="3"/>`;
      html += `<line x1="240" y1="30" x2="240" y2="85" stroke="${lamp ? wOn : wOff}" stroke-width="3"/>`;
      html += `<line x1="240" y1="55" x2="330" y2="55" stroke="${lamp ? wOn : wOff}" stroke-width="3"/>`;
      html += `<line x1="330" y1="55" x2="330" y2="62" stroke="${lamp ? wOn : wOff}" stroke-width="3"/>`;
    } else {
      // NOT (Normally Closed)
      html += `<line x1="30" y1="50" x2="135" y2="50" stroke="${wOn}" stroke-width="3"/>`;
      html += `<circle cx="135" cy="50" r="4" fill="currentColor"/><circle cx="205" cy="50" r="4" fill="currentColor"/>`;
      html += `<line x1="135" y1="50" x2="205" y2="${swA ? 26 : 50}" stroke="${lamp ? wOn : wOff}" stroke-width="3"/>`;
      html += `<text x="170" y="20" font-size="11" text-anchor="middle" fill="currentColor" font-family="monospace">Botão NF (A=${swA})</text>`;
      html += `<line x1="205" y1="50" x2="330" y2="50" stroke="${lamp ? wOn : wOff}" stroke-width="3"/>`;
      html += `<line x1="330" y1="50" x2="330" y2="62" stroke="${lamp ? wOn : wOff}" stroke-width="3"/>`;
    }
    svg.innerHTML = html;
  }
  render();
}

// =========================================================================
// LAB 2.2: Bancada das 7 Portas + Construtor Universal (so com NAND)
// =========================================================================
function initLab22_GatesAndNand() {
  let gate = 'XOR', a = 0, b = 1;
  let nandTarget = 'OR';

  const evalG = (g, x, y) => {
    switch (g) {
      case 'NOT':  return x ? 0 : 1;
      case 'AND':  return x & y;
      case 'OR':   return x | y;
      case 'NAND': return (x & y) ? 0 : 1;
      case 'NOR':  return (x | y) ? 0 : 1;
      case 'XOR':  return x ^ y;
      case 'XNOR': return (x ^ y) ? 0 : 1;
    }
    return 0;
  };

  window.lab22Tab = (t) => {
    document.getElementById('lab22-p-gates').style.display = t === 'gates' ? 'block' : 'none';
    document.getElementById('lab22-p-nand').style.display = t === 'nand' ? 'block' : 'none';
    document.getElementById('lab22-t-gates').classList.toggle('active', t === 'gates');
    document.getElementById('lab22-t-nand').classList.toggle('active', t === 'nand');
  };

  window.lab22SetGate = (g) => { gate = g; renderGates(); };
  window.lab22ToggleA = () => { a = a ? 0 : 1; renderGates(); renderNand(); };
  window.lab22ToggleB = () => { b = b ? 0 : 1; renderGates(); renderNand(); };
  window.lab22SetNand = (t) => { nandTarget = t; renderNand(); };

  function renderGates() {
    const out = evalG(gate, a, b);
    const btnA = document.getElementById('lab22-a');
    const btnB = document.getElementById('lab22-b');
    if (!btnA) return;
    btnA.textContent = a; btnA.className = 'bit-btn' + (a ? ' on' : '');
    btnB.textContent = b; btnB.className = 'bit-btn' + (b ? ' on' : '');
    btnB.style.opacity = gate === 'NOT' ? '0.3' : '1';
    document.getElementById('lab22-gname').textContent = gate;
    document.getElementById('lab22-out').textContent = out;
    document.getElementById('lab22-out').style.color = out ? 'var(--primary)' : 'var(--text-muted)';

    const tbody = document.getElementById('lab22-tt');
    tbody.innerHTML = '';
    const rows = gate === 'NOT' ? [[0, 0], [1, 0]] : [[0, 0], [0, 1], [1, 0], [1, 1]];
    rows.forEach(([x, y]) => {
      const r = evalG(gate, x, y);
      const act = x === a && (gate === 'NOT' || y === b);
      tbody.innerHTML += `<tr style="${act ? 'background:var(--primary-soft)' : ''}"><td><code>${x}</code></td><td><code>${gate === 'NOT' ? '-' : y}</code></td><td><strong><code>${r}</code></strong></td></tr>`;
    });
  }

  function renderNand() {
    const el = document.getElementById('lab22-nand-view');
    if (!el) return;
    const nand = (x, y) => (x & y) ? 0 : 1;
    let diag = '';
    if (nandTarget === 'NOT') {
      const out = nand(a, a);
      diag = `Entrada A = ${a}
  A ──┬──► [ NAND ] ──► ~A = ${out}
      └──►`;
    } else if (nandTarget === 'AND') {
      const mid = nand(a, b);
      const out = nand(mid, mid);
      diag = `Entradas: A=${a}, B=${b}
  A ──► [ NAND 1 ] ──(${mid})──┬──► [ NAND 2 ] ──► A·B = ${out}
  B ──►                     └──►`;
    } else {
      const na = nand(a, a);
      const nb = nand(b, b);
      const out = nand(na, nb);
      diag = `Entradas: A=${a}, B=${b}
  A ──┬► [ NAND 1 ] ──(~A=${na})──┐
      └►                          ├──► [ NAND 3 ] ──► A+B = ${out}
  B ──┬► [ NAND 2 ] ──(~B=${nb})──┘
      └►`;
    }
    el.textContent = diag;
  }

  renderGates();
  renderNand();
}

// =========================================================================
// LAB 2.3: Equivalencia Viva de De Morgan (Bubble Pushing)
// =========================================================================
function initLab23_DeMorgan() {
  let law = 1; // 1: ~(A.B) = ~A + ~B, 2: ~(A+B) = ~A . ~B
  let pushed = false;
  let a = 1, b = 0;

  window.lab23SetLaw = (l) => { law = l; pushed = false; render(); };
  window.lab23Push = () => { pushed = !pushed; render(); };
  window.lab23Toggle = (which) => { if (which === 'A') a = a ? 0 : 1; else b = b ? 0 : 1; render(); };

  function render() {
    const outLeft = law === 1 ? ((a & b) ? 0 : 1) : ((a | b) ? 0 : 1);
    const outRight = law === 1 ? ((a ? 0 : 1) | (b ? 0 : 1)) : ((a ? 0 : 1) & (b ? 0 : 1));
    const eqLeft = law === 1 ? '~(A · B)' : '~(A + B)';
    const eqRight = law === 1 ? '~A + ~B' : '~A · ~B';

    document.getElementById('lab23-a').textContent = a;
    document.getElementById('lab23-b').textContent = b;
    document.getElementById('lab23-a').className = 'bit-btn' + (a ? ' on' : '');
    document.getElementById('lab23-b').className = 'bit-btn' + (b ? ' on' : '');

    document.getElementById('lab23-status').innerHTML = pushed
      ? `<strong>Bolha empurrada!</strong> <code>${eqLeft}</code> transformou-se em <code>${eqRight}</code> → Saída idêntica: <strong>${outRight}</strong>`
      : `<strong>Forma original:</strong> <code>${eqLeft}</code> = <strong>${outLeft}</strong> (Clique em "Empurrar Bolha" para aplicar De Morgan)`;

    const tbody = document.getElementById('lab23-tt');
    tbody.innerHTML = [[0,0],[0,1],[1,0],[1,1]].map(([x,y]) => {
      const lVal = law === 1 ? ((x & y) ? 0 : 1) : ((x | y) ? 0 : 1);
      const rVal = law === 1 ? ((x ? 0 : 1) | (y ? 0 : 1)) : ((x ? 0 : 1) & (y ? 0 : 1));
      const act = x === a && y === b;
      return `<tr style="${act ? 'background:var(--primary-soft)' : ''}"><td><code>${x}</code></td><td><code>${y}</code></td><td><code>${lVal}</code></td><td><code>${rVal}</code></td><td class="badge-ok">Idêntico</td></tr>`;
    }).join('');
  }
  render();
}

// =========================================================================
// LAB 2.4: Gerador de Equacao Canonica (SOP / POS) 3 variaveis
// =========================================================================
function initLab24_Canonical() {
  let outputs = [0, 0, 0, 1, 0, 1, 1, 1]; // Majority preset

  window.lab24Preset = (arr) => { outputs = [...arr]; render(); };
  window.lab24ToggleRow = (i) => { outputs[i] = outputs[i] ? 0 : 1; render(); };

  function render() {
    const tbody = document.getElementById('lab24-tt');
    if (!tbody) return;
    tbody.innerHTML = '';
    const sopTerms = [], posTerms = [];

    for (let i = 0; i < 8; i++) {
      const a = (i >> 2) & 1, b = (i >> 1) & 1, c = i & 1;
      const y = outputs[i];
      if (y === 1) {
        sopTerms.push(`${a ? 'A' : "A'"}${b ? 'B' : "B'"}${c ? 'C' : "C'"}`);
      } else {
        posTerms.push(`(${a ? "A'" : 'A'}+${b ? "B'" : 'B'}+${c ? "C'" : 'C'})`);
      }
      tbody.innerHTML += `<tr><td><code>m${i}</code></td><td><code>${a}</code></td><td><code>${b}</code></td><td><code>${c}</code></td><td><button class="tt-toggle ${y ? 'on' : ''}" onclick="lab24ToggleRow(${i})">${y}</button></td></tr>`;
    }

    document.getElementById('lab24-sop').textContent = sopTerms.length ? 'Y = ' + sopTerms.join(' + ') : 'Y = 0';
    document.getElementById('lab24-pos').textContent = posTerms.length ? 'Y = ' + posTerms.join(' · ') : 'Y = 1';
  }
  render();
}

// =========================================================================
// LAB 2.5: Mapa de Karnaugh Interativo (4 Variaveis com Don't Care)
// =========================================================================
function initLab25_KMap() {
  // Default: Segment 'a' of BCD 7-seg (0,2,3,5,6,7,8,9 = 1; 1,4 = 0; 10..15 = X)
  let vals = [1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 'X', 'X', 'X', 'X', 'X', 'X'];
  const gray = [0, 1, 3, 2];
  const grayStr = ['00', '01', '11', '10'];

  window.lab25Cycle = (m) => {
    vals[m] = vals[m] === 0 ? 1 : (vals[m] === 1 ? 'X' : 0);
    render();
  };
  window.lab25Clear = () => { vals = Array(16).fill(0); render(); };
  window.lab25PresetSegA = () => { vals = [1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 'X', 'X', 'X', 'X', 'X', 'X']; render(); };

  // Simple exact 4-variable SOP minimizer (greedy prime implicants)
  function solveKMap() {
    const ones = [];
    const allowed = new Set();
    for (let i = 0; i < 16; i++) {
      if (vals[i] === 1) { ones.push(i); allowed.add(i); }
      if (vals[i] === 'X') allowed.add(i);
    }
    if (ones.length === 0) return 'Y = 0';
    if (allowed.size === 16) return 'Y = 1';

    // Generate all valid power-of-2 subcubes (masks 0..15)
    const cubes = [];
    for (let mask = 0; mask < 16; mask++) {
      for (let base = 0; base < 16; base++) {
        if ((base & mask) !== 0) continue;
        // Build cells covered by (base, mask) where mask bits are don't-care variables
        const cells = [];
        let ok = true;
        for (let i = 0; i < 16; i++) {
          if ((i & ~mask) === base) {
            if (!allowed.has(i)) { ok = false; break; }
            cells.push(i);
          }
        }
        if (ok && cells.some(c => vals[c] === 1)) {
          cubes.push({ base, mask, cells, size: cells.length });
        }
      }
    }
    // Keep only prime implicants (maximal cubes)
    const primes = cubes.filter((c, idx) =>
      !cubes.some((other, j) => j !== idx && other.size > c.size && c.cells.every(x => other.cells.includes(x)))
    );

    const uncovered = new Set(ones);
    const chosen = [];
    // Pick essential primes first, then largest coverage
    while (uncovered.size > 0) {
      let best = null, bestCov = 0;
      for (const p of primes) {
        const cov = p.cells.filter(c => uncovered.has(c)).length;
        if (cov > bestCov || (cov === bestCov && best && p.size > best.size)) {
          best = p; bestCov = cov;
        }
      }
      if (!best || bestCov === 0) break;
      chosen.push(best);
      best.cells.forEach(c => uncovered.delete(c));
    }

    const vars = ['A', 'B', 'C', 'D'];
    const terms = chosen.map(c => {
      let t = '';
      for (let b = 0; b < 4; b++) {
        const bit = 3 - b;
        if (((c.mask >> bit) & 1) === 0) {
          t += ((c.base >> bit) & 1) ? vars[b] : vars[b] + "'";
        }
      }
      return t || '1';
    });
    return 'Y = ' + terms.join(' + ');
  }

  function render() {
    const tbl = document.getElementById('lab25-table');
    if (!tbl) return;
    let html = '<thead><tr><th>AB \ CD</th>' + grayStr.map(s => `<th>${s}</th>`).join('') + '</tr></thead><tbody>';
    for (let r = 0; r < 4; r++) {
      html += `<tr><th>${grayStr[r]}</th>`;
      for (let c = 0; c < 4; c++) {
        const m = (gray[r] << 2) | gray[c];
        const v = vals[m];
        html += `<td><button class="kmap-cell val-${v}" onclick="lab25Cycle(${m})">${v}<span class="m-idx">m${m}</span></button></td>`;
      }
      html += '</tr>';
    }
    html += '</tbody>';
    tbl.innerHTML = html;
    document.getElementById('lab25-eq').textContent = solveKMap();
  }
  render();
}

// =========================================================================
// LAB 2.6: Display de 7 Segmentos (BCD/Hexa + Raio-X do Segmento 'a')
// =========================================================================
function initLab26_SevenSeg() {
  let bits = [0, 1, 0, 1]; // 5
  let hexMode = false;
  let showXray = false;

  // Segments [a, b, c, d, e, f, g] for 0..F
  const segMap = [
    [1,1,1,1,1,1,0], // 0
    [0,1,1,0,0,0,0], // 1
    [1,1,0,1,1,0,1], // 2
    [1,1,1,1,0,0,1], // 3
    [0,1,1,0,0,1,1], // 4
    [1,0,1,1,0,1,1], // 5
    [1,0,1,1,1,1,1], // 6
    [1,1,1,0,0,0,0], // 7
    [1,1,1,1,1,1,1], // 8
    [1,1,1,1,0,1,1], // 9
    [1,1,1,0,1,1,1], // A
    [0,0,1,1,1,1,1], // b
    [1,0,0,1,1,1,0], // C
    [0,1,1,1,1,0,1], // d
    [1,0,0,1,1,1,1], // E
    [1,0,0,0,1,1,1]  // F
  ];

  window.lab26ToggleBit = (i) => { bits[i] = bits[i] ? 0 : 1; render(); };
  window.lab26ToggleMode = () => { hexMode = !hexMode; render(); };
  window.lab26ToggleXray = () => { showXray = !showXray; render(); };

  function render() {
    const cont = document.getElementById('lab26-bits');
    if (!cont) return;
    const labels = ['D3', 'D2', 'D1', 'D0'];
    cont.innerHTML = bits.map((b, i) =>
      `<button class="bit-btn ${b ? 'on' : ''}" onclick="lab26ToggleBit(${i})">${b}<span class="weight">${labels[i]}</span></button>`
    ).join('');

    const val = (bits[0] << 3) | (bits[1] << 2) | (bits[2] << 1) | bits[3];
    const isInvalidBCD = !hexMode && val > 9;
    const segs = isInvalidBCD ? [0,0,0,0,0,0,0] : segMap[val];

    document.getElementById('lab26-mode-btn').textContent = hexMode ? 'Modo: Hexadecimal (0–F)' : 'Modo: BCD (0–9, 10–15 = X)';
    document.getElementById('lab26-val').textContent = isInvalidBCD
      ? `${val} (Don't Care em BCD)`
      : `${val} (Hex: ${val.toString(16).toUpperCase()})`;

    const names = ['a','b','c','d','e','f','g'];
    names.forEach((n, idx) => {
      const el = document.getElementById(`seg-${n}`);
      if (el) el.setAttribute('class', segs[idx] ? 'seg-on' : 'seg-off');
    });

    const xrayEl = document.getElementById('lab26-xray');
    xrayEl.style.display = showXray ? 'block' : 'none';
    if (showXray) {
      const [d3, d2, d1, d0] = bits;
      const xnor = (d2 === d0) ? 1 : 0;
      const segA = (d3 | d1 | xnor) ? 1 : 0;
      xrayEl.innerHTML = `<strong>Raio-X do Segmento <code>a</code> (Equação do K-Map BCD):</strong><br>
      <code>a = D3 + D1 + (D2 ⊙ D0)</code> = <code>${d3} + ${d1} + (${d2} ⊙ ${d0})</code> = <code>${d3} + ${d1} + ${xnor}</code> = <strong>${segA}</strong>`;
    }
  }
  render();
}
