/* Laboratorio Interativo Completo - Capitulo 6 (6 Simulacoes) */

document.addEventListener('DOMContentLoaded', () => {
  initLab61_LatchSR();
  initLab62_LatchVsFF();
  initLab63_RegAndPC();
  initLab64_MiniRAM();
  initLab65_RegFile();
  initLab66_DramVsSram();
});

// =========================================================================
// LAB 6.1: Latch SR com Portas NOR Cruzadas (Realimentacao)
// =========================================================================
function initLab61_LatchSR() {
  let s = 0, r = 0;
  let q = 0, qbar = 1;

  window.lab61Toggle = (which) => {
    if (which === 'S') s = s ? 0 : 1;
    else r = r ? 0 : 1;

    if (s === 1 && r === 1) {
      q = 0; qbar = 0; // Estado proibido em NOR
    } else if (s === 1 && r === 0) {
      q = 1; qbar = 0;
    } else if (s === 0 && r === 1) {
      q = 0; qbar = 1;
    } else {
      // S=0, R=0 -> Mantem estado (se vinha de 11, simula corrida resolvendo para 0 ou 1)
      if (q === 0 && qbar === 0) {
        q = Math.random() < 0.5 ? 1 : 0;
        qbar = q ? 0 : 1;
      }
    }
    render();
  };

  function render() {
    const bS = document.getElementById('lab61-s');
    const bR = document.getElementById('lab61-r');
    if (!bS) return;
    bS.textContent = s; bS.className = 'bit-btn' + (s ? ' on' : '');
    bR.textContent = r; bR.className = 'bit-btn' + (r ? ' on' : '');

    const forbidden = (s === 1 && r === 1);
    let stHtml = '';
    if (forbidden) {
      stHtml = '<span class="led on-err"><span class="led-dot"></span>ESTADO PROIBIDO! Q = ~Q = 0 (Violação + Risco de Corrida ao soltar!)</span>';
    } else if (s === 1) {
      stHtml = '<span class="led on-ok"><span class="led-dot"></span>SET: Gravando 1 na memória (Q = 1, ~Q = 0)</span>';
    } else if (r === 1) {
      stHtml = '<span class="led on-warn"><span class="led-dot"></span>RESET: Apagando memória para 0 (Q = 0, ~Q = 1)</span>';
    } else {
      stHtml = `<span class="led on-ok"><span class="led-dot"></span>MEMÓRIA (HOLD): Bit Q = ${q} retido no laço de realimentação!</span>`;
    }
    document.getElementById('lab61-status').innerHTML = stHtml;

    const cOn = '#2563eb', cOff = '#94a3b8', cErr = '#dc2626';
    const qCol = forbidden ? cErr : (q ? cOn : cOff);
    const qbCol = forbidden ? cErr : (qbar ? cOn : cOff);

    const svg = document.getElementById('lab61-svg');
    svg.innerHTML = `
      <!-- Entradas R (topo) e S (base) -->
      <text x="16" y="42" font-size="12" font-family="monospace" fill="currentColor">R=${r}</text>
      <line x1="56" y1="38" x2="150" y2="38" stroke="${r ? cOn : cOff}" stroke-width="3"/>

      <text x="16" y="156" font-size="12" font-family="monospace" fill="currentColor">S=${s}</text>
      <line x1="56" y1="152" x2="150" y2="152" stroke="${s ? cOn : cOff}" stroke-width="3"/>

      <!-- NOR Superior (gera Q) -->
      <rect x="150" y="24" width="84" height="46" rx="10" fill="var(--surface)" stroke="${forbidden ? cErr : 'var(--primary)'}" stroke-width="2.2"/>
      <text x="192" y="51" font-size="12" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">NOR 1</text>
      <circle cx="238" cy="47" r="4" fill="var(--surface)" stroke="currentColor" stroke-width="2"/>

      <!-- NOR Inferior (gera ~Q) -->
      <rect x="150" y="120" width="84" height="46" rx="10" fill="var(--surface)" stroke="${forbidden ? cErr : 'var(--primary)'}" stroke-width="2.2"/>
      <text x="192" y="147" font-size="12" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">NOR 2</text>
      <circle cx="238" cy="143" r="4" fill="var(--surface)" stroke="currentColor" stroke-width="2"/>

      <!-- Saida Q e realimentacao para NOR 2 -->
      <line x1="242" y1="47" x2="380" y2="47" stroke="${qCol}" stroke-width="3.5"/>
      <text x="388" y="51" font-size="14" font-weight="bold" font-family="monospace" fill="${qCol}">Q = ${q}</text>
      <polyline points="295,47 295,82 115,112 115,134 150,134" fill="none" stroke="${qCol}" stroke-width="2.5" stroke-dasharray="5,3"/>

      <!-- Saida ~Q e realimentacao para NOR 1 -->
      <line x1="242" y1="143" x2="380" y2="143" stroke="${qbCol}" stroke-width="3.5"/>
      <text x="388" y="147" font-size="14" font-weight="bold" font-family="monospace" fill="${qbCol}">~Q = ${qbar}</text>
      <polyline points="275,143 275,108 115,78 115,58 150,58" fill="none" stroke="${qbCol}" stroke-width="2.5" stroke-dasharray="5,3"/>
    `;
  }
  render();
}

