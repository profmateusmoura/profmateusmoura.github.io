/* Laboratorio Interativo Completo - Capitulo 3 (6 Simulacoes) */

document.addEventListener('DOMContentLoaded', () => {
  initLab31_Generations();
  initLab32_FloatingPin();
  initLab33_BJTBench();
  initLab34_BJTvsCMOS();
  initLab35_CMOSGates();
  initLab36_Propagation();
});

// =========================================================================
// LAB 3.1: Museu Vivo das 3 Geracoes (Rele vs Valvula vs Transistor)
// =========================================================================
function initLab31_Generations() {
  let sig = 0;

  window.lab31Toggle = () => {
    sig = sig ? 0 : 1;
    render();
  };

  function render() {
    const btn = document.getElementById('lab31-btn');
    if (!btn) return;
    btn.textContent = sig ? 'Sinal de Controle: 1 (LIGADO)' : 'Sinal de Controle: 0 (DESLIGADO)';
    btn.className = 'btn btn-sm ' + (sig ? 'btn-primary' : '');

    const onC = '#2563eb', offC = '#94a3b8';

    // 1. Relay SVG
    document.getElementById('lab31-relay').innerHTML = `
      <rect x="20" y="65" width="46" height="30" rx="4" fill="${sig ? 'rgba(37,99,235,0.2)' : 'none'}" stroke="${sig ? onC : offC}" stroke-width="2.5"/>
      <text x="43" y="84" font-size="10" text-anchor="middle" fill="currentColor" font-family="monospace">Bobina</text>
      <line x1="90" y1="35" x2="155" y2="${sig ? 35 : 18}" stroke="${sig ? onC : offC}" stroke-width="3.5"/>
      <circle cx="90" cy="35" r="4" fill="currentColor"/><circle cx="155" cy="35" r="4" fill="currentColor"/>
      <line x1="20" y1="35" x2="90" y2="35" stroke="${onC}" stroke-width="2.5"/>
      <line x1="155" y1="35" x2="190" y2="35" stroke="${sig ? onC : offC}" stroke-width="2.5"/>
      <text x="105" y="112" font-size="10" text-anchor="middle" fill="currentColor" font-family="monospace">${sig ? 'Alavanca puxada (~5 ms)' : 'Mola aberta (0 mA)'}</text>
    `;

    // 2. Vacuum Tube (Triode) SVG
    const eFlow = sig
      ? `<circle cx="95" cy="70" r="3" fill="#38bdf8"/><circle cx="105" cy="52" r="3" fill="#38bdf8"/><circle cx="115" cy="36" r="3" fill="#38bdf8"/>`
      : `<text x="105" y="54" font-size="9" text-anchor="middle" fill="#dc2626" font-family="monospace">BLOQUEADO</text>`;
    document.getElementById('lab31-tube').innerHTML = `
      <rect x="55" y="14" width="100" height="82" rx="35" fill="rgba(245,158,11,0.08)" stroke="var(--border)" stroke-width="2"/>
      <line x1="75" y1="26" x2="135" y2="26" stroke="#ef4444" stroke-width="3.5"/>
      <text x="105" y="22" font-size="9" text-anchor="middle" fill="currentColor" font-family="monospace">Placa (+250V)</text>
      <line x1="72" y1="56" x2="138" y2="56" stroke="${sig ? '#16a34a' : '#dc2626'}" stroke-width="2" stroke-dasharray="6,4"/>
      <text x="26" y="59" font-size="9" fill="currentColor" font-family="monospace">Grade</text>
      <line x1="75" y1="84" x2="135" y2="84" stroke="#f59e0b" stroke-width="3.5"/>
      <text x="105" y="112" font-size="10" text-anchor="middle" fill="currentColor" font-family="monospace">${sig ? 'Grade 0V: Elétrons fluem (~1 µs)' : 'Grade -10V: Repulsão'}</text>
      ${eFlow}
    `;

    // 3. Solid-State Transistor SVG
    document.getElementById('lab31-trans').innerHTML = `
      <rect x="65" y="25" width="80" height="62" rx="6" fill="rgba(59,130,246,0.08)" stroke="var(--border)" stroke-width="2"/>
      <rect x="75" y="34" width="60" height="44" rx="4" fill="${sig ? 'rgba(37,99,235,0.35)' : 'rgba(148,163,184,0.12)'}" stroke="${sig ? onC : offC}" stroke-width="2"/>
      <line x1="25" y1="56" x2="75" y2="56" stroke="${sig ? onC : offC}" stroke-width="3"/>
      <text x="45" y="48" font-size="9" text-anchor="middle" fill="currentColor" font-family="monospace">Gate</text>
      <line x1="105" y1="10" x2="105" y2="34" stroke="${onC}" stroke-width="3"/>
      <line x1="105" y1="78" x2="105" y2="100" stroke="${sig ? onC : offC}" stroke-width="3"/>
      <text x="105" y="60" font-size="10" text-anchor="middle" font-weight="bold" fill="currentColor" font-family="monospace">${sig ? 'CANAL N' : 'ISOLADO'}</text>
      <text x="105" y="112" font-size="10" text-anchor="middle" fill="currentColor" font-family="monospace">${sig ? 'Silício conduz (~10 ps)' : 'Sem peças móveis'}</text>
    `;
  }
  render();
}

