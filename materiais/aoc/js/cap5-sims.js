/* Laboratorio Interativo Completo - Capitulo 5 (6 Simulacoes) */

document.addEventListener('DOMContentLoaded', () => {
  initLab51_Adders();
  initLab52_RcaVsCla();
  initLab53_AddSub4();
  initLab54_AluSlice();
  initLab55_Alu32();
  initLab56_BarrelShifter();
});

// =========================================================================
// LAB 5.1: Bancada Meio-Somador & Somador Completo (Derivacao Viva)
// =========================================================================
function initLab51_Adders() {
  let mode = 'FA';
  let a = 1, b = 1, cin = 1;

  window.lab51SetMode = (m) => {
    mode = m;
    document.getElementById('lab51-m-HA').classList.toggle('active', m === 'HA');
    document.getElementById('lab51-m-FA').classList.toggle('active', m === 'FA');
    render();
  };
  window.lab51Toggle = (which) => {
    if (which === 'A') a = a ? 0 : 1;
    if (which === 'B') b = b ? 0 : 1;
    if (which === 'C') cin = cin ? 0 : 1;
    render();
  };

  function render() {
    const btnA = document.getElementById('lab51-a');
    const btnB = document.getElementById('lab51-b');
    const btnC = document.getElementById('lab51-cin');
    if (!btnA) return;

    btnA.textContent = a; btnA.className = 'bit-btn' + (a ? ' on' : '');
    btnB.textContent = b; btnB.className = 'bit-btn' + (b ? ' on' : '');
    btnC.textContent = cin; btnC.className = 'bit-btn' + (cin ? ' on' : '');
    btnC.disabled = (mode === 'HA');
    btnC.style.opacity = (mode === 'HA') ? '0.3' : '1';

    const p = a ^ b;
    const g = a & b;
    const sum = mode === 'HA' ? p : (p ^ cin);
    const pc = p & cin;
    const cout = mode === 'HA' ? g : (g | pc);

    document.getElementById('lab51-summary').innerHTML = mode === 'HA'
      ? `P = A⊕B = <strong>${p}</strong> · G = A·B = <strong>${g}</strong> → <strong>S = ${sum}</strong>, <strong>Cout = ${cout}</strong>`
      : `P = A⊕B = <strong>${p}</strong> · G = A·B = <strong>${g}</strong> · P·Cin = <strong>${pc}</strong> → <strong>S = ${sum}</strong>, <strong>Cout = ${cout}</strong>`;

    const cOn = '#2563eb', cOff = '#94a3b8';
    const svg = document.getElementById('lab51-svg');

    if (mode === 'HA') {
      svg.setAttribute('viewBox', '0 0 460 155');
      svg.setAttribute('height', '155');
      svg.innerHTML = `
        <text x="16" y="42" font-size="12" font-family="monospace" fill="currentColor">A=${a}</text>
        <line x1="56" y1="38" x2="170" y2="38" stroke="${a ? cOn : cOff}" stroke-width="3"/>
        <line x1="100" y1="38" x2="100" y2="105" stroke="${a ? cOn : cOff}" stroke-width="2.5"/>
        <line x1="100" y1="105" x2="170" y2="105" stroke="${a ? cOn : cOff}" stroke-width="2.5"/>

        <text x="16" y="128" font-size="12" font-family="monospace" fill="currentColor">B=${b}</text>
        <line x1="56" y1="124" x2="170" y2="124" stroke="${b ? cOn : cOff}" stroke-width="3"/>
        <line x1="125" y1="124" x2="125" y2="56" stroke="${b ? cOn : cOff}" stroke-width="2.5"/>
        <line x1="125" y1="56" x2="170" y2="56" stroke="${b ? cOn : cOff}" stroke-width="2.5"/>

        <rect x="170" y="26" width="84" height="42" rx="8" fill="var(--surface)" stroke="var(--primary)" stroke-width="2.2"/>
        <text x="212" y="51" font-size="12" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">XOR</text>
        <line x1="254" y1="47" x2="360" y2="47" stroke="${sum ? cOn : cOff}" stroke-width="3.5"/>
        <text x="368" y="51" font-size="13" font-weight="bold" font-family="monospace" fill="${sum ? cOn : 'currentColor'}">S = ${sum}</text>

        <rect x="170" y="94" width="84" height="42" rx="8" fill="var(--surface)" stroke="var(--primary)" stroke-width="2.2"/>
        <text x="212" y="119" font-size="12" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">AND</text>
        <line x1="254" y1="115" x2="360" y2="115" stroke="${cout ? cOn : cOff}" stroke-width="3.5"/>
        <text x="368" y="119" font-size="13" font-weight="bold" font-family="monospace" fill="${cout ? cOn : 'currentColor'}">Cout = ${cout}</text>
      `;
    } else {
      svg.setAttribute('viewBox', '0 0 560 190');
      svg.setAttribute('height', '190');
      svg.innerHTML = `
        <!-- Entradas -->
        <text x="10" y="42" font-size="11" font-family="monospace" fill="currentColor">A=${a}</text>
        <line x1="44" y1="38" x2="100" y2="38" stroke="${a ? cOn : cOff}" stroke-width="2.8"/>
        <text x="10" y="72" font-size="11" font-family="monospace" fill="currentColor">B=${b}</text>
        <line x1="44" y1="68" x2="100" y2="68" stroke="${b ? cOn : cOff}" stroke-width="2.8"/>

        <!-- Meio-Somador 1 -->
        <rect x="100" y="24" width="108" height="62" rx="8" fill="var(--surface)" stroke="var(--primary)" stroke-width="2.2"/>
        <text x="154" y="47" font-size="11" font-weight="bold" text-anchor="middle" font-family="monospace" fill="var(--primary)">Half Adder 1</text>
        <text x="154" y="68" font-size="10" text-anchor="middle" font-family="monospace" fill="currentColor">P=${p} · G=${g}</text>

        <!-- P para HA2 -->
        <line x1="208" y1="42" x2="275" y2="42" stroke="${p ? cOn : cOff}" stroke-width="3"/>
        <text x="242" y="34" font-size="10" text-anchor="middle" font-family="monospace" fill="currentColor">P=${p}</text>

        <!-- Cin para HA2 -->
        <text x="10" y="122" font-size="11" font-family="monospace" fill="currentColor">Cin=${cin}</text>
        <line x1="56" y1="118" x2="245" y2="118" stroke="${cin ? cOn : cOff}" stroke-width="2.8"/>
        <line x1="245" y1="118" x2="245" y2="70" stroke="${cin ? cOn : cOff}" stroke-width="2.8"/>
        <line x1="245" y1="70" x2="275" y2="70" stroke="${cin ? cOn : cOff}" stroke-width="2.8"/>

        <!-- Meio-Somador 2 -->
        <rect x="275" y="24" width="108" height="62" rx="8" fill="var(--surface)" stroke="var(--primary)" stroke-width="2.2"/>
        <text x="329" y="47" font-size="11" font-weight="bold" text-anchor="middle" font-family="monospace" fill="var(--primary)">Half Adder 2</text>
        <text x="329" y="68" font-size="10" text-anchor="middle" font-family="monospace" fill="currentColor">S=${sum} · P·C=${pc}</text>

        <!-- Saida S -->
        <line x1="383" y1="42" x2="480" y2="42" stroke="${sum ? cOn : cOff}" stroke-width="3.5"/>
        <text x="488" y="46" font-size="13" font-weight="bold" font-family="monospace" fill="${sum ? cOn : 'currentColor'}">S = ${sum}</text>

        <!-- G e P*Cin para OR -->
        <line x1="208" y1="74" x2="225" y2="74" stroke="${g ? cOn : cOff}" stroke-width="2.8"/>
        <line x1="225" y1="74" x2="225" y2="156" stroke="${g ? cOn : cOff}" stroke-width="2.8"/>
        <line x1="225" y1="156" x2="405" y2="156" stroke="${g ? cOn : cOff}" stroke-width="2.8"/>
        <text x="315" y="170" font-size="10" text-anchor="middle" font-family="monospace" fill="currentColor">G = A·B = ${g}</text>

        <line x1="383" y1="74" x2="395" y2="74" stroke="${pc ? cOn : cOff}" stroke-width="2.8"/>
        <line x1="395" y1="74" x2="395" y2="132" stroke="${pc ? cOn : cOff}" stroke-width="2.8"/>
        <line x1="395" y1="132" x2="405" y2="132" stroke="${pc ? cOn : cOff}" stroke-width="2.8"/>

        <!-- Porta OR -->
        <rect x="405" y="122" width="60" height="44" rx="12" fill="var(--surface)" stroke="currentColor" stroke-width="2.2"/>
        <text x="435" y="148" font-size="12" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">OR</text>

        <line x1="465" y1="144" x2="490" y2="144" stroke="${cout ? cOn : cOff}" stroke-width="3.5"/>
        <text x="495" y="148" font-size="12" font-weight="bold" font-family="monospace" fill="${cout ? cOn : 'currentColor'}">Cout=${cout}</text>
      `;
    }

    // Truth table
    const tbody = document.getElementById('lab51-tt');
    const combos = mode === 'HA'
      ? [[0,0,0],[0,1,0],[1,0,0],[1,1,0]]
      : [[0,0,0],[0,0,1],[0,1,0],[0,1,1],[1,0,0],[1,0,1],[1,1,0],[1,1,1]];

    tbody.innerHTML = combos.map(([x, y, z]) => {
      const s = mode === 'HA' ? (x ^ y) : (x ^ y ^ z);
      const c = mode === 'HA' ? (x & y) : ((x & y) | (z & (x ^ y)));
      const act = (x === a && y === b && (mode === 'HA' || z === cin));
      return `<tr style="${act ? 'background:var(--primary-soft);font-weight:700' : ''}">
        <td><code>${x}</code></td><td><code>${y}</code></td><td><code>${mode === 'HA' ? '-' : z}</code></td>
        <td><code>${s}</code></td><td><code>${c}</code></td>
      </tr>`;
    }).join('');
  }
  render();
}