// =========================================================================
// LAB 6.2: Latch D (Transparente) vs Flip-Flop D (Borda de Subida)
// =========================================================================
function initLab62_LatchVsFF() {
  let d = 0, clk = 0;
  let qLatch = 0, qFF = 0;
  const hist = [];

  function pushSample() {
    hist.push({ clk, d, qLatch, qFF });
    if (hist.length > 14) hist.shift();
  }
  pushSample();

  window.lab62ToggleD = () => {
    d = d ? 0 : 1;
    if (clk === 1) qLatch = d; // Latch D e transparente quando CLK=1!
    pushSample();
    render();
  };

  window.lab62ToggleClk = () => {
    const prevClk = clk;
    clk = clk ? 0 : 1;
    if (clk === 1) qLatch = d;
    if (prevClk === 0 && clk === 1) qFF = d; // Flip-Flop D captura SO na borda 0->1!
    pushSample();
    render();
  };

  window.lab62Reset = () => {
    d = 0; clk = 0; qLatch = 0; qFF = 0;
    hist.length = 0;
    pushSample();
    render();
  };

  function render() {
    const bD = document.getElementById('lab62-d');
    const bC = document.getElementById('lab62-clk');
    if (!bD) return;
    bD.textContent = d; bD.className = 'bit-btn' + (d ? ' on' : '');
    bC.textContent = clk; bC.className = 'bit-btn' + (clk ? ' on' : '');

    document.getElementById('lab62-qlatch').textContent = qLatch;
    document.getElementById('lab62-qff').textContent = qFF;

    const svg = document.getElementById('lab62-svg');
    const W = 560, stepX = 34, startX = 90;
    const drawWave = (key, yBase, color, label) => {
      let pts = [];
      for (let i = 0; i < hist.length; i++) {
        const x1 = startX + i * stepX;
        const x2 = x1 + stepX;
        const y = hist[i][key] ? (yBase - 18) : yBase;
        if (i > 0) {
          const prevY = hist[i - 1][key] ? (yBase - 18) : yBase;
          if (prevY !== y) pts.push(`${x1},${prevY}`);
        }
        pts.push(`${x1},${y}`, `${x2},${y}`);
      }
      return `<text x="10" y="${yBase - 4}" font-size="11" font-weight="bold" font-family="monospace" fill="${color}">${label}</text>
              <polyline points="${pts.join(' ')}" fill="none" stroke="${color}" stroke-width="2.5"/>`;
    };

    // Mark rising edges
    let edges = '';
    for (let i = 1; i < hist.length; i++) {
      if (hist[i - 1].clk === 0 && hist[i].clk === 1) {
        const x = startX + i * stepX;
        edges += `<line x1="${x}" y1="10" x2="${x}" y2="160" stroke="#16a34a" stroke-width="1.2" stroke-dasharray="3,3"/>`;
      }
    }

    svg.innerHTML = edges +
      drawWave('clk', 34, '#d97706', 'CLK') +
      drawWave('d', 74, '#2563eb', 'Dado D') +
      drawWave('qLatch', 114, '#dc2626', 'Latch D') +
      drawWave('qFF', 154, '#16a34a', 'FF-D (↑)');
  }
  render();
}

