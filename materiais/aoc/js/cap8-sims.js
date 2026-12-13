/* Laboratorio Interativo Completo - Capitulo 8 (6 Simulacoes Pipeline RV32I) */

document.addEventListener('DOMContentLoaded', () => {
  initLab81_MonoVsPipe();
  initLab82_Barriers();
  initLab83_RegFileHalfCycle();
  initLab84_Forwarding();
  initLab85_LoadUseStall();
  initLab86_FullPipelineAndBHT();
});

// =========================================================================
// LAB 8.1: Comparador Monociclo vs Pipeline (Latencia, Vazao e Speedup)
// =========================================================================
function initLab81_MonoVsPipe() {
  const ids = ['if', 'id', 'ex', 'mem', 'wb', 'reg'];
  if (!document.getElementById('lab81-if')) return;

  function render() {
    const v = {};
    ids.forEach(k => {
      v[k] = parseInt(document.getElementById(`lab81-${k}`).value, 10);
      document.getElementById(`lab81-${k}-v`).textContent = `${v[k]} ps`;
    });

    const tMono = v.if + v.id + v.ex + v.mem + v.wb;
    const maxStage = Math.max(v.if, v.id, v.ex, v.mem, v.wb);
    const tPipe = maxStage + v.reg;

    const fMono = (1000 / tMono).toFixed(2);
    const fPipe = (1000 / tPipe).toFixed(2);
    const latPipe = 5 * tPipe;
    const time4Mono = 4 * tMono;
    const time4Pipe = (4 + 4) * tPipe;
    const speedupAsym = (tMono / tPipe).toFixed(2);

    document.getElementById('lab81-tmono').textContent = `${tMono} ps (${fMono} GHz)`;
    document.getElementById('lab81-tpipe').textContent = `${tPipe} ps (${fPipe} GHz)`;
    document.getElementById('lab81-lat').textContent = `Mono: ${tMono} ps | Pipe: ${latPipe} ps`;
    document.getElementById('lab81-speedup').textContent = `${speedupAsym}× (4 inst: ${time4Mono} ps → ${time4Pipe} ps)`;

    // Draw visual timeline for 4 instructions
    const maxW = Math.max(time4Mono, time4Pipe);
    const stageCols = ['#2563eb', '#d97706', '#16a34a', '#9333ea', '#dc2626'];
    const stageNames = ['IF', 'ID', 'EX', 'MEM', 'WB'];

    let monoHtml = `<div class="time-bar-hdr"><span>Monociclo (4 instruções sequenciais)</span><span>${time4Mono} ps</span></div>`;
    for (let i = 0; i < 4; i++) {
      const leftPct = ((i * tMono) / maxW) * 100;
      const wPct = (tMono / maxW) * 100;
      monoHtml += `<div class="time-bar-track" style="margin-bottom:4px;position:relative">
        <div class="tb-seg" style="position:absolute;left:${leftPct.toFixed(1)}%;width:${wPct.toFixed(1)}%;background:#475569">Inst ${i + 1} (${tMono}ps)</div>
      </div>`;
    }

    let pipeHtml = `<div class="time-bar-hdr" style="margin-top:0.85rem"><span>Pipeline 5 Estágios (sobreposição paralela)</span><span>${time4Pipe} ps</span></div>`;
    for (let i = 0; i < 4; i++) {
      const leftPct = ((i * tPipe) / maxW) * 100;
      const segW = (tPipe / maxW) * 100;
      let segs = '';
      for (let s = 0; s < 5; s++) {
        segs += `<div class="tb-seg" style="position:absolute;left:${(leftPct + s * segW).toFixed(2)}%;width:${segW.toFixed(2)}%;background:${stageCols[s]}">${stageNames[s]}</div>`;
      }
      pipeHtml += `<div class="time-bar-track" style="margin-bottom:4px;position:relative">${segs}</div>`;
    }

    document.getElementById('lab81-bars').innerHTML = monoHtml + pipeHtml;
  }

  ids.forEach(k => document.getElementById(`lab81-${k}`).addEventListener('input', render));
  render();
}

