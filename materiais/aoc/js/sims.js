/* Simuladores Interativos - AOC RV32I */

// ==================== MODULO 1: Inteiros + IEEE 754 ====================
window.initMod1Sim = function() {
  let bitsA = [0, 1, 0, 1]; // 5
  let bitsB = [0, 0, 1, 1]; // 3

  function renderInt() {
    const contA = document.getElementById('m1-bits-a');
    const contB = document.getElementById('m1-bits-b');
    if (!contA || !contB) return;
    const weights = [8, 4, 2, 1];
    contA.innerHTML = '';
    contB.innerHTML = '';
    bitsA.forEach((b, i) => {
      const btn = document.createElement('button');
      btn.setAttribute('aria-label','Operando A peso '+weights[i]); btn.setAttribute('aria-pressed',String(!!b));
      btn.className = 'bit-btn' + (b ? ' on' : '');
      btn.innerHTML = `${b}<span class="weight">${weights[i]}</span>`;
      btn.onclick = () => { bitsA[i] = b ? 0 : 1; renderInt(); };
      contA.appendChild(btn);
    });
    bitsB.forEach((b, i) => {
      const btn = document.createElement('button');
      btn.setAttribute('aria-label','Operando B peso '+weights[i]); btn.setAttribute('aria-pressed',String(!!b));
      btn.className = 'bit-btn' + (b ? ' on' : '');
      btn.innerHTML = `${b}<span class="weight">${weights[i]}</span>`;
      btn.onclick = () => { bitsB[i] = b ? 0 : 1; renderInt(); };
      contB.appendChild(btn);
    });

    const valA = parseInt(bitsA.join(''), 2);
    const valB = parseInt(bitsB.join(''), 2);
    const signedA = valA >= 8 ? valA - 16 : valA;
    const sum = valA + valB;
    const carry=sum>15; const overflow=((valA^valB)&8)===0 && ((valA^(sum&15))&8)!==0;
    const sum4 = sum & 0xF;
    const ext32 = String(bitsA[0]).repeat(28) + bitsA.join('');

    document.getElementById('m1-uval').textContent = `${valA} (0x${valA.toString(16).toUpperCase()})`;
    document.getElementById('m1-sval').textContent = `${signedA >= 0 ? '+' : ''}${signedA}`;
    document.getElementById('m1-sum').textContent = `${sum4.toString(2).padStart(4, '0')} (${sum4})`;
    document.getElementById('m1-ovf').textContent='Carry='+Number(carry)+' · Overflow com sinal='+Number(overflow);
    document.getElementById('m1-ext').textContent = ext32;
  }

  window.updateIEEE = function() {
    const inp = document.getElementById('m1-float-in');
    if (!inp) return;
    const val = parseFloat(inp.value);
    const buf = new ArrayBuffer(4);
    new DataView(buf).setFloat32(0, val, false);
    const u32 = new DataView(buf).getUint32(0, false);
    const bin = u32.toString(2).padStart(32, '0');
    const sign = bin[0];
    const exp = bin.slice(1, 9);
    const mant = bin.slice(9);
    const e=parseInt(exp,2), f=parseInt(mant,2); const expVal=e-127; const category=e===255?(f?'NaN':'Infinito'):e===0?(f?'Subnormal: expoente -126, sem 1 implícito':'Zero com sinal'):'Normal: expoente '+expVal;

    document.getElementById('ieee-sign').textContent = sign + (sign === '1' ? ' (-)' : ' (+)');
    document.getElementById('ieee-exp').textContent = `${exp} (${category})`;
    document.getElementById('ieee-mant').textContent = mant;
    document.getElementById('ieee-hex').textContent = '0x' + u32.toString(16).toUpperCase().padStart(8, '0');
  };

  window.switchM1Tab = function(tab) {
    document.getElementById('m1-tab-int').style.display = tab === 'int' ? 'block' : 'none';
    document.getElementById('m1-tab-flt').style.display = tab === 'flt' ? 'block' : 'none';
    document.getElementById('btn-tab-int').classList.toggle('active', tab === 'int');
    document.getElementById('btn-tab-flt').classList.toggle('active', tab === 'flt');
  };

  renderInt();
  window.updateIEEE();
};