// =========================================================================
// LAB 5.2: Corrida de Hardware (Ripple-Carry vs Carry Lookahead 4 bits)
// =========================================================================
function initLab52_RcaVsCla() {
  let a = 15, b = 1; // Worst case: 1111 + 0001
  let timer = null;
  let stepNs = 8; // show final by default

  function compute() {
    const G = [], P = [], C = [0], S = [];
    for (let i = 0; i < 4; i++) {
      const ai = (a >> i) & 1;
      const bi = (b >> i) & 1;
      G.push(ai & bi);
      P.push(ai ^ bi);
      S.push(ai ^ bi ^ C[i]);
      C.push(G[i] | (P[i] & C[i]));
    }
    return { G, P, C, S };
  }

  function render() {
    const { G, P, C, S } = compute();
    document.getElementById('lab52-a-lbl').textContent = `${a.toString(2).padStart(4,'0')} (${a})`;
    document.getElementById('lab52-b-lbl').textContent = `${b.toString(2).padStart(4,'0')} (${b})`;
    document.getElementById('lab52-ns').textContent = `${stepNs} ns`;

    // Ripple-Carry: bit i stabilizes at (i+1)*2 ns
    const rcaEl = document.getElementById('lab52-rca');
    let rcaHtml = '';
    for (let i = 3; i >= 0; i--) {
      const readyAt = (i + 1) * 2;
      const isDone = stepNs >= readyAt;
      const isWave = stepNs === readyAt;
      rcaHtml += `<div class="fa-box ${isWave ? 'active-wave' : (isDone ? 'done' : '')}">
        <strong>FA ${i}</strong><br>
        ${isDone ? `S${i}=${S[i]} · C${i+1}=${C[i+1]}` : 'Aguardando...'}<br>
        <small>${readyAt} ns</small>
      </div>`;
    }
    rcaEl.innerHTML = rcaHtml;

    // CLA: G/P at 1ns, all C1..C4 simultaneously at 3ns, all S at 4ns
    const claEl = document.getElementById('lab52-cla');
    const gpReady = stepNs >= 1;
    const cReady = stepNs >= 3;
    const sReady = stepNs >= 4;
    let claHtml = '';
    for (let i = 3; i >= 0; i--) {
      claHtml += `<div class="fa-box ${sReady ? 'done' : (cReady ? 'active-wave' : '')}">
        <strong>Bit ${i}</strong><br>
        ${gpReady ? `G=${G[i]} P=${P[i]}` : '...'}<br>
        ${sReady ? `<strong>S${i}=${S[i]}</strong> (C${i+1}=${C[i+1]})` : (cReady ? `C${i+1}=${C[i+1]}!` : 'Calculando')}
      </div>`;
    }
    claEl.innerHTML = claHtml;
    document.getElementById('lab52-status').innerHTML =
      `<strong>CLA pronto em 4 ns</strong> (todos os Carries em paralelo!) · <strong>Ripple-Carry pronto em 8 ns</strong> (efeito dominó).`;
  }

  window.lab52RunRace = () => {
    if (timer) clearInterval(timer);
    stepNs = 0;
    render();
    timer = setInterval(() => { if(document.hidden) return;
      stepNs++;
      render();
      if (stepNs >= 8) { clearInterval(timer); timer = null; }
    }, 520);
  };

  window.lab52PresetWorst = () => {
    a = 15; b = 1;
    document.getElementById('lab52-a').value = 15;
    document.getElementById('lab52-b').value = 1;
    window.lab52RunRace();
  };

  document.getElementById('lab52-a').addEventListener('input', (e) => { a = parseInt(e.target.value, 10); stepNs = 8; render(); });
  document.getElementById('lab52-b').addEventListener('input', (e) => { b = parseInt(e.target.value, 10); stepNs = 8; render(); });
  render();
}