// =========================================================================
// LAB 8.2: Raio-X dos Registradores de Barreira (IF/ID, ID/EX, EX/MEM, MEM/WB)
// =========================================================================
function initLab82_Barriers() {
  let sel = 'ID/EX';

  const info = {
    'IF/ID': {
      bits: '64 bits (dados)',
      data: ['Inst[31:0] (instrução buscada na IMem)', 'PC[31:0] e PC+4[31:0]'],
      ctrl: ['Nenhum ainda — a Unidade de Controle só decodifica no estágio ID!'],
      rdNote: 'rd ainda está dentro de Inst[11:7] esperando ser extraído em ID.'
    },
    'ID/EX': {
      bits: '~150 bits (o maior registrador de barreira!)',
      data: ['RD1[31:0] (rs1)', 'RD2[31:0] (rs2)', 'ImmExt[31:0]', 'PC[31:0] e PC+4', 'rs1[4:0], rs2[4:0] (p/ Forwarding)', 'rd[4:0] (viajando!)'],
      ctrl: ['Pacote EX: ALUSrc, ALUControl (consumido agora em EX)', 'Pacote MEM: Branch, MemRead, MemWrite', 'Pacote WB: RegWrite, ResultSrc'],
      rdNote: 'rd[4:0] começa sua viagem para não se perder quando novas instruções entrarem em IF/ID.'
    },
    'EX/MEM': {
      bits: '~107 bits',
      data: ['ALUResult[31:0]', 'WriteData[31:0] (RD2 para SW)', 'Zero (1 bit)', 'PCTarget[31:0]', 'PC+4[31:0]', 'rd[4:0] (viajando!)'],
      ctrl: ['Pacote EX já foi descartado!', 'Pacote MEM: Branch, MemRead, MemWrite (consumido agora em MEM)', 'Pacote WB: RegWrite, ResultSrc'],
      rdNote: 'EX/MEM.rd também é lido pela Unidade de Forwarding para detectar EX Hazards!'
    },
    'MEM/WB': {
      bits: '~71 bits',
      data: ['ReadData[31:0] (vindo da DMem)', 'ALUResult[31:0]', 'PC+4[31:0]', 'rd[4:0] (destino final!)'],
      ctrl: ['Pacotes EX e MEM já foram descartados!', 'Pacote WB: RegWrite, ResultSrc (consumido agora em WB)'],
      rdNote: 'MEM/WB.rd finalmente retorna ao pino A3 do RegFile para gravar no registrador correto!'
    }
  };

  window.lab82Select = (name) => {
    sel = name;
    render();
  };

  function render() {
    document.querySelectorAll('#lab82-btns button').forEach(b => {
      b.classList.toggle('active', b.dataset.b === sel);
    });

    const d = info[sel];
    document.getElementById('lab82-title').textContent = `Barreira ${sel}  ·  Largura aproximada: ${d.bits}`;
    document.getElementById('lab82-data').innerHTML = d.data.map(x => `<li><code>${x}</code></li>`).join('');
    document.getElementById('lab82-ctrl').innerHTML = d.ctrl.map(x => `<li>${x}</li>`).join('');
    document.getElementById('lab82-rd').textContent = d.rdNote;

    // Highlight selected barrier in SVG
    const svg = document.getElementById('lab82-svg');
    const stages = [
      { x: 18,  w: 88,  lbl: 'IF',  sub: 'PC / IMem' },
      { x: 138, w: 92,  lbl: 'ID',  sub: 'RegFile/Ctrl' },
      { x: 262, w: 88,  lbl: 'EX',  sub: 'ULA / Branch' },
      { x: 382, w: 88,  lbl: 'MEM', sub: 'DMem (RAM)' },
      { x: 502, w: 84,  lbl: 'WB',  sub: 'MUX → rd' }
    ];
    const bars = [
      { x: 112, name: 'IF/ID' },
      { x: 236, name: 'ID/EX' },
      { x: 356, name: 'EX/MEM' },
      { x: 476, name: 'MEM/WB' }
    ];

    let html = '';
    stages.forEach(s => {
      html += `<rect x="${s.x}" y="35" width="${s.w}" height="82" rx="8" fill="var(--surface)" stroke="var(--border)" stroke-width="2"/>`;
      html += `<text x="${s.x + s.w/2}" y="70" font-size="13" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">${s.lbl}</text>`;
      html += `<text x="${s.x + s.w/2}" y="90" font-size="9" text-anchor="middle" font-family="monospace" fill="var(--text-muted)">${s.sub}</text>`;
    });
    bars.forEach(b => {
      const act = b.name === sel;
      html += `<rect x="${b.x}" y="18" width="20" height="116" rx="4" fill="${act ? 'var(--primary)' : 'var(--surface-alt)'}" stroke="${act ? 'var(--primary)' : 'var(--text-muted)'}" stroke-width="${act ? 3 : 1.8}" style="cursor:pointer" onclick="lab82Select('${b.name}')"/>`;
      html += `<text x="${b.x + 10}" y="150" font-size="9" font-weight="bold" text-anchor="middle" font-family="monospace" fill="${act ? 'var(--primary)' : 'currentColor'}">${b.name}</text>`;
    });
    // Return wire for rd from MEM/WB back to ID
    html += `<polyline points="544,117 544,168 184,168 184,117" fill="none" stroke="#16a34a" stroke-width="2.4" stroke-dasharray="5,3"/>`;
    html += `<text x="364" y="164" font-size="9" font-weight="bold" text-anchor="middle" font-family="monospace" fill="#16a34a">MEM/WB.rd + Result retornam ao RegFile (WB → ID)</text>`;
    svg.innerHTML = html;
  }
  render();
}