// ==================== MODULO 2: Bancada de Portas Logicas ====================
window.initMod2Sim = function() {
  let a = 0, b = 0, gate = 'AND';
  const evalGate = (g, x, y) => {
    switch (g) {
      case 'AND': return x & y;
      case 'OR': return x | y;
      case 'XOR': return x ^ y;
      case 'NAND': return (x & y) ? 0 : 1;
      case 'NOR': return (x | y) ? 0 : 1;
      case 'NOT': return x ? 0 : 1;
    }
    return 0;
  };

  window.setM2Gate = function(g) { gate = g; render(); };
  window.toggleM2A = function() { a = a ? 0 : 1; render(); };
  window.toggleM2B = function() { b = b ? 0 : 1; render(); };

  function render() {
    const out = evalGate(gate, a, b);
    const btnA = document.getElementById('m2-a');
    const btnB = document.getElementById('m2-b');
    if (!btnA) return;
    btnA.textContent = a; btnA.className = 'bit-btn' + (a ? ' on' : '');
    btnB.textContent = b; btnB.className = 'bit-btn' + (b ? ' on' : '');
    btnB.style.opacity = gate === 'NOT' ? '0.35' : '1'; btnB.disabled=gate==='NOT';
    document.getElementById('m2-out').textContent = out;
    document.getElementById('m2-out').style.color = out ? 'var(--primary)' : 'var(--text-muted)';

    const tbody = document.getElementById('m2-tt');
    tbody.innerHTML = '';
    const combos = gate === 'NOT' ? [[0, 0], [1, 0]] : [[0, 0], [0, 1], [1, 0], [1, 1]];
    combos.forEach(([x, y]) => {
      const r = evalGate(gate, x, y);
      const active = (x === a && (gate === 'NOT' || y === b));
      const tr = document.createElement('tr');
      if (active) tr.style.background = 'var(--primary-soft)';
      tr.innerHTML = `<td><code>${x}</code></td><td><code>${gate === 'NOT' ? '-' : y}</code></td><td><strong><code>${r}</code></strong></td>`;
      tbody.appendChild(tr);
    });
  }
  render();
};

// ==================== MODULO 3: Chaveamento Transistor ====================
window.initMod3Sim = function() {
  window.updateM3 = function() {
    const slider = document.getElementById('m3-vin');
    if (!slider) return;
    const vin = parseFloat(slider.value);
    const conducting = vin >= 2.5;
    const vout = conducting ? 0.2 : 5.0;
    document.getElementById('m3-vin-lbl').textContent = vin.toFixed(1) + ' V';
    document.getElementById('m3-state').innerHTML = conducting
      ? '<span class="badge-ok">CONDUÇÃO IDEAL (chave fechada)</span>'
      : '<span class="badge-err">CORTE (Chave Aberta)</span>';
    document.getElementById('m3-vout').textContent = `${vout.toFixed(1)} V (${conducting ? '0 Logico' : '1 Logico'})`;
    const wire = document.getElementById('m3-svg-out');
    if (wire) wire.setAttribute('stroke', conducting ? '#94a3b8' : '#2563eb');
  };
  window.updateM3();
};

// ==================== MODULO 4: MUX 4:1 e Decodificador 3:8 ====================
window.initMod4Sim = function() {
  window.updateM4 = function() {
    const sel = document.getElementById('m4-sel');
    if (!sel) return;
    const s = parseInt(sel.value, 10);
    const inputs = ['D0 (0101)', 'D1 (1010)', 'D2 (1100)', 'D3 (0011)'];
    document.getElementById('m4-mux-out').textContent = inputs[s];

    const dec = parseInt(document.getElementById('m4-dec').value, 10);
    const cont = document.getElementById('m4-dec-out');
    cont.innerHTML = '';
    for (let i = 0; i < 8; i++) {
      const sp = document.createElement('span');
      sp.className = 'bit-btn' + (i === dec ? ' on' : '');
      sp.style.width = '44px'; sp.style.height = '44px'; sp.style.fontSize = '0.9rem';
      sp.innerHTML = `Y${i}`;
      cont.appendChild(sp);
    }
  };
  window.updateM4();
};

// ==================== MODULO 5: ULA 1-bit <-> 32-bit ====================
window.initMod5Sim = function() {
  let zoomIn = false;
  window.toggleM5Zoom = function() {
    zoomIn = !zoomIn;
    document.getElementById('m5-view-32').style.display = zoomIn ? 'none' : 'block';
    document.getElementById('m5-view-1').style.display = zoomIn ? 'block' : 'none';
    document.getElementById('m5-zoom-btn').textContent = zoomIn ? 'Fechar Capsula (ULA 32-bit)' : 'Abrir Capsula (Ver Fatia 1-bit)';
  };
  window.updateM5 = function() {
    const a = parseInt(document.getElementById('m5-a').value, 10) || 0;
    const b = parseInt(document.getElementById('m5-b').value, 10) || 0;
    const op = document.getElementById('m5-op').value;
    let res = 0;
    if (op === 'ADD') res = (a + b) | 0;
    if (op === 'SUB') res = (a - b) | 0;
    if (op === 'AND') res = a & b;
    if (op === 'OR')  res = a | b;
    if (op === 'XOR') res = a ^ b;
    document.getElementById('m5-res').textContent = `${res} (0x${(res >>> 0).toString(16).toUpperCase().padStart(8, '0')})`;
    document.getElementById('m5-zero').textContent = res === 0 ? '1 (Zero!)' : '0';
  };
  window.updateM5();
};

