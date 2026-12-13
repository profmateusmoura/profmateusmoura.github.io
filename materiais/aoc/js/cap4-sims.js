/* Laboratorio Interativo Completo - Capitulo 4 (6 Simulacoes) */

document.addEventListener('DOMContentLoaded', () => {
  initLab41_MuxGates();
  initLab42_LutFpga();
  initLab43_MuxDemuxChannel();
  initLab44_Decoders();
  initLab45_PriorityEncoder();
  initLab46_BusMux4();
});

// =========================================================================
// LAB 4.1: Chave Ferroviaria Digital (MUX 2:1 e 4:1 Porta por Porta)
// =========================================================================
function initLab41_MuxGates() {
  let mode = '2:1';
  let d = [1, 0, 1, 0];
  let s1 = 0, s0 = 0;

  window.lab41SetMode = (m) => {
    mode = m;
    document.getElementById('lab41-m-21').classList.toggle('active', m === '2:1');
    document.getElementById('lab41-m-41').classList.toggle('active', m === '4:1');
    render();
  };
  window.lab41ToggleD = (i) => { d[i] = d[i] ? 0 : 1; render(); };
  window.lab41ToggleS = (which) => {
    if (which === 1) s1 = s1 ? 0 : 1;
    else s0 = s0 ? 0 : 1;
    render();
  };

  function render() {
    const svg = document.getElementById('lab41-svg');
    if (!svg) return;

    const dCount = mode === '2:1' ? 2 : 4;
    const dCont = document.getElementById('lab41-d-btns');
    dCont.innerHTML = '';
    for (let i = 0; i < dCount; i++) {
      dCont.innerHTML += `<button class="bit-btn ${d[i] ? 'on' : ''}" onclick="lab41ToggleD(${i})">${d[i]}<span class="weight">D${i}</span></button>`;
    }

    const sCont = document.getElementById('lab41-s-btns');
    sCont.innerHTML = '';
    if (mode === '4:1') {
      sCont.innerHTML += `<button class="bit-btn ${s1 ? 'on' : ''}" onclick="lab41ToggleS(1)">${s1}<span class="weight">S1</span></button>`;
    }
    sCont.innerHTML += `<button class="bit-btn ${s0 ? 'on' : ''}" onclick="lab41ToggleS(0)">${s0}<span class="weight">S0</span></button>`;

    const selIdx = mode === '2:1' ? s0 : (s1 * 2 + s0);
    const outY = d[selIdx];

    document.getElementById('lab41-out').innerHTML = `Canal Ativo: <code>D${selIdx}</code> → Saída <strong>Y = ${outY}</strong>`;

    const cOn = '#2563eb', cOff = '#94a3b8', cHi = '#16a34a';

    if (mode === '2:1') {
      const notS = s0 ? 0 : 1;
      const and0 = notS & d[0];
      const and1 = s0 & d[1];
      svg.setAttribute('viewBox', '0 0 520 200');
      svg.setAttribute('height', '200');
      svg.innerHTML = `
        <!-- Entradas D0, D1 -->
        <text x="14" y="49" font-size="12" font-family="monospace" fill="currentColor">D0=${d[0]}</text>
        <line x1="60" y1="45" x2="180" y2="45" stroke="${d[0] ? cOn : cOff}" stroke-width="${selIdx === 0 ? 4 : 2.5}"/>

        <text x="14" y="139" font-size="12" font-family="monospace" fill="currentColor">D1=${d[1]}</text>
        <line x1="60" y1="135" x2="180" y2="135" stroke="${d[1] ? cOn : cOff}" stroke-width="${selIdx === 1 ? 4 : 2.5}"/>

        <!-- Seletor S0 e NOT -->
        <text x="14" y="182" font-size="12" font-family="monospace" fill="currentColor">S0=${s0}</text>
        <line x1="60" y1="178" x2="155" y2="178" stroke="${s0 ? cOn : cOff}" stroke-width="2.5"/>
        <line x1="155" y1="178" x2="155" y2="152" stroke="${s0 ? cOn : cOff}" stroke-width="2.5"/>
        <line x1="155" y1="152" x2="180" y2="152" stroke="${s0 ? cOn : cOff}" stroke-width="2.5"/>

        <!-- Ramo para NOT -->
        <line x1="95" y1="178" x2="95" y2="95" stroke="${s0 ? cOn : cOff}" stroke-width="2.5"/>
        <polygon points="84,95 106,95 95,76" fill="var(--surface)" stroke="currentColor" stroke-width="2"/>
        <circle cx="95" cy="72" r="3.5" fill="var(--surface)" stroke="currentColor" stroke-width="2"/>
        <line x1="95" y1="68" x2="95" y2="62" stroke="${notS ? cOn : cOff}" stroke-width="2.5"/>
        <line x1="95" y1="62" x2="180" y2="62" stroke="${notS ? cOn : cOff}" stroke-width="2.5"/>
        <text x="108" y="88" font-size="10" font-family="monospace" fill="currentColor">~S0=${notS}</text>

        <!-- AND 0 -->
        <rect x="180" y="34" width="66" height="38" rx="6" fill="var(--surface)" stroke="${selIdx === 0 ? cHi : 'currentColor'}" stroke-width="2.2"/>
        <text x="213" y="57" font-size="11" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">AND 0</text>
        <line x1="246" y1="53" x2="310" y2="53" stroke="${and0 ? cOn : cOff}" stroke-width="${selIdx === 0 ? 4 : 2.5}"/>
        <line x1="310" y1="53" x2="310" y2="85" stroke="${and0 ? cOn : cOff}" stroke-width="${selIdx === 0 ? 4 : 2.5}"/>
        <line x1="310" y1="85" x2="345" y2="85" stroke="${and0 ? cOn : cOff}" stroke-width="${selIdx === 0 ? 4 : 2.5}"/>

        <!-- AND 1 -->
        <rect x="180" y="124" width="66" height="38" rx="6" fill="var(--surface)" stroke="${selIdx === 1 ? cHi : 'currentColor'}" stroke-width="2.2"/>
        <text x="213" y="147" font-size="11" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">AND 1</text>
        <line x1="246" y1="143" x2="310" y2="143" stroke="${and1 ? cOn : cOff}" stroke-width="${selIdx === 1 ? 4 : 2.5}"/>
        <line x1="310" y1="143" x2="310" y2="112" stroke="${and1 ? cOn : cOff}" stroke-width="${selIdx === 1 ? 4 : 2.5}"/>
        <line x1="310" y1="112" x2="345" y2="112" stroke="${and1 ? cOn : cOff}" stroke-width="${selIdx === 1 ? 4 : 2.5}"/>

        <!-- OR final -->
        <rect x="345" y="74" width="64" height="48" rx="14" fill="var(--surface)" stroke="currentColor" stroke-width="2.2"/>
        <text x="377" y="102" font-size="12" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">OR</text>
        <line x1="409" y1="98" x2="465" y2="98" stroke="${outY ? cOn : cOff}" stroke-width="4"/>
        <text x="472" y="102" font-size="14" font-weight="bold" font-family="monospace" fill="${outY ? cOn : 'currentColor'}">Y=${outY}</text>
      `;
    } else {
      // MUX 4:1 trapezoid + internal illuminated rail
      svg.setAttribute('viewBox', '0 0 520 210');
      svg.setAttribute('height', '210');
      const ys = [40, 80, 120, 160];
      let html = `<polygon points="180,20 320,52 320,148 180,180" fill="var(--surface)" stroke="var(--primary)" stroke-width="2.5"/>`;
      html += `<text x="245" y="104" font-size="13" font-weight="bold" text-anchor="middle" font-family="monospace" fill="var(--primary)">MUX 4:1</text>`;

      ys.forEach((y, idx) => {
        const active = idx === selIdx;
        const col = active ? (d[idx] ? cOn : cHi) : (d[idx] ? '#60a5fa' : cOff);
        html += `<text x="20" y="${y + 4}" font-size="12" font-family="monospace" font-weight="${active ? 'bold' : 'normal'}" fill="currentColor">D${idx}=${d[idx]}</text>`;
        html += `<line x1="72" y1="${y}" x2="180" y2="${y}" stroke="${col}" stroke-width="${active ? 4 : 2}"/>`;
        if (active) {
          html += `<line x1="180" y1="${y}" x2="320" y2="100" stroke="${d[idx] ? cOn : cHi}" stroke-width="3.5" stroke-dasharray="6,3"/>`;
        }
      });

      // Selector lines bottom
      html += `<line x1="230" y1="169" x2="230" y2="195" stroke="${s1 ? cOn : cOff}" stroke-width="2.5"/>`;
      html += `<line x1="270" y1="159" x2="270" y2="195" stroke="${s0 ? cOn : cOff}" stroke-width="2.5"/>`;
      html += `<text x="215" y="207" font-size="11" font-family="monospace" fill="currentColor">S1=${s1}</text>`;
      html += `<text x="258" y="207" font-size="11" font-family="monospace" fill="currentColor">S0=${s0}</text>`;

      // Output Y
      html += `<line x1="320" y1="100" x2="430" y2="100" stroke="${outY ? cOn : cOff}" stroke-width="4"/>`;
      html += `<text x="440" y="105" font-size="15" font-weight="bold" font-family="monospace" fill="${outY ? cOn : 'currentColor'}">Y=${outY}</text>`;
      svg.innerHTML = html;
    }
  }
  render();
}