// =========================================================================
// LAB 5.3: Somador/Subtrator Unificado de 4 Bits (Raio-X Fio a Fio)
// =========================================================================
function initLab53_AddSub4() {
  let aBits = [0, 1, 0, 1]; // +5
  let bBits = [0, 1, 1, 1]; // +7
  let sub = 1;

  window.lab53ToggleA = (i) => { aBits[i] = aBits[i] ? 0 : 1; render(); };
  window.lab53ToggleB = (i) => { bBits[i] = bBits[i] ? 0 : 1; render(); };
  window.lab53ToggleSub = () => { sub = sub ? 0 : 1; render(); };

  function render() {
    const cA = document.getElementById('lab53-a');
    const cB = document.getElementById('lab53-b');
    if (!cA) return;
    const weights = ['-8', '+4', '+2', '+1'];
    cA.innerHTML = aBits.map((v, i) => `<button class="bit-btn ${v ? 'on' : ''}" onclick="lab53ToggleA(${i})">${v}<span class="weight">${weights[i]}</span></button>`).join('');
    cB.innerHTML = bBits.map((v, i) => `<button class="bit-btn ${v ? 'on' : ''}" onclick="lab53ToggleB(${i})">${v}<span class="weight">${weights[i]}</span></button>`).join('');

    const subBtn = document.getElementById('lab53-sub');
    subBtn.textContent = sub ? 'SUB = 1 (Subtrair: A + ~B + 1)' : 'SUB = 0 (Somar: A + B + 0)';
    subBtn.className = 'btn btn-sm ' + (sub ? 'btn-primary' : '');

    // Compute bit 0..3 (LSB is index 3 in array)
    let cin = sub;
    const rows = [];
    const resBits = [0, 0, 0, 0];
    let c3 = 0, c4 = 0;

    for (let bit = 0; bit < 4; bit++) {
      const idx = 3 - bit;
      const ai = aBits[idx];
      const bi = bBits[idx];
      const bx = bi ^ sub;
      const sum = ai + bx + cin;
      const si = sum & 1;
      const cout = sum >= 2 ? 1 : 0;
      resBits[idx] = si;
      if (bit === 3) { c3 = cin; c4 = cout; }
      rows.push({ bit, ai, bi, bx, cin, si, cout });
      cin = cout;
    }

    const tbody = document.getElementById('lab53-table');
    tbody.innerHTML = rows.map(r => `<tr style="${r.bit === 3 ? 'background:var(--primary-soft)' : ''}">
      <td><strong>Bit ${r.bit}${r.bit === 3 ? ' (MSB)' : ''}</strong></td>
      <td><code>${r.ai}</code></td>
      <td><code>${r.bi}</code></td>
      <td><code>${r.bx}</code></td>
      <td><code>${r.cin}</code></td>
      <td><strong><code>${r.si}</code></strong></td>
      <td><code>${r.cout}</code></td>
    </tr>`).join('');

    const toSigned = (arr) => { const u = parseInt(arr.join(''), 2); return u >= 8 ? u - 16 : u; };
    const sa = toSigned(aBits), sb = toSigned(bBits), sr = toSigned(resBits);
    const ovf = c3 ^ c4;

    document.getElementById('lab53-res').textContent = `${resBits.join('')}₂ (${sr >= 0 ? '+' : ''}${sr})  [Esperado: ${sub ? sa - sb : sa + sb}]`;
    document.getElementById('lab53-cout').innerHTML = c4
      ? `<span class="led on-warn"><span class="led-dot"></span>Carry-out (C4) = 1</span>`
      : `<span class="led"><span class="led-dot"></span>Carry-out (C4) = 0</span>`;
    document.getElementById('lab53-ovf').innerHTML = ovf
      ? `<span class="led on-err"><span class="led-dot"></span>OVERFLOW! V = C3(${c3}) ⊕ C4(${c4}) = 1</span>`
      : `<span class="led on-ok"><span class="led-dot"></span>Sem Overflow: V = C3(${c3}) ⊕ C4(${c4}) = 0</span>`;
  }
  render();
}