// =========================================================================
// LAB 8.3: Conflito Estrutural no RegFile (Write-Before-Read em Meio-Ciclo)
// =========================================================================
function initLab83_RegFileHalfCycle() {
  let halfCycle = true;

  window.lab83Toggle = () => {
    halfCycle = !halfCycle;
    render();
  };

  function render() {
    const btn = document.getElementById('lab83-btn');
    if (!btn) return;
    btn.textContent = halfCycle
      ? 'Modo Atual: Com Meio-Ciclo (Escrita 1ª metade / Leitura 2ª metade)'
      : 'Modo Atual: Sem Meio-Ciclo (Escrita só na borda final do ciclo)';
    btn.className = 'btn btn-sm ' + (halfCycle ? 'btn-primary' : '');

    const readVal = halfCycle ? 42 : 0;
    document.getElementById('lab83-status').innerHTML = halfCycle
      ? `<span class="led on-ok"><span class="led-dot"></span>Inst 4 (ID) leu x1 = 42! Conflito estrutural 100% eliminado.</span>`
      : `<span class="led on-err"><span class="led-dot"></span>ERRO! Inst 4 (ID) leu x1 = 0 (valor antigo), pois Inst 1 (WB) ainda não gravou!</span>`;

    const svg = document.getElementById('lab83-svg');
    svg.innerHTML = `
      <text x="12" y="34" font-size="11" font-weight="bold" font-family="monospace" fill="#d97706">Clock C5</text>
      <polyline points="85,42 110,42 110,18 285,18 285,42 460,42 460,18 490,18" fill="none" stroke="#d97706" stroke-width="2.8"/>

      <!-- 1a Metade -->
      <rect x="110" y="54" width="175" height="46" rx="6" fill="${halfCycle ? 'rgba(22,163,74,0.16)' : 'rgba(148,163,184,0.12)'}" stroke="${halfCycle ? '#16a34a' : '#94a3b8'}" stroke-width="2"/>
      <text x="197" y="73" font-size="10" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">1ª Metade (CLK = 1)</text>
      <text x="197" y="90" font-size="10" text-anchor="middle" font-family="monospace" fill="${halfCycle ? '#16a34a' : 'var(--text-muted)'}">${halfCycle ? 'WB escreve x1 = 42 ✓' : 'ID lê x1 = 0 (antigo!)'}</text>

      <!-- 2a Metade -->
      <rect x="285" y="54" width="175" height="46" rx="6" fill="${halfCycle ? 'rgba(37,99,235,0.16)' : 'rgba(220,38,38,0.14)'}" stroke="${halfCycle ? '#2563eb' : '#dc2626'}" stroke-width="2"/>
      <text x="372" y="73" font-size="10" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">2ª Metade (CLK = 0)</text>
      <text x="372" y="90" font-size="10" text-anchor="middle" font-family="monospace" fill="${halfCycle ? '#2563eb' : '#dc2626'}">${halfCycle ? 'ID lê x1 = 42 ✓' : 'WB só grava na borda ↑!'}</text>
    `;
  }
  render();
}