// =========================================================================
// LAB 4.2: MUX como Funcao Universal (Simulador de LUT / FPGA)
// =========================================================================
function initLab42_LutFpga() {
  let lut = [0, 1, 1, 0]; // XOR default
  let a = 0, b = 1;

  window.lab42Preset = (arr) => { lut = [...arr]; render(); };
  window.lab42ToggleLut = (i) => { lut[i] = lut[i] ? 0 : 1; render(); };
  window.lab42ToggleA = () => { a = a ? 0 : 1; render(); };
  window.lab42ToggleB = () => { b = b ? 0 : 1; render(); };

  function render() {
    const lutCont = document.getElementById('lab42-lut-btns');
    if (!lutCont) return;
    lutCont.innerHTML = lut.map((v, i) =>
      `<button class="bit-btn ${v ? 'on' : ''}" onclick="lab42ToggleLut(${i})">${v}<span class="weight">D${i}</span></button>`
    ).join('');

    const bA = document.getElementById('lab42-a');
    const bB = document.getElementById('lab42-b');
    bA.textContent = a; bA.className = 'bit-btn' + (a ? ' on' : '');
    bB.textContent = b; bB.className = 'bit-btn' + (b ? ' on' : '');

    const idx = a * 2 + b;
    const out = lut[idx];
    document.getElementById('lab42-out').textContent = `F(${a}, ${b}) = D${idx} = ${out}`;

    const tbody = document.getElementById('lab42-tt');
    tbody.innerHTML = [[0,0],[0,1],[1,0],[1,1]].map(([x, y], i) => {
      const act = i === idx;
      return `<tr style="${act ? 'background:var(--primary-soft);font-weight:700' : ''}"><td><code>${x}</code></td><td><code>${y}</code></td><td><code>D${i}</code></td><td><strong><code>${lut[i]}</code></strong></td></tr>`;
    }).join('');
  }
  render();
}