// =========================================================================
// LAB 5.4: Interior da Capsula - Fatia ULA de 1 Bit (Bit-Slice)
// =========================================================================
function initLab54_AluSlice() {
  let ai = 1, bi = 0, cin = 0, less = 0, op = 'ADD';

  window.lab54Toggle = (w) => {
    if (w === 'A') ai = ai ? 0 : 1;
    if (w === 'B') bi = bi ? 0 : 1;
    if (w === 'C') cin = cin ? 0 : 1;
    if (w === 'L') less = less ? 0 : 1;
    render();
  };
  window.lab54SetOp = (o) => { op = o; render(); };

  function render() {
    const setBtn = (id, v, lbl) => {
      const el = document.getElementById(id);
      if (!el) return;
      el.innerHTML = `${v}<span class="weight">${lbl}</span>`;
      el.className = 'bit-btn' + (v ? ' on' : '');
    };
    setBtn('lab54-a', ai, 'Ai');
    setBtn('lab54-b', bi, 'Bi');
    setBtn('lab54-c', cin, 'Cin');
    setBtn('lab54-l', less, 'Less');

    const bInv = (op === 'SUB' || op === 'SLT') ? 1 : 0;
    const bx = bi ^ bInv;
    const rAnd = ai & bi;
    const rOr  = ai | bi;
    const rXor = ai ^ bi;
    const faSum = ai ^ bx ^ cin;
    const faCout = (ai & bx) | (cin & (ai ^ bx));

    let out = faSum;
    if (op === 'AND') out = rAnd;
    if (op === 'OR')  out = rOr;
    if (op === 'XOR') out = rXor;
    if (op === 'SLT') out = less;

    const cOn = '#2563eb', cOff = '#94a3b8', cHi = '#16a34a';
    const isSel = (name) => (op === name || (name === 'FA' && (op === 'ADD' || op === 'SUB')));

    const svg = document.getElementById('lab54-svg');
    svg.innerHTML = `
      <!-- Especialistas trabalhando em paralelo -->
      <rect x="130" y="16" width="120" height="32" rx="6" fill="var(--surface)" stroke="${isSel('AND') ? cHi : 'var(--border)'}" stroke-width="${isSel('AND') ? 3 : 1.8}"/>
      <text x="190" y="36" font-size="11" text-anchor="middle" font-family="monospace" fill="currentColor">AND = ${rAnd}</text>
      <line x1="250" y1="32" x2="340" y2="50" stroke="${isSel('AND') ? (rAnd ? cOn : cHi) : cOff}" stroke-width="${isSel('AND') ? 3.5 : 1.5}"/>

      <rect x="130" y="56" width="120" height="32" rx="6" fill="var(--surface)" stroke="${isSel('OR') ? cHi : 'var(--border)'}" stroke-width="${isSel('OR') ? 3 : 1.8}"/>
      <text x="190" y="76" font-size="11" text-anchor="middle" font-family="monospace" fill="currentColor">OR  = ${rOr}</text>
      <line x1="250" y1="72" x2="340" y2="75" stroke="${isSel('OR') ? (rOr ? cOn : cHi) : cOff}" stroke-width="${isSel('OR') ? 3.5 : 1.5}"/>

      <rect x="130" y="96" width="120" height="32" rx="6" fill="var(--surface)" stroke="${isSel('XOR') ? cHi : 'var(--border)'}" stroke-width="${isSel('XOR') ? 3 : 1.8}"/>
      <text x="190" y="116" font-size="11" text-anchor="middle" font-family="monospace" fill="currentColor">XOR = ${rXor}</text>
      <line x1="250" y1="112" x2="340" y2="105" stroke="${isSel('XOR') ? (rXor ? cOn : cHi) : cOff}" stroke-width="${isSel('XOR') ? 3.5 : 1.5}"/>

      <rect x="130" y="136" width="120" height="44" rx="6" fill="var(--surface)" stroke="${isSel('FA') ? cHi : 'var(--border)'}" stroke-width="${isSel('FA') ? 3 : 1.8}"/>
      <text x="190" y="154" font-size="10" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">FA (B_inv=${bInv})</text>
      <text x="190" y="170" font-size="10" text-anchor="middle" font-family="monospace" fill="currentColor">S=${faSum} · Cout=${faCout}</text>
      <line x1="250" y1="154" x2="340" y2="138" stroke="${isSel('FA') ? (faSum ? cOn : cHi) : cOff}" stroke-width="${isSel('FA') ? 3.5 : 1.5}"/>

      <rect x="130" y="188" width="120" height="28" rx="6" fill="var(--surface)" stroke="${isSel('SLT') ? cHi : 'var(--border)'}" stroke-width="${isSel('SLT') ? 3 : 1.8}"/>
      <text x="190" y="206" font-size="11" text-anchor="middle" font-family="monospace" fill="currentColor">Less_i = ${less}</text>
      <line x1="250" y1="202" x2="340" y2="165" stroke="${isSel('SLT') ? (less ? cOn : cHi) : cOff}" stroke-width="${isSel('SLT') ? 3.5 : 1.5}"/>

      <!-- Entradas esquerda -->
      <text x="14" y="95" font-size="11" font-family="monospace" fill="currentColor">Ai=${ai}</text>
      <text x="14" y="115" font-size="11" font-family="monospace" fill="currentColor">Bi=${bi}</text>
      <text x="14" y="135" font-size="11" font-family="monospace" fill="currentColor">Cin=${cin}</text>
      <line x1="70" y1="108" x2="130" y2="108" stroke="var(--primary)" stroke-width="2.5"/>

      <!-- MUX de Saida -->
      <polygon points="340,34 425,62 425,158 340,186" fill="var(--surface)" stroke="var(--primary)" stroke-width="2.5"/>
      <text x="382" y="106" font-size="12" font-weight="bold" text-anchor="middle" font-family="monospace" fill="var(--primary)">MUX</text>
      <text x="382" y="124" font-size="10" text-anchor="middle" font-family="monospace" fill="currentColor">${op}</text>

      <!-- Saida final Ri -->
      <line x1="425" y1="110" x2="485" y2="110" stroke="${out ? cOn : cOff}" stroke-width="4"/>
      <text x="492" y="114" font-size="14" font-weight="bold" font-family="monospace" fill="${out ? cOn : 'currentColor'}">Ri=${out}</text>
    `;
  }
  render();
}