// =========================================================================
// LAB 3.2: Laboratorio do Fio Flutuante (Pull-Up / Pull-Down)
// =========================================================================
function initLab32_FloatingPin() {
  let mode = 'FLOAT';
  let pressed = false;
  let noiseTimer = null;

  window.lab32SetMode = (m) => {
    mode = m;
    ['FLOAT', 'PULLUP', 'PULLDOWN'].forEach(k => {
      const b = document.getElementById(`lab32-m-${k}`);
      if (b) b.classList.toggle('active', k === m);
    });
    render();
  };

  window.lab32TogglePress = () => {
    pressed = !pressed;
    render();
  };

  function updateReading() {
    const vEl = document.getElementById('lab32-volt');
    const stEl = document.getElementById('lab32-state');
    const iEl = document.getElementById('lab32-curr');
    if (!vEl) return;

    if (mode === 'FLOAT') {
      if (pressed) {
        vEl.textContent = '5.00 V';
        stEl.innerHTML = '<span class="badge-ok">1 Lógico (Botão fechado em +5V)</span>';
        iEl.textContent = '0.00 mA (entrada CMOS)';
      } else {
        const rv = (Math.random() * 4.5 + 0.2).toFixed(2);
        vEl.textContent = `${rv} V (oscilando!)`;
        stEl.innerHTML = '<span class="badge-err">FLUTUANTE / INSTÁVEL (Antena de ruído!)</span>';
        iEl.textContent = 'Indefinida';
      }
    } else if (mode === 'PULLUP') {
      if (pressed) {
        vEl.textContent = '0.00 V';
        stEl.innerHTML = '<span class="badge-ok">0 Lógico (Botão drena para GND)</span>';
        iEl.textContent = '5V / 10kΩ = 0.50 mA';
      } else {
        vEl.textContent = '5.00 V';
        stEl.innerHTML = '<span class="badge-ok">1 Lógico (Estável via Pull-Up 10kΩ)</span>';
        iEl.textContent = '0.00 mA';
      }
    } else {
      if (pressed) {
        vEl.textContent = '5.00 V';
        stEl.innerHTML = '<span class="badge-ok">1 Lógico (Botão liga em +5V)</span>';
        iEl.textContent = '5V / 10kΩ = 0.50 mA';
      } else {
        vEl.textContent = '0.00 V';
        stEl.innerHTML = '<span class="badge-ok">0 Lógico (Estável via Pull-Down 10kΩ)</span>';
        iEl.textContent = '0.00 mA';
      }
    }
  }

  function render() {
    const btn = document.getElementById('lab32-btn');
    if (btn) {
      btn.textContent = pressed ? 'Botão: PRESSIONADO (Fechado)' : 'Botão: SOLTO (Aberto)';
      btn.className = 'btn btn-sm ' + (pressed ? 'btn-primary' : '');
    }
    if (noiseTimer) { clearInterval(noiseTimer); noiseTimer = null; }
    updateReading();
    if (mode === 'FLOAT' && !pressed) {
      noiseTimer = setInterval(updateReading, 350);
    }
  }
  render();
}