// =========================================================================
// LAB 8.4: Unidade de Forwarding ao Vivo (MUXes 3:1 + Duplo Hazard + x0)
// =========================================================================
function initLab84_Forwarding() {
  const scenarios = {
    ex: {
      title: 'EX Hazard (Atalho EX/MEM → EX)',
      memwb: { asm: 'addi x9, x0, 1',  rd: 9, rw: 1, val: 1 },
      exmem: { asm: 'add  x1, x2, x3', rd: 1, rw: 1, val: 50 },
      idex:  { asm: 'sub  x4, x1, x5', rs1: 1, rs2: 5, val1: 0, val2: 10 },
      note: 'EX/MEM.rd (x1) == ID/EX.rs1 (x1) com RegWrite=1 e rd≠0 → ForwardA = 10 puxa 50 direto da saída da ULA!'
    },
    mem: {
      title: 'MEM Hazard (Atalho MEM/WB → EX)',
      memwb: { asm: 'add  x1, x2, x3',  rd: 1, rw: 1, val: 50 },
      exmem: { asm: 'or   x8, x9, x10', rd: 8, rw: 1, val: 7 },
      idex:  { asm: 'and  x6, x1, x7',  rs1: 1, rs2: 7, val1: 0, val2: 15 },
      note: 'Não há EX Hazard em rs1, mas MEM/WB.rd (x1) == ID/EX.rs1 (x1) → ForwardA = 01 puxa 50 de MEM/WB!'
    },
    double: {
      title: 'Duplo Hazard (Prioridade EX sobre MEM)',
      memwb: { asm: 'add  x1, x1, x2', rd: 1, rw: 1, val: 20 },
      exmem: { asm: 'add  x1, x1, x3', rd: 1, rw: 1, val: 35 },
      idex:  { asm: 'add  x1, x1, x4', rs1: 1, rs2: 4, val1: 5, val2: 10 },
      note: 'Ambos EX/MEM.rd e MEM/WB.rd são x1! A prioridade ¬(EX Hazard) escolhe ForwardA = 10 (valor mais recente = 35, não 20).'
    },
    x0trap: {
      title: 'Armadilha do x0 (Por que exigir rd ≠ 0)',
      memwb: { asm: 'addi x9, x0, 1',  rd: 9, rw: 1, val: 1 },
      exmem: { asm: 'addi x0, x2, 99', rd: 0, rw: 1, val: 99 },
      idex:  { asm: 'sub  x4, x0, x5', rs1: 0, rs2: 5, val1: 0, val2: 10 },
      note: 'EX/MEM.rd é 0 (x0)! Graças à cláusula (rd ≠ 0), o Forwarding é BLOQUEADO (ForwardA = 00) e a ULA recebe 0 corretamente.'
    }
  };

  let cur = 'ex';
  window.lab84Select = (k) => { cur = k; render(); };

  function render() {
    const sc = scenarios[cur];
    if (!sc) return;

    const exA = sc.exmem.rw && sc.exmem.rd !== 0 && sc.exmem.rd === sc.idex.rs1;
    const exB = sc.exmem.rw && sc.exmem.rd !== 0 && sc.exmem.rd === sc.idex.rs2;
    const memA = sc.memwb.rw && sc.memwb.rd !== 0 && !exA && sc.memwb.rd === sc.idex.rs1;
    const memB = sc.memwb.rw && sc.memwb.rd !== 0 && !exB && sc.memwb.rd === sc.idex.rs2;

    const fwdA = exA ? '10 (EX/MEM)' : (memA ? '01 (MEM/WB)' : '00 (RegFile)');
    const fwdB = exB ? '10 (EX/MEM)' : (memB ? '01 (MEM/WB)' : '00 (RegFile)');

    const srcA = exA ? sc.exmem.val : (memA ? sc.memwb.val : sc.idex.val1);
    const srcB = exB ? sc.exmem.val : (memB ? sc.memwb.val : sc.idex.val2);

    document.getElementById('lab84-stages').innerHTML = `
      <div class="readout"><div class="readout-label">Em ID/EX (Execução Atual)</div><div class="readout-val" style="font-size:0.88rem">${sc.idex.asm}</div><small>rs1=x${sc.idex.rs1}, rs2=x${sc.idex.rs2}</small></div>
      <div class="readout" style="${exA || exB ? 'border-color:var(--success);background:var(--success-soft)' : ''}"><div class="readout-label">Em EX/MEM (1 ciclo à frente)</div><div class="readout-val" style="font-size:0.88rem">${sc.exmem.asm}</div><small>rd=x${sc.exmem.rd}, RW=${sc.exmem.rw}, ALURes=${sc.exmem.val}</small></div>
      <div class="readout" style="${memA || memB ? 'border-color:var(--warning);background:var(--warning-soft)' : ''}"><div class="readout-label">Em MEM/WB (2 ciclos à frente)</div><div class="readout-val" style="font-size:0.88rem">${sc.memwb.asm}</div><small>rd=x${sc.memwb.rd}, RW=${sc.memwb.rw}, Result=${sc.memwb.val}</small></div>
    `;

    document.getElementById('lab84-fwda').innerHTML = `<span class="led ${exA || memA ? 'on-ok' : ''}"><span class="led-dot"></span>ForwardA = ${fwdA} → SrcA = ${srcA}</span>`;
    document.getElementById('lab84-fwdb').innerHTML = `<span class="led ${exB || memB ? 'on-ok' : ''}"><span class="led-dot"></span>ForwardB = ${fwdB} → SrcB = ${srcB}</span>`;
    document.getElementById('lab84-note').textContent = sc.note;
  }
  render();
}