// =========================================================================
// LAB 5.5: ULA de 32 Bits do RV32I (Zoom In / Zoom Out na Capsula)
// =========================================================================
function initLab55_Alu32() {
  let zoomed = false;

  window.lab55ToggleZoom = () => {
    zoomed = !zoomed;
    document.getElementById('lab55-closed').style.display = zoomed ? 'none' : 'block';
    document.getElementById('lab55-open').style.display = zoomed ? 'block' : 'none';
    document.getElementById('lab55-zoom-btn').textContent = zoomed
      ? 'Fechar Cápsula (Símbolo ULA 32-bit)'
      : 'Abrir Cápsula (Zoom In: Fatias + Árvore Zero)';
  };

  window.lab55Update = () => {
    const a = (parseInt(document.getElementById('lab55-a').value, 10) || 0) | 0;
    const b = (parseInt(document.getElementById('lab55-b').value, 10) || 0) | 0;
    const op = document.getElementById('lab55-op').value;

    const ua = a >>> 0, ub = b >>> 0;
    let res = 0, carry = 0, ovf = 0;

    if (op === 'ADD') {
      res = (a + b) | 0;
      carry = (ua + ub) > 0xFFFFFFFF ? 1 : 0;
      ovf = (((a >= 0 && b >= 0 && res < 0) || (a < 0 && b < 0 && res >= 0)) ? 1 : 0);
    } else if (op === 'SUB' || op === 'SLT') {
      const diff = (a - b) | 0;
      carry = ua >= ub ? 1 : 0; // A + (~B) + 1 >= 2^32 iff ua >= ub
      ovf = (((a >= 0 && b < 0 && diff < 0) || (a < 0 && b >= 0 && diff >= 0)) ? 1 : 0);
      if (op === 'SUB') {
        res = diff;
      } else {
        const signDiff = (diff < 0) ? 1 : 0;
        res = (signDiff ^ ovf) ? 1 : 0;
      }
    } else if (op === 'AND') {
      res = a & b;
    } else if (op === 'OR') {
      res = a | b;
    } else if (op === 'XOR') {
      res = a ^ b;
    }

    const ures = res >>> 0;
    const zero = res === 0 ? 1 : 0;
    const neg = res < 0 ? 1 : 0;
    const bin32 = ures.toString(2).padStart(32, '0');
    const groupedBin = bin32.match(/.{1,4}/g).join(' ');

    document.getElementById('lab55-dec').textContent = res.toString(10);
    document.getElementById('lab55-hex').textContent = '0x' + ures.toString(16).toUpperCase().padStart(8, '0');
    document.getElementById('lab55-bin').textContent = groupedBin;

    document.getElementById('lab55-flags').innerHTML = `
      <span class="led ${zero ? 'on-ok' : ''}"><span class="led-dot"></span>Zero (Z) = ${zero}</span>
      <span class="led ${neg ? 'on-warn' : ''}"><span class="led-dot"></span>Negative (N) = ${neg}</span>
      <span class="led ${carry ? 'on-warn' : ''}"><span class="led-dot"></span>Carry (C) = ${carry}</span>
      <span class="led ${ovf ? 'on-err' : ''}"><span class="led-dot"></span>Overflow (V) = ${ovf}</span>
    `;

    const beqText = (op === 'SUB')
      ? (zero ? 'BEQ desvia (A == B)!' : 'BEQ não desvia (A ≠ B)')
      : 'Selecione SUB para testar desvios BEQ / BLT';
    const bltText = (op === 'SUB')
      ? ((neg ^ ovf) ? 'BLT desvia (A < B)!' : 'BLT não desvia (A ≥ B)')
      : '';
    document.getElementById('lab55-branch').textContent = beqText + (bltText ? '  ·  ' + bltText : '');

    // Zoom-in summary
    document.getElementById('lab55-zoom-info').textContent =
      `Fatia 31 (MSB): A31=${(ua>>>31)&1}, B31=${(ub>>>31)&1} → R31=${(ures>>>31)&1}, V=${ovf}, Set da subtração=${(((a-b)|0)<0?1:0) ^ ovf} ──(realimenta Less_0 da Fatia 0)──►
` +
      `Fatias 30..1:   30 cápsulas idênticas em cascata (Less_i = 0)
` +
      `Fatia 0 (LSB):  A0=${ua&1}, B0=${ub&1}, Cin0=${(op==='SUB'||op==='SLT')?1:0} → R0=${ures&1}
` +
      `Árvore OR (5 níveis → NOR final): OR_total = ${zero ? 0 : 1} → Flag Zero (Z) = ${zero}`;
  };

  window.lab55Update();
}