// =========================================================================
// LAB 6.3: Registrador 4 Bits com WE (MUX) & Program Counter (PC + 4)
// =========================================================================
function initLab63_RegAndPC() {
  let regVal = [0, 1, 0, 1];
  let inVal = [1, 0, 1, 0];
  let we = 0;

  let pc = 0;
  let jumpEn = 0;

  window.lab63ToggleIn = (i) => { inVal[i] = inVal[i] ? 0 : 1; render(); };
  window.lab63ToggleWe = () => { we = we ? 0 : 1; render(); };
  window.lab63ClockReg = () => {
    if (we === 1) regVal = [...inVal];
    render();
  };

  window.lab63ToggleJump = () => { jumpEn = jumpEn ? 0 : 1; render(); };
  window.lab63ClockPC = () => {
    if (jumpEn === 1) {
      const target = parseInt(document.getElementById('lab63-jaddr').value, 10) || 0;
      pc = Math.max(0, target & ~3); // alinhado em 4 bytes
    } else {
      pc = (pc + 4) & 0xFF;
    }
    render();
  };
  window.lab63ResetPC = () => { pc = 0; render(); };

  function render() {
    const inCont = document.getElementById('lab63-in');
    if (!inCont) return;
    inCont.innerHTML = inVal.map((b, i) =>
      `<button class="bit-btn ${b ? 'on' : ''}" style="width:40px;height:44px;font-size:1rem" onclick="lab63ToggleIn(${i})">${b}</button>`
    ).join('');

    const bWe = document.getElementById('lab63-we');
    bWe.textContent = we ? 'WE = 1 (MUX seleciona Novo Dado)' : 'WE = 0 (MUX realimenta Q anterior)';
    bWe.className = 'btn btn-sm ' + (we ? 'btn-primary' : '');

    document.getElementById('lab63-q').innerHTML = regVal.map((b, i) =>
      `<div class="onehot-led ${b ? 'active' : ''}">Q${3 - i}<br>${b}</div>`
    ).join('');

    const bJmp = document.getElementById('lab63-jmp');
    bJmp.textContent = jumpEn ? 'PCSrc = 1 (Salto / Jump)' : 'PCSrc = 0 (Sequencial: PC + 4)';
    bJmp.className = 'btn btn-sm ' + (jumpEn ? 'btn-primary' : '');

    document.getElementById('lab63-pc').textContent = `0x${pc.toString(16).toUpperCase().padStart(2, '0')} (${pc})`;
    document.getElementById('lab63-pc4').textContent = `0x${((pc + 4) & 0xFF).toString(16).toUpperCase().padStart(2, '0')} (${(pc + 4) & 0xFF})`;
  }
  render();
}

// =========================================================================
// LAB 6.4: Mini-RAM 4x4 Construida do Zero (Decoder + Regs + MUX)
// =========================================================================
function initLab64_MiniRAM() {
  const ram = [3, 9, 12, 5];
  let addr = 0;
  let memWrite = 1;

  window.lab64SetAddr = (a) => { addr = parseInt(a, 10); render(); };
  window.lab64ToggleWrite = () => { memWrite = memWrite ? 0 : 1; render(); };
  window.lab64Clock = () => {
    if (memWrite === 1) {
      const v = Math.max(0, Math.min(15, parseInt(document.getElementById('lab64-wdata').value, 10) || 0));
      ram[addr] = v;
    }
    render();
  };

  function render() {
    const bW = document.getElementById('lab64-mw');
    if (!bW) return;
    bW.textContent = memWrite ? 'MemWrite = 1 (Decoder Habilitado)' : 'MemWrite = 0 (Somente Leitura)';
    bW.className = 'btn btn-sm ' + (memWrite ? 'btn-primary' : '');

    const cont = document.getElementById('lab64-cells');
    cont.innerHTML = ram.map((v, i) => {
      const sel = (i === addr);
      const cls = sel ? (memWrite ? 'sel-write' : 'sel-read') : '';
      const weTxt = (sel && memWrite) ? 'WE=1 (Escreve no ↑)' : 'WE=0';
      return `<div class="ram-cell ${cls}">
        <div style="font-size:0.75rem;color:var(--text-muted)">End. ${i.toString(2).padStart(2, '0')} (${i}) · ${weTxt}</div>
        <div style="font-size:1.15rem;font-weight:700;margin-top:0.2rem">${v.toString(2).padStart(4, '0')}₂ = ${v} (0x${v.toString(16).toUpperCase()})</div>
      </div>`;
    }).join('');

    const rVal = ram[addr];
    document.getElementById('lab64-rdata').textContent = `${rVal.toString(2).padStart(4, '0')}₂ (${rVal} / 0x${rVal.toString(16).toUpperCase()})`;
  }
  render();
}