// =========================================================================
// LAB 8.5: Load-Use Hazard (Stall/Bolha vs Reordenamento do Compilador)
// =========================================================================
function initLab85_LoadUseStall() {
  let scheduled = false;

  window.lab85Toggle = () => {
    scheduled = !scheduled;
    render();
  };

  function render() {
    const btn = document.getElementById('lab85-btn');
    if (!btn) return;
    btn.textContent = scheduled
      ? 'Voltar ao Código Original (Com 2 Stalls)'
      : 'Aplicar Reordenamento do Compilador (0 Stalls!)';
    btn.className = 'btn btn-sm ' + (scheduled ? '' : 'btn-primary');

    const rows = scheduled
      ? [
          { asm: 'lw  x1, 0(x10)',  seq: ['IF','ID','EX','MEM','WB','','','','',''] },
          { asm: 'lw  x3, 4(x10)',  seq: ['','IF','ID','EX','MEM','WB','','','',''] },
          { asm: 'add x2, x1, x11', seq: ['','','IF','ID','EX','MEM','WB','','',''] },
          { asm: 'add x4, x3, x12', seq: ['','','','IF','ID','EX','MEM','WB','',''] }
        ]
      : [
          { asm: 'lw  x1, 0(x10)',  seq: ['IF','ID','EX','MEM','WB','','','','',''] },
          { asm: 'add x2, x1, x11', seq: ['','IF','ID','STALL','EX','MEM','WB','','',''] },
          { asm: 'lw  x3, 4(x10)',  seq: ['','','IF','STALL','ID','EX','MEM','WB','',''] },
          { asm: 'add x4, x3, x12', seq: ['','','','','IF','ID','STALL','EX','MEM','WB'] }
        ];

    document.getElementById('lab85-tbody').innerHTML = rows.map(r =>
      `<tr><td><code>${r.asm}</code></td>` +
      r.seq.map(st => st ? `<td class="stage-${st}">${r.asm.startsWith('sw ')&&st==='WB'?'WB (sem escrita)':st}</td>` : '<td></td>').join('') +
      '</tr>'
    ).join('');

    document.getElementById('lab85-summary').innerHTML = scheduled
      ? '<span class="badge-ok">Otimizado pelo Compilador: 8 ciclos totais (0 bolhas! Economia de 20% sem mudar a lógica).</span>'
      : '<span class="badge-err">Original: 10 ciclos totais (2 Load-Use Stalls com PCWrite=0, IF/ID.Write=0 e bolha NOP em ID/EX).</span>';
  }
  render();
}