// ==================== MODULO 6: Clock e Mini-RAM 4x4 ====================
window.initMod6Sim = function() {
  const ram = [0, 5, 10, 15];
  let q = 0;
  window.pulseM6Clock = function() {
    const d = parseInt(document.getElementById('m6-d').value, 10);
    q = d;
    document.getElementById('m6-q').textContent = q;
  };
  window.writeM6Ram = function() {
    const addr = parseInt(document.getElementById('m6-addr').value, 10);
    const val = Math.max(0, Math.min(15, parseInt(document.getElementById('m6-val').value, 10) || 0));
    ram[addr] = val;
    renderRam();
  };
  function renderRam() {
    const el = document.getElementById('m6-ram-view');
    if (!el) return;
    el.innerHTML = ram.map((v, i) =>
      `<div class="readout"><div class="readout-label">End. ${i.toString(2).padStart(2,'0')}</div><div class="readout-val">${v.toString(2).padStart(4,'0')} (${v})</div></div>`
    ).join('');
  }
  renderRam();
};

// ==================== MODULO 7: Simulador RV32I Monociclo ====================
window.initMod7Sim = function() {
  const prog = [
    { asm: 'addi x1, x0, 5',   op: 'ADDI', rd: 1, rs1: 0, imm: 5 },
    { asm: 'addi x2, x0, 7',   op: 'ADDI', rd: 2, rs1: 0, imm: 7 },
    { asm: 'add  x3, x1, x2',  op: 'ADD',  rd: 3, rs1: 1, rs2: 2 },
    { asm: 'sub  x4, x3, x1',  op: 'SUB',  rd: 4, rs1: 3, rs2: 1 },
    { asm: 'xor  x5, x3, x4',  op: 'XOR',  rd: 5, rs1: 3, rs2: 4 },
    { asm: 'sw   x3, 0(x0)',   op: 'SW',   rs1: 0, rs2: 3, imm: 0 },
    { asm: 'lw   x6, 0(x0)',   op: 'LW',   rd: 6, rs1: 0, imm: 0 }
  ];
  let regs = Array(32).fill(0);
  let mem = { 0: 0 };
  let pc = 0;

  function render() {
    const pEl = document.getElementById('m7-prog');
    if (!pEl) return;
    pEl.innerHTML = prog.map((inst, idx) =>
      `<div style="padding:0.35rem 0.6rem;border-radius:6px;font-family:var(--font-mono);${idx === pc ? 'background:var(--primary);color:#fff;font-weight:700;' : ''}">${(idx*4).toString().padStart(2,'0')}: ${inst.asm}</div>`
    ).join('');
    document.getElementById('m7-pc').textContent = pc * 4;
    document.getElementById('m7-regs').innerHTML = regs.map((v, i) =>
      `<div class="readout"><div class="readout-label">x${i}</div><div class="readout-val">${v}</div></div>`
    ).join('');
    document.getElementById('m7-mem').textContent = `RAM[0] = ${mem[0]}`;
  }

  window.stepM7 = function() {
    if (pc >= prog.length) return;
    const ins = prog[pc];
    if (ins.op === 'ADDI' && ins.rd !== 0) regs[ins.rd] = (regs[ins.rs1] + ins.imm) | 0;
    if (ins.op === 'ADD'  && ins.rd !== 0) regs[ins.rd] = (regs[ins.rs1] + regs[ins.rs2]) | 0;
    if (ins.op === 'SUB'  && ins.rd !== 0) regs[ins.rd] = (regs[ins.rs1] - regs[ins.rs2]) | 0;
    if (ins.op === 'XOR'  && ins.rd !== 0) regs[ins.rd] = regs[ins.rs1] ^ regs[ins.rs2];
    if (ins.op === 'SW') mem[regs[ins.rs1] + ins.imm] = regs[ins.rs2];
    if (ins.op === 'LW' && ins.rd !== 0) regs[ins.rd] = mem[regs[ins.rs1] + ins.imm] || 0;
    pc++;
    render();
  };

  window.resetM7 = function() {
    regs = Array(32).fill(0);
    mem = { 0: 0 };
    pc = 0;
    render();
  };
  render();
};

// ==================== MODULO 8: Pipeline de 5 Estagios ====================
window.initMod8Sim = function() {
  let cycle = 1;
  const insts = ['addi x1, x0, 5', 'addi x2, x0, 7', 'add x3, x1, x2', 'sw x3, 0(x0)'];
  const stages = ['IF', 'ID', 'EX', 'MEM', 'WB'];

  function render() {
    const tbody = document.getElementById('m8-pipe');
    if (!tbody) return;
    document.getElementById('m8-cycle').textContent = cycle;
    tbody.innerHTML = '';
    insts.forEach((ins, idx) => {
      const tr = document.createElement('tr');
      let cells = `<td><code>${ins}</code></td>`;
      for (let c = 1; c <= 8; c++) {
        const stIdx = c - idx - 1;
        if (c <= cycle && stIdx >= 0 && stIdx < 5) {
          const st = stages[stIdx];
          cells += `<td class="stage-${st}">${ins.startsWith('sw ')&&st==='WB'?'— (sem escrita)':st}</td>`;
        } else {
          cells += `<td></td>`;
        }
      }
      tr.innerHTML = cells;
      tbody.appendChild(tr);
    });
  }

  window.stepM8 = function() { if (cycle < 8) cycle++; render(); };
  window.resetM8 = function() { cycle = 1; render(); };
  render();
};