// =========================================================================
// LAB 4.3: Canal Compartilhado (Par MUX 4:1 + DEMUX 1:4)
// =========================================================================
function initLab43_MuxDemuxChannel() {
  let ch = [1, 0, 1, 1];
  let sel = 0;
  let scanTimer = null;

  window.lab43ToggleCh = (i) => { ch[i] = ch[i] ? 0 : 1; render(); };
  window.lab43SetSel = (s) => { sel = parseInt(s, 10); render(); };
  window.lab43ToggleScan = () => {
    const btn = document.getElementById('lab43-scan');
    if (scanTimer) {
      clearInterval(scanTimer); scanTimer = null; btn.textContent = 'Varredura TDM ▶';
    } else {
      btn.textContent = 'Pausar TDM ⏸';
      scanTimer = setInterval(() => { if(document.hidden) return;
        sel = (sel + 1) % 4;
        document.getElementById('lab43-sel').value = sel;
        render();
      }, 650);
    }
  };

  function render() {
    const inCont = document.getElementById('lab43-inputs');
    if (!inCont) return;
    inCont.innerHTML = ch.map((v, i) =>
      `<button class="bit-btn ${v ? 'on' : ''}" onclick="lab43ToggleCh(${i})">${v}<span class="weight">C${i}</span></button>`
    ).join('');

    const wireVal = ch[sel];
    const cOn = '#2563eb', cOff = '#94a3b8';
    const selBin = sel.toString(2).padStart(2, '0');

    const svg = document.getElementById('lab43-svg');
    svg.innerHTML = `
      <polygon points="30,20 120,45 120,105 30,130" fill="var(--surface)" stroke="var(--primary)" stroke-width="2.2"/>
      <text x="72" y="80" font-size="12" font-weight="bold" text-anchor="middle" font-family="monospace" fill="var(--primary)">MUX 4:1</text>

      <!-- Fio unico compartilhado -->
      <line x1="120" y1="75" x2="360" y2="75" stroke="${wireVal ? cOn : cOff}" stroke-width="5"/>
      <rect x="182" y="56" width="116" height="22" rx="6" fill="var(--surface)" stroke="${wireVal ? cOn : cOff}" stroke-width="1.5"/>
      <text x="240" y="71" font-size="11" font-weight="bold" text-anchor="middle" font-family="monospace" fill="${wireVal ? cOn : 'currentColor'}">FIO ÚNICO = ${wireVal}</text>

      <polygon points="360,45 450,20 450,130 360,105" fill="var(--surface)" stroke="var(--primary)" stroke-width="2.2"/>
      <text x="408" y="80" font-size="11" font-weight="bold" text-anchor="middle" font-family="monospace" fill="var(--primary)">DEMUX 1:4</text>

      <!-- Sincronia de seletores -->
      <line x1="75" y1="118" x2="75" y2="145" stroke="var(--warning)" stroke-width="2"/>
      <line x1="75" y1="145" x2="405" y2="145" stroke="var(--warning)" stroke-width="2" stroke-dasharray="5,3"/>
      <line x1="405" y1="145" x2="405" y2="118" stroke="var(--warning)" stroke-width="2"/>
      <text x="240" y="160" font-size="11" text-anchor="middle" font-family="monospace" fill="var(--warning)" font-weight="bold">Seletor Sincronizado S1S0 = ${selBin} (Canal ${sel})</text>
    `;

    const outCont = document.getElementById('lab43-outputs');
    outCont.innerHTML = [0, 1, 2, 3].map(i => {
      const lit = (i === sel && wireVal === 1);
      return `<div class="onehot-led ${lit ? 'active' : ''}">L${i}<br>${lit ? '1' : '0'}</div>`;
    }).join('');
  }
  render();
}