// =========================================================================
// LAB 8.6: Simulador Completo Pipeline RV32I + Preditor Saturado de 2 Bits
// =========================================================================
function initLab86_FullPipelineAndBHT() {
  const presets = {
    ideal: {
      desc: '4 instruções independentes: 0 Stalls, 0 Flushes. Após encher o pipeline, 1 instrução conclui por ciclo.',
      totalCycles: 8,
      completed: 4,
      rows: [
        { asm: 'addi x1, x0, 5',  seq: ['IF','ID','EX','MEM','WB','','','','',''] },
        { asm: 'addi x2, x0, 7',  seq: ['','IF','ID','EX','MEM','WB','','','',''] },
        { asm: 'addi x3, x0, 9',  seq: ['','','IF','ID','EX','MEM','WB','','',''] },
        { asm: 'addi x4, x0, 11', seq: ['','','','IF','ID','EX','MEM','WB','',''] }
      ]
    },
    fwd: {
      desc: 'Dependências RAW resolvidas 100% por Forwarding (EX→EX e MEM→EX) com 0 ciclos de bolha!',
      totalCycles: 8,
      completed: 4,
      rows: [
        { asm: 'add x1, x2, x3', seq: ['IF','ID','EX','MEM','WB','','','','',''] },
        { asm: 'sub x4, x1, x5', seq: ['','IF','ID','EX','MEM','WB','','','',''] },
        { asm: 'and x6, x1, x7', seq: ['','','IF','ID','EX','MEM','WB','','',''] },
        { asm: 'or  x8, x4, x6', seq: ['','','','IF','ID','EX','MEM','WB','',''] }
      ]
    },
    loaduse: {
      desc: 'Load-Use Hazard entre lw x1 e add x2: Hardware injeta 1 bolha (STALL) no Ciclo 4 e faz Forwarding MEM→EX no Ciclo 5.',
      totalCycles: 9,
      completed: 4,
      rows: [
        { asm: 'lw  x1, 0(x0)',  seq: ['IF','ID','EX','MEM','WB','','','','',''] },
        { asm: 'add x2, x1, x3', seq: ['','IF','ID','STALL','EX','MEM','WB','','',''] },
        { asm: 'sub x4, x2, x5', seq: ['','','IF','STALL','ID','EX','MEM','WB','',''] },
        { asm: 'sw  x4, 4(x0)',  seq: ['','','','','IF','ID','EX','MEM','WB',''] }
      ]
    },
    branch: {
      desc: 'Control Hazard (BEQ tomado em EX no Ciclo 3): As 2 instruções especulativas em IF/ID são descartadas (FLUSH) e o alvo entra no Ciclo 4.',
      totalCycles: 8,
      completed: 2,
      rows: [
        { asm: 'beq  x1, x1, +12', seq: ['IF','ID','EX','MEM','WB','','','','',''] },
        { asm: 'add  x5, x2, x3 (errada)', seq: ['','IF','ID','FLUSH','','','','','',''] },
        { asm: 'sub  x6, x2, x3 (errada)', seq: ['','','IF','FLUSH','','','','','',''] },
        { asm: 'addi x9, x0, 42 (alvo)',   seq: ['','','','IF','ID','EX','MEM','WB','',''] }
      ]
    }
  };

  let curKey = 'loaduse';
  let cycle = 1;
  let timer = null;

  window.lab86Load = (k) => {
    curKey = k;
    window.lab86Reset();
  };
  window.lab86Step = () => {
    const p = presets[curKey];
    if (cycle < p.totalCycles) cycle++;
    else if (timer) { clearInterval(timer); timer = null; document.getElementById('lab86-run').textContent = 'Auto ▶'; }
    renderPipe();
  };
  window.lab86Reset = () => {
    if (timer) { clearInterval(timer); timer = null; document.getElementById('lab86-run').textContent = 'Auto ▶'; }
    cycle = 1;
    renderPipe();
  };
  window.lab86ToggleRun = () => {
    const btn = document.getElementById('lab86-run');
    if (timer) {
      clearInterval(timer); timer = null; btn.textContent = 'Auto ▶';
    } else {
      btn.textContent = 'Pausar ⏸';
      timer = setInterval(() => {if(!document.hidden)window.lab86Step();}, 550);
    }
  };

  function renderPipe() {
    const tbody = document.getElementById('lab86-tbody');
    if (!tbody) return;
    const p = presets[curKey];
    document.getElementById('lab86-cyc').textContent = `${cycle} / ${p.totalCycles}`;
    document.getElementById('lab86-desc').textContent = p.desc;

    let done = 0;
    tbody.innerHTML = p.rows.map(r => {
      let cells = `<td><code>${r.asm}</code></td>`;
      for (let c = 1; c <= 10; c++) {
        const st = r.seq[c - 1];
        if (c <= cycle && st) {
          cells += `<td class="stage-${st}">${r.asm.startsWith('sw ')&&st==='WB'?'WB (sem escrita)':st}</td>`;
          if (st === 'WB') done++;
        } else {
          cells += '<td></td>';
        }
      }
      return `<tr>${cells}</tr>`;
    }).join('');

    const cpi = done > 0 ? (cycle / done).toFixed(2) : '-';
    document.getElementById('lab86-cpi').textContent = done > 0 ? `${cpi} (${done} concluída(s) em ${cycle} ciclos)` : 'Enchendo pipeline...';
  }

  // ---- Preditor Saturado de 2 Bits vs 1 Bit ----
  let st2 = 3; // 0:SNT, 1:WNT, 2:WT, 3:ST
  let st1 = 1; // 0:NT, 1:T
  let totalBr = 0, hits2 = 0, hits1 = 0;

  window.lab86BranchEvent = (taken) => {
    const pred2 = st2 >= 2 ? 1 : 0;
    const pred1 = st1;
    totalBr++;
    if (pred2 === taken) hits2++;
    if (pred1 === taken) hits1++;

    st2 = taken ? Math.min(3, st2 + 1) : Math.max(0, st2 - 1);
    st1 = taken;
    renderBHT();
  };

  window.lab86RunLoopBHT = () => {
    // Run 3 executions of a 4-iteration loop (T, T, T, NT) x 3
    const pattern = [1,1,1,0, 1,1,1,0, 1,1,1,0];
    pattern.forEach(t => window.lab86BranchEvent(t));
  };

  window.lab86ResetBHT = () => {
    st2 = 3; st1 = 1; totalBr = 0; hits2 = 0; hits1 = 0;
    renderBHT();
  };

  function renderBHT() {
    for (let i = 0; i < 4; i++) {
      const el = document.getElementById(`bht-s${i}`);
      if (el) el.classList.toggle('cur', i === st2);
    }
    const acc2 = totalBr ? ((hits2 / totalBr) * 100).toFixed(1) + '%' : '-';
    const acc1 = totalBr ? ((hits1 / totalBr) * 100).toFixed(1) + '%' : '-';
    document.getElementById('bht-stats').innerHTML =
      `Desvios testados: <strong>${totalBr}</strong> · Acurácia <strong>2-Bit: ${acc2}</strong> (${hits2}/${totalBr}) · Acurácia <strong>1-Bit: ${acc1}</strong> (${hits1}/${totalBr})`;
  }

  renderPipe();
  renderBHT();
}