// =========================================================================
// LAB 3.3: Bancada BJT (Corte, Regiao Ativa, Saturacao e Lei de Ohm)
// =========================================================================
function initLab33_BJTBench() {
  const sVin = document.getElementById('lab33-vin');
  const sRb = document.getElementById('lab33-rb');
  const sRc = document.getElementById('lab33-rc');
  if (!sVin) return;

  function render() {
    const vin = parseFloat(sVin.value);
    const rb = parseFloat(sRb.value) * 1000; // kOhm -> Ohm
    const rc = parseFloat(sRc.value) * 1000;
    const vcc = 5.0, vbe = 0.7, vcesat = 0.2, beta = 100;

    document.getElementById('lab33-vin-v').textContent = vin.toFixed(1) + ' V';
    document.getElementById('lab33-rb-v').textContent = (rb / 1000).toFixed(0) + ' kΩ';
    document.getElementById('lab33-rc-v').textContent = (rc / 1000).toFixed(1) + ' kΩ';

    let ib = 0, ic = 0, vout = 5.0, state = '';
    if (vin < vbe) {
      ib = 0; ic = 0; vout = vcc;
      state = '<span class="badge-ok">CORTE (Chave Aberta → Saída = 1)</span>';
    } else {
      ib = (vin - vbe) / rb;
      const icMax = (vcc - vcesat) / rc;
      if (ib * beta >= icMax) {
        ic = icMax;
        vout = vcesat;
        state = '<span class="badge-ok">SATURAÇÃO PLENA (Chave Fechada → Saída = 0)</span>';
      } else {
        ic = ib * beta;
        vout = vcc - ic * rc;
        state = '<span class="badge-err">REGIÃO ATIVA (Meio-termo perigoso p/ digital!)</span>';
      }
    }

    const pRc = ic * ic * rc * 1000; // mW
    document.getElementById('lab33-ib').textContent = (ib * 1000).toFixed(2) + ' mA';
    document.getElementById('lab33-ic').textContent = (ic * 1000).toFixed(2) + ' mA';
    document.getElementById('lab33-vout').textContent = vout.toFixed(2) + ' V';
    document.getElementById('lab33-pwr').textContent = pRc.toFixed(1) + ' mW';
    document.getElementById('lab33-state').innerHTML = state;
  }

  [sVin, sRb, sRc].forEach(el => el.addEventListener('input', render));
  render();
}

// =========================================================================
// LAB 3.4: Comparador BJT+Resistor vs Inversor CMOS
// =========================================================================
function initLab34_BJTvsCMOS() {
  let a = 0;

  window.lab34Toggle = () => {
    a = a ? 0 : 1;
    render();
  };

  function render() {
    const btn = document.getElementById('lab34-btn');
    if (!btn) return;
    btn.textContent = `Entrada A = ${a} (${a ? '+5V' : '0V'})`;
    btn.className = 'btn btn-sm ' + (a ? 'btn-primary' : '');

    const out = a ? 0 : 1;
    // BJT with 1k pull-up: when A=1, drains 4.8mA -> ~24mW continuously
    const bjtPwr = a ? 24.0 : 0.0;
    const cmosPwr = 0.001; // static leakage ~uW

    document.getElementById('lab34-bjt-out').textContent = `Saída = ${out}`;
    document.getElementById('lab34-bjt-pwr').textContent = a ? '24.0 mW (Vazando corrente no Pull-Up!)' : '0.0 mW (Em corte)';
    document.getElementById('lab34-bjt-bar').style.width = a ? '90%' : '2%';
    document.getElementById('lab34-bjt-bar').style.background = a ? '#dc2626' : '#16a34a';

    document.getElementById('lab34-cmos-out').textContent = `Saída = ${out} (PMOS: ${a ? 'ABERTO' : 'FECHADO'} · NMOS: ${a ? 'FECHADO' : 'ABERTO'})`;
    document.getElementById('lab34-cmos-pwr').textContent = `${cmosPwr} mW (Consumo estático ≈ ZERO!)`;
    document.getElementById('lab34-cmos-bar').style.width = '2%';
    document.getElementById('lab34-cmos-bar').style.background = '#16a34a';
  }
  render();
}