// =========================================================================
// LAB 6.5: Banco de Registradores RV32I (2 Leituras + 1 Escrita + x0=GND)
// =========================================================================
function initLab65_RegFile() {
  const regs = [0, 10, 25, 42, 0, 7, 100, -5];
  let rs1 = 1, rs2 = 2, rd = 3, regWrite = 1;
  let lastMsg = 'Selecione rs1/rs2 para leitura dupla simultânea e pulse o Clock para gravar em rd.';

  window.lab65Update = () => {
    rs1 = parseInt(document.getElementById('lab65-rs1').value, 10);
    rs2 = parseInt(document.getElementById('lab65-rs2').value, 10);
    rd = parseInt(document.getElementById('lab65-rd').value, 10);
    render();
  };
  window.lab65ToggleRW = () => { regWrite = regWrite ? 0 : 1; render(); };
  window.lab65Clock = () => {
    const wd = (parseInt(document.getElementById('lab65-wd').value, 10) || 0) | 0;
    if (regWrite === 0) {
      lastMsg = 'Clock ↑ ignorado: RegWrite = 0 (escrita desabilitada).';
    } else if (rd === 0) {
      lastMsg = 'Tentativa de gravar em x0 bloqueada pelo hardware! x0 é aterrado em GND (sempre 0).';
    } else {
      regs[rd] = wd;
      lastMsg = `Clock ↑: Gravado ${wd} no registrador x${rd}!`;
    }
    render();
  };

  function render() {
    const bRW = document.getElementById('lab65-rw');
    if (!bRW) return;
    bRW.textContent = regWrite ? 'RegWrite = 1' : 'RegWrite = 0';
    bRW.className = 'btn btn-sm ' + (regWrite ? 'btn-primary' : '');

    document.getElementById('lab65-rd1').textContent = `x${rs1} = ${regs[rs1]}`;
    document.getElementById('lab65-rd2').textContent = `x${rs2} = ${regs[rs2]}`;
    document.getElementById('lab65-msg').textContent = lastMsg;

    const cont = document.getElementById('lab65-grid');
    cont.innerHTML = regs.map((v, i) => {
      const isRead = (i === rs1 || i === rs2);
      const isWr = (i === rd && regWrite === 1 && i !== 0);
      let cls = i === 0 ? 'locked-x0' : '';
      if (isWr) cls += ' sel-write';
      else if (isRead) cls += ' sel-read';
      const tags = [];
      if (i === 0) tags.push('GND');
      if (i === rs1) tags.push('rs1');
      if (i === rs2) tags.push('rs2');
      if (i === rd && regWrite) tags.push('rd');
      return `<div class="ram-cell ${cls}">
        <div style="font-size:0.74rem;color:var(--text-muted)">x${i} ${tags.length ? '· [' + tags.join(', ') + ']' : ''}</div>
        <div style="font-size:1.08rem;font-weight:700;margin-top:0.15rem">${v}</div>
      </div>`;
    }).join('');
  }
  render();
}

// =========================================================================
// LAB 6.6: Celula DRAM (Vazamento & Refresh) vs SRAM (6T)
// =========================================================================
function initLab66_DramVsSram() {
  let dramV = 5.0;
  let running = true;

  window.lab66Refresh = () => {
    dramV = 5.0;
    render();
  };
  window.lab66ToggleRun = () => {
    running = !running;
    document.getElementById('lab66-run').textContent = running ? 'Pausar Vazamento ⏸' : 'Retomar Vazamento ▶';
  };

  function render() {
    const fill = document.getElementById('lab66-fill');
    if (!fill) return;
    const pct = Math.max(0, Math.min(100, (dramV / 5.0) * 100));
    fill.style.width = pct.toFixed(1) + '%';
    fill.style.background = dramV >= 3.0 ? '#16a34a' : (dramV >= 2.5 ? '#d97706' : '#dc2626');

    document.getElementById('lab66-v').textContent = dramV.toFixed(2) + ' V';
    document.getElementById('lab66-state').innerHTML = dramV >= 2.5
      ? '<span class="badge-ok">Bit 1 íntegro (acima de 2,5 V)</span>'
      : '<span class="badge-err">DADO CORROMPIDO! Capacitor vazou → lido como 0!</span>';
  }

  setInterval(() => { if(document.hidden) return;
    if (running && dramV > 0) {
      dramV = Math.max(0, dramV - 0.08);
      render();
    }
  }, 160);
  render();
}