// =========================================================================
// LAB 4.4: Decodificador 3:8 com Enable & Expansao Hierarquica 4:16
// =========================================================================
function initLab44_Decoders() {
  let tab = '3:8';
  let en = 1;
  let bits = [0, 1, 0, 1]; // A3, A2, A1, A0

  window.lab44Tab = (t) => {
    tab = t;
    document.getElementById('lab44-t-38').classList.toggle('active', t === '3:8');
    document.getElementById('lab44-t-416').classList.toggle('active', t === '4:16');
    document.getElementById('lab44-p-38').style.display = t === '3:8' ? 'block' : 'none';
    document.getElementById('lab44-p-416').style.display = t === '4:16' ? 'block' : 'none';
    render();
  };
  window.lab44ToggleEn = () => { en = en ? 0 : 1; render(); };
  window.lab44ToggleBit = (i) => { bits[i] = bits[i] ? 0 : 1; render(); };

  function render() {
    const bEn = document.getElementById('lab44-en');
    if (!bEn) return;
    bEn.textContent = en; bEn.className = 'bit-btn' + (en ? ' on' : '');

    // 3:8 view uses A2, A1, A0 (bits[1..3])
    const val3 = bits[1] * 4 + bits[2] * 2 + bits[3];
    const in38 = document.getElementById('lab44-in-38');
    in38.innerHTML = [1, 2, 3].map(i =>
      `<button class="bit-btn ${bits[i] ? 'on' : ''}" onclick="lab44ToggleBit(${i})">${bits[i]}<span class="weight">A${3 - i}</span></button>`
    ).join('');

    const out38 = document.getElementById('lab44-out-38');
    out38.innerHTML = Array.from({ length: 8 }, (_, k) => {
      const act = en === 1 && k === val3;
      return `<div class="onehot-led ${act ? 'active' : ''}">Y${k}<br>${act ? '1' : '0'}</div>`;
    }).join('');

    // 4:16 tree view uses A3..A0 (bits[0..3])
    const in416 = document.getElementById('lab44-in-416');
    in416.innerHTML = [0, 1, 2, 3].map(i =>
      `<button class="bit-btn ${bits[i] ? 'on' : ''}" onclick="lab44ToggleBit(${i})">${bits[i]}<span class="weight">A${3 - i}</span></button>`
    ).join('');

    const dec0En = (bits[0] === 0);
    const dec1En = (bits[0] === 1);
    document.getElementById('lab44-blk0').className = 'dec-block ' + (dec0En ? 'enabled' : 'disabled');
    document.getElementById('lab44-blk1').className = 'dec-block ' + (dec1En ? 'enabled' : 'disabled');
    document.getElementById('lab44-blk0-en').textContent = dec0En ? 'Enable = ~A3 = 1 (ATIVO)' : 'Enable = ~A3 = 0 (DESLIGADO)';
    document.getElementById('lab44-blk1-en').textContent = dec1En ? 'Enable = A3 = 1 (ATIVO)' : 'Enable = A3 = 0 (DESLIGADO)';

    document.getElementById('lab44-out-blk0').innerHTML = Array.from({ length: 8 }, (_, k) => {
      const act = dec0En && k === val3;
      return `<div class="onehot-led ${act ? 'active' : ''}">Y${k}<br>${act ? '1' : '0'}</div>`;
    }).join('');
    document.getElementById('lab44-out-blk1').innerHTML = Array.from({ length: 8 }, (_, k) => {
      const act = dec1En && k === val3;
      return `<div class="onehot-led ${act ? 'active' : ''}">Y${k + 8}<br>${act ? '1' : '0'}</div>`;
    }).join('');
  }
  render();
}