// =========================================================================
// LAB 3.5: Construtor de Portas CMOS (NOT, NAND, NOR)
// =========================================================================
function initLab35_CMOSGates() {
  let gate = 'NAND', a = 1, b = 1;

  window.lab35SetGate = (g) => {
    gate = g;
    ['NOT', 'NAND', 'NOR'].forEach(k => {
      const el = document.getElementById(`lab35-g-${k}`);
      if (el) el.classList.toggle('active', k === g);
    });
    render();
  };
  window.lab35ToggleA = () => { a = a ? 0 : 1; render(); };
  window.lab35ToggleB = () => { b = b ? 0 : 1; render(); };

  function render() {
    const bA = document.getElementById('lab35-a');
    const bB = document.getElementById('lab35-b');
    if (!bA) return;
    bA.textContent = a; bA.className = 'bit-btn' + (a ? ' on' : '');
    bB.textContent = b; bB.className = 'bit-btn' + (b ? ' on' : '');
    bB.style.opacity = gate === 'NOT' ? '0.3' : '1';
    bB.disabled = gate === 'NOT';

    const pA = a === 0, pB = b === 0; // PMOS closes on 0
    const nA = a === 1, nB = b === 1; // NMOS closes on 1

    let out = 0, pullUpDesc = '', pullDownDesc = '', transCount = 4;
    if (gate === 'NOT') {
      transCount = 2;
      out = a ? 0 : 1;
      pullUpDesc = `PMOS(A): ${pA ? 'FECHADO' : 'ABERTO'}`;
      pullDownDesc = `NMOS(A): ${nA ? 'FECHADO' : 'ABERTO'}`;
    } else if (gate === 'NAND') {
      out = (a & b) ? 0 : 1;
      pullUpDesc = `PMOS em PARALELO → A:${pA ? 'FECHADO' : 'ABERTO'} || B:${pB ? 'FECHADO' : 'ABERTO'} → Rede Pull-Up: ${out ? 'CONDUZ (+5V)' : 'ABERTA'}`;
      pullDownDesc = `NMOS em SÉRIE → A:${nA ? 'FECHADO' : 'ABERTO'} + B:${nB ? 'FECHADO' : 'ABERTO'} → Rede Pull-Down: ${!out ? 'CONDUZ (GND)' : 'ABERTA'}`;
    } else {
      out = (a | b) ? 0 : 1;
      pullUpDesc = `PMOS em SÉRIE → A:${pA ? 'FECHADO' : 'ABERTO'} + B:${pB ? 'FECHADO' : 'ABERTO'} → Rede Pull-Up: ${out ? 'CONDUZ (+5V)' : 'ABERTA'}`;
      pullDownDesc = `NMOS em PARALELO → A:${nA ? 'FECHADO' : 'ABERTO'} || B:${nB ? 'FECHADO' : 'ABERTO'} → Rede Pull-Down: ${!out ? 'CONDUZ (GND)' : 'ABERTA'}`;
    }

    document.getElementById('lab35-out').innerHTML = `Saída Y = <strong style="color:${out ? 'var(--primary)' : 'var(--text-muted)'};font-size:1.3rem">${out}</strong> (${transCount} transistores CMOS)`;
    document.getElementById('lab35-pu').innerHTML = `<span class="cmos-badge ${out ? 'cmos-on' : 'cmos-off'}">${pullUpDesc}</span>`;
    document.getElementById('lab35-pd').innerHTML = `<span class="cmos-badge ${!out ? 'cmos-on' : 'cmos-off'}">${pullDownDesc}</span>`;
  }
  render();
}

// =========================================================================
// LAB 3.6: Caminho Critico e Atraso de Propagacao (ns -> MHz)
// =========================================================================
function initLab36_Propagation() {
  const sGates = document.getElementById('lab36-gates');
  const sTpd = document.getElementById('lab36-tpd');
  if (!sGates) return;

  function render() {
    const n = parseInt(sGates.value, 10);
    const tpd = parseInt(sTpd.value, 10);
    const totalNs = n * tpd;
    const fMax = (1000 / totalNs).toFixed(1); // 1 / (ns * 1e-9) = 1000 / ns MHz

    document.getElementById('lab36-gates-v').textContent = `${n} porta(s)`;
    document.getElementById('lab36-tpd-v').textContent = `${tpd} ns`;
    document.getElementById('lab36-total').textContent = `${totalNs} ns`;
    document.getElementById('lab36-fmax').textContent = `${fMax} MHz`;

    // Draw waveform SVG showing input edge at t=10ns and output edge at t=10+totalNs
    const svg = document.getElementById('lab36-svg');
    const W = 540, maxT = 140;
    const tToX = (t) => 75 + (Math.min(maxT, t) / maxT) * (W - 95);
    const xIn = tToX(10);
    const xOut = tToX(10 + totalNs);

    let html = `
      <text x="10" y="34" font-size="11" fill="currentColor" font-family="monospace">Entrada</text>
      <polyline points="75,40 ${xIn},40 ${xIn},18 ${W - 20},18" fill="none" stroke="#2563eb" stroke-width="2.5"/>

      <text x="10" y="88" font-size="11" fill="currentColor" font-family="monospace">Saída</text>
      <polyline points="75,94 ${xOut},94 ${xOut},72 ${W - 20},72" fill="none" stroke="#16a34a" stroke-width="2.5"/>

      <line x1="${xIn}" y1="44" x2="${xIn}" y2="104" stroke="#94a3b8" stroke-dasharray="3,3"/>
      <line x1="${xOut}" y1="44" x2="${xOut}" y2="104" stroke="#dc2626" stroke-dasharray="3,3"/>
      <line x1="${xIn}" y1="58" x2="${xOut}" y2="58" stroke="#dc2626" stroke-width="2"/>
      <text x="${((xIn + xOut) / 2).toFixed(1)}" y="53" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold" font-family="monospace">Atraso = ${totalNs} ns</text>
    `;
    svg.innerHTML = html;
  }

  sGates.addEventListener('input', render);
  sTpd.addEventListener('input', render);
  render();
}