// =========================================================================
// LAB 5.6: Barrel Shifter de 4 Bits (SLL, SRL, SRA em 2 Estagios de MUX)
// =========================================================================
function initLab56_BarrelShifter() {
  let bits = [1, 0, 1, 0]; // -6 em Compl. de 2
  let mode = 'SRA';
  let shamt = 1;

  window.lab56ToggleBit = (i) => { bits[i] = bits[i] ? 0 : 1; render(); };
  window.lab56SetMode = (m) => {
    mode = m;
    ['SLL', 'SRL', 'SRA'].forEach(k => {
      const el = document.getElementById(`lab56-m-${k}`);
      if (el) el.classList.toggle('active', k === m);
    });
    render();
  };
  window.lab56SetShamt = (s) => { shamt = parseInt(s, 10); render(); };

  function shiftBy(arr, k, m, origSign) {
    if (k === 0) return arr.map(v => ({ v, rep: false }));
    const out = [];
    for (let i = 0; i < 4; i++) {
      if (m === 'SLL') {
        const src = i + k;
        out.push(src < 4 ? { v: arr[src], rep: false } : { v: 0, rep: false });
      } else {
        const src = i - k;
        if (src >= 0) out.push({ v: arr[src], rep: false });
        else out.push({ v: m === 'SRA' ? origSign : 0, rep: m === 'SRA' && origSign === 1 });
      }
    }
    return out;
  }

  function render() {
    const inCont = document.getElementById('lab56-in');
    if (!inCont) return;
    const labels = ['A3 (Sinal)', 'A2', 'A1', 'A0'];
    inCont.innerHTML = bits.map((b, i) =>
      `<button class="bit-btn ${b ? 'on' : ''}" onclick="lab56ToggleBit(${i})">${b}<span class="weight">${labels[i].split(' ')[0]}</span></button>`
    ).join('');

    const s0 = shamt & 1;      // Stage 0: shift by 1
    const s1 = (shamt >> 1) & 1; // Stage 1: shift by 2
    const origSign = bits[0];

    const afterSt0 = shiftBy(bits, s0 ? 1 : 0, mode, origSign);
    const afterSt1 = shiftBy(afterSt0.map(x => x.v), s1 ? 2 : 0, mode, origSign);
    // Preserve red highlight on replicated sign bits across both stages
    const finalItems = shiftBy(bits, shamt, mode, origSign);

    const renderLeds = (items) => items.map((it, i) =>
      `<div class="onehot-led ${it.rep ? 'sign-rep' : (it.v ? 'active' : '')}">B${3 - i}<br>${it.v}</div>`
    ).join('');

    document.getElementById('lab56-st0').className = 'shifter-stage ' + (s0 ? 'stage-active' : '');
    document.getElementById('lab56-st1').className = 'shifter-stage ' + (s1 ? 'stage-active' : '');
    document.getElementById('lab56-st0-lbl').textContent = s0 ? 'Estágio 0 (shamt[0] = 1 → Deslocou 1 bit)' : 'Estágio 0 (shamt[0] = 0 → Passou intacto)';
    document.getElementById('lab56-st1-lbl').textContent = s1 ? 'Estágio 1 (shamt[1] = 1 → Deslocou 2 bits)' : 'Estágio 1 (shamt[1] = 0 → Passou intacto)';

    document.getElementById('lab56-st0-out').innerHTML = renderLeds(afterSt0);
    document.getElementById('lab56-st1-out').innerHTML = renderLeds(finalItems);

    const toSigned = (arr) => { const u = parseInt(arr.join(''), 2); return u >= 8 ? u - 16 : u; };
    const inS = toSigned(bits), outS = toSigned(finalItems.map(x => x.v));
    const inU = parseInt(bits.join(''), 2), outU = parseInt(finalItems.map(x => x.v).join(''), 2);
    document.getElementById('lab56-interp').textContent =
      `Entrada: ${bits.join('')}₂ (Sem sinal: ${inU} | Compl.2: ${inS})  →  Saída (${mode} ${shamt}): ${finalItems.map(x=>x.v).join('')}₂ (Sem sinal: ${outU} | Compl.2: ${outS})`;
  }
  render();
}