// =========================================================================
// LAB 4.5: Codificador de Prioridade 8:3 (Simulador de Interrupcoes IRQ)
// =========================================================================
function initLab45_PriorityEncoder() {
  let irqs = [0, 0, 1, 0, 0, 1, 0, 0]; // IRQ2 and IRQ5 active -> IRQ5 wins

  window.lab45ToggleIrq = (i) => { irqs[i] = irqs[i] ? 0 : 1; render(); };
  window.lab45Clear = () => { irqs = Array(8).fill(0); render(); };

  function render() {
    const cont = document.getElementById('lab45-irqs');
    if (!cont) return;

    let winner = -1;
    for (let i = 7; i >= 0; i--) {
      if (irqs[i] === 1) { winner = i; break; }
    }

    cont.innerHTML = '';
    for (let i = 7; i >= 0; i--) {
      let cls = '';
      let sub = '0 (Livre)';
      if (irqs[i] === 1) {
        if (i === winner) { cls = 'active-win'; sub = 'VENCEDOR'; }
        else { cls = 'active-ign'; sub = 'Ignorado (X)'; }
      }
      cont.innerHTML += `<button class="irq-btn ${cls}" onclick="lab45ToggleIrq(${i})">IRQ${i}<small>${sub}</small></button>`;
    }

    const valid = winner !== -1 ? 1 : 0;
    const code = valid ? winner.toString(2).padStart(3, '0') : '000';
    document.getElementById('lab45-code').textContent = `${code} (${valid ? 'IRQ' + winner : 'Nenhum'})`;
    document.getElementById('lab45-valid').innerHTML = valid
      ? `<span class="led on-ok"><span class="led-dot"></span>Valid (V) = 1</span>`
      : `<span class="led"><span class="led-dot"></span>Valid (V) = 0 (Sem interrupção)</span>`;
  }
  render();
}

// =========================================================================
// LAB 4.6: Roteador de Barramento de 4 Bits (MUX 4:1 de 4 Bits)
// =========================================================================
function initLab46_BusMux4() {
  const sources = [
    { name: 'Fonte A (00)', bits: [1, 0, 1, 0] },
    { name: 'Fonte B (01)', bits: [1, 1, 0, 0] },
    { name: 'Fonte C (10)', bits: [0, 1, 1, 1] },
    { name: 'Constante Zero (11)', bits: [0, 0, 0, 0], fixed: true }
  ];
  let sel = 0;

  window.lab46ToggleBit = (srcIdx, bitIdx) => {
    if (sources[srcIdx].fixed) return;
    sources[srcIdx].bits[bitIdx] = sources[srcIdx].bits[bitIdx] ? 0 : 1;
    render();
  };
  window.lab46SetSel = (s) => { sel = parseInt(s, 10); render(); };

  function render() {
    const cont = document.getElementById('lab46-sources');
    if (!cont) return;

    cont.innerHTML = sources.map((src, sIdx) => {
      const val = parseInt(src.bits.join(''), 2);
      const btns = src.bits.map((b, bIdx) =>
        `<button class="bit-btn ${b ? 'on' : ''}" style="width:36px;height:38px;font-size:0.95rem" onclick="lab46ToggleBit(${sIdx}, ${bIdx})" ${src.fixed ? 'disabled' : ''}>${b}</button>`
      ).join('');
      return `<div class="bus-src-row ${sIdx === sel ? 'selected' : ''}">
        <div><strong>${src.name}</strong> <code style="margin-left:0.35rem">0x${val.toString(16).toUpperCase()}</code></div>
        <div class="bit-row" style="margin:0">${btns}</div>
      </div>`;
    }).join('');

    const outBits = sources[sel].bits;
    const outVal = parseInt(outBits.join(''), 2);
    const outCont = document.getElementById('lab46-bus-out');
    outCont.innerHTML = outBits.map((b, i) =>
      `<div class="onehot-led ${b ? 'active' : ''}">B${3 - i}<br>${b}</div>`
    ).join('');
    document.getElementById('lab46-bus-hex').textContent = `${outBits.join('')}₂ = ${outVal} (0x${outVal.toString(16).toUpperCase()})`;
  }
  render();
}
