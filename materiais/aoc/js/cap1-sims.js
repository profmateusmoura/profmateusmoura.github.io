/* Laboratorio Interativo Completo - Capitulo 1 (6 Simulacoes) */

document.addEventListener('DOMContentLoaded', () => {
  initLab11_Noise();
  initLab12_Odometer();
  initLab13_Xray();
  initLab14_ModularAdder();
  initLab15_SignedWheel();
  initLab16_IEEE754();
});

// =========================================================================
// LAB 1.1: Margem de Ruido (Base 10 vs Base 2)
// =========================================================================
function initLab11_Noise() {
  const slider = document.getElementById('lab11-noise');
  const btnReseed = document.getElementById('lab11-reseed');
  if (!slider) return;

  let seedOffsets = Array.from({ length: 40 }, () => (Math.random() * 2 - 1));

  function draw() {
    const noiseAmp = parseFloat(slider.value);
    document.getElementById('lab11-noise-val').textContent = `±${noiseAmp.toFixed(2)} V`;

    // Target signals: Decimal digit 6 (3.0V) vs Binary 1 (4.5V) and 0 (0.5V)
    const targetDec = 6; // 3.0V (0.5V per digit: 0->0.25, 1->0.75 ... 6->3.25V)
    const idealDecV = targetDec * 0.5 + 0.25;

    const svgDec = document.getElementById('lab11-svg-dec');
    const svgBin = document.getElementById('lab11-svg-bin');

    const W = 380, H = 170;
    const vToY = (v) => H - 15 - (Math.max(0, Math.min(5, v)) / 5) * (H - 30);

    // Draw Base 10 bands
    let decHTML = '';
    for (let d = 0; d < 10; d++) {
      const yTop = vToY((d + 1) * 0.5);
      const yBot = vToY(d * 0.5);
      decHTML += `<rect x="35" y="${yTop}" width="${W - 45}" height="${yBot - yTop}" fill="${d % 2 === 0 ? 'rgba(148,163,184,0.12)' : 'rgba(148,163,184,0.04)'}" stroke="rgba(148,163,184,0.25)" stroke-width="0.5"/>`;
      decHTML += `<text x="12" y="${(yTop + yBot) / 2 + 3}" font-size="9" fill="currentColor" font-family="monospace">${d}</text>`;
    }

    let ptsDec = [];
    let decErrors = 0;
    for (let i = 0; i < seedOffsets.length; i++) {
      const x = 35 + (i / (seedOffsets.length - 1)) * (W - 45);
      const v = Math.max(0, Math.min(4.99, idealDecV + seedOffsets[i] * noiseAmp));
      const readDigit = Math.min(9, Math.floor(v / 0.5));
      if (readDigit !== targetDec) decErrors++;
      ptsDec.push(`${x.toFixed(1)},${vToY(v).toFixed(1)}`);
    }
    decHTML += `<polyline points="${ptsDec.join(' ')}" fill="none" stroke="${decErrors > 0 ? '#dc2626' : '#16a34a'}" stroke-width="2.5"/>`;
    svgDec.innerHTML = decHTML;

    // Draw Base 2 bands (0: 0..1.5V, Forbidden: 1.5..3.5V, 1: 3.5..5.0V)
    let binHTML = '';
    const y5 = vToY(5), y35 = vToY(3.5), y15 = vToY(1.5), y0 = vToY(0);
    binHTML += `<rect x="35" y="${y5}" width="${W - 45}" height="${y35 - y5}" fill="rgba(37,99,235,0.14)"/>`;
    binHTML += `<rect x="35" y="${y35}" width="${W - 45}" height="${y15 - y35}" fill="rgba(217,119,6,0.12)"/>`;
    binHTML += `<rect x="35" y="${y15}" width="${W - 45}" height="${y0 - y15}" fill="rgba(148,163,184,0.16)"/>`;
    binHTML += `<text x="6" y="${(y5 + y35) / 2 + 3}" font-size="10" font-weight="bold" fill="#2563eb" font-family="monospace">1</text>`;
    binHTML += `<text x="42" y="${(y35 + y15) / 2 + 3}" font-size="10" fill="#d97706" font-family="monospace">ZONA PROIBIDA (1.5V – 3.5V)</text>`;
    binHTML += `<text x="6" y="${(y15 + y0) / 2 + 3}" font-size="10" font-weight="bold" fill="#64748b" font-family="monospace">0</text>`;

    let ptsBin = [];
    let binErrors = 0;
    for (let i = 0; i < seedOffsets.length; i++) {
      const x = 35 + (i / (seedOffsets.length - 1)) * (W - 45);
      const targetBit = i < 20 ? 1 : 0;
      const idealBinV = targetBit === 1 ? 4.6 : 0.4;
      const v = Math.max(0, Math.min(5, idealBinV + seedOffsets[i] * noiseAmp));
      const readBit = v >= 3.5 ? 1 : (v <= 1.5 ? 0 : -1);
      if (readBit !== targetBit) binErrors++;
      ptsBin.push(`${x.toFixed(1)},${vToY(v).toFixed(1)}`);
    }
    binHTML += `<polyline points="${ptsBin.join(' ')}" fill="none" stroke="${binErrors > 0 ? '#dc2626' : '#16a34a'}" stroke-width="2.5"/>`;
    svgBin.innerHTML = binHTML;

    document.getElementById('lab11-dec-status').innerHTML = decErrors > 0
      ? `<span class="badge-err">CORROMPIDO (${decErrors}/40 amostras erradas)</span>`
      : `<span class="badge-ok">ÍNTEGRO (Dígito 6 lido sem erro)</span>`;
    document.getElementById('lab11-bin-status').innerHTML = binErrors > 0
      ? `<span class="badge-err">ZONA PROIBIDA (${binErrors}/40 falhas)</span>`
      : `<span class="badge-ok">ÍNTEGRO (100% imune a este ruído)</span>`;
  }

  slider.addEventListener('input', draw);
  btnReseed.addEventListener('click', () => {
    seedOffsets = Array.from({ length: 40 }, () => (Math.random() * 2 - 1));
    draw();
  });
  draw();
}

// =========================================================================
// LAB 1.2: Hodometro Sincronizado Multi-Base
// =========================================================================
function initLab12_Odometer() {
  let val = 0;
  let prevDec = '000', prevBin = '00000000', prevHex = '00';
  let timer = null;

  function render() {
    const decStr = val.toString(10).padStart(3, '0');
    const binStr = val.toString(2).padStart(8, '0');
    const hexStr = val.toString(16).toUpperCase().padStart(2, '0');

    const makeWheels = (str, prev) => str.split('').map((ch, idx) =>
      `<div class="wheel ${ch !== prev[idx] ? 'carry-flash' : ''}">${ch}</div>`
    ).join('');

    document.getElementById('lab12-dec').innerHTML = makeWheels(decStr, prevDec);
    document.getElementById('lab12-bin').innerHTML = makeWheels(binStr.slice(0, 4), prevBin.slice(0, 4)) +
      `<div style="width:10px"></div>` + makeWheels(binStr.slice(4), prevBin.slice(4));
    document.getElementById('lab12-hex').innerHTML = makeWheels(hexStr, prevHex);

    prevDec = decStr; prevBin = binStr; prevHex = hexStr;
  }

  window.lab12Step = (delta) => {
    val = (val + delta + 256) % 256;
    render();
  };
  window.lab12Reset = () => {
    if (timer) { clearInterval(timer); timer = null; document.getElementById('lab12-auto').textContent = 'Auto ▶'; }
    val = 0; render();
  };
  window.lab12ToggleAuto = () => {
    const btn = document.getElementById('lab12-auto');
    if (timer) {
      clearInterval(timer); timer = null; btn.textContent = 'Auto ▶';
    } else {
      btn.textContent = 'Pausar ⏸';
      timer = setInterval(() => {if(!document.hidden)window.lab12Step(1);}, 420);
    }
  };
  render();
}

// =========================================================================
// LAB 1.3: Conversor Raio-X Passo a Passo (Inteiro + Fracao + Dizima)
// =========================================================================
function initLab13_Xray() {
  const inp = document.getElementById('lab13-in');
  if (!inp) return;

  window.runLab13 = () => {
    const raw = parseFloat(inp.value);
    if (!Number.isFinite(raw) || raw < 0 || raw > Number.MAX_SAFE_INTEGER) {document.getElementById('lab13-res').textContent='Use um decimal finito não negativo até 2^53−1.'; return;}

    const intPart = Math.floor(raw);
    let fracPart = Number((raw - intPart).toFixed(10));

    // Integer divisions
    const intSteps = [];
    let q = intPart;
    const intBits = [];
    if (q === 0) {
      intSteps.push('0 ÷ 2 = 0, resto 0');
      intBits.push(0);
    } else {
      while (q > 0) {
        const r = q % 2;
        const nextQ = Math.floor(q / 2);
        intSteps.push(`${q} ÷ 2 = ${nextQ}  |  resto = ${r}`);
        intBits.unshift(r);
        q = nextQ;
      }
    }

    // Fractional multiplications
    const fracSteps = [];
    const fracBits = [];
    const seen = new Map();
    let isRepeating = false;
    let f = fracPart;
    for (let step = 0; step < 12 && f > 1e-10; step++) {
      const key = f.toFixed(6);
      if (seen.has(key)) {
        fracSteps.push({ text: `Resto ${key} repetiu (igual ao passo ${seen.get(key) + 1}) → DÍZIMA PERIÓDICA BINÁRIA!`, repeat: true });
        isRepeating = true;
        break;
      }
      seen.set(key, step);
      const prod = Number((f * 2).toFixed(10));
      const bit = prod >= 1 ? 1 : 0;
      const nextF = Number((prod - bit).toFixed(10));
      fracSteps.push({ text: `${f.toFixed(4)} × 2 = ${prod.toFixed(4)}  →  bit = ${bit} (sobra ${nextF.toFixed(4)})`, repeat: false });
      fracBits.push(bit);
      f = nextF;
    }

    const intStr = intBits.join('');
    const fracStr = fracBits.length ? ',' + fracBits.join('') + (isRepeating ? '...' : '') : '';
    document.getElementById('lab13-res').textContent = intStr + fracStr + '₂';

    document.getElementById('lab13-int-steps').innerHTML =
      intSteps.map((s, i) => `<div class="step-row">${i + 1}. ${s}</div>`).join('') +
      `<div class="step-row" style="color:var(--primary);font-weight:700">↑ Ler restos de baixo para cima: ${intStr}</div>`;

    document.getElementById('lab13-frac-steps').innerHTML = fracSteps.length
      ? fracSteps.map((s, i) => `<div class="step-row ${s.repeat ? 'repeat' : ''}">${i + 1}. ${s.text}</div>`).join('')
      : '<div class="step-row">Sem parte fracionária (fração = 0).</div>';
  };

  inp.addEventListener('input', window.runLab13);
  window.runLab13();
}

// =========================================================================
// LAB 1.4: Roda Modular (Sem Sinal) & Somador 4 Bits
// =========================================================================
function initLab14_ModularAdder() {
  let a = 12, b = 7;

  function render() {
    const sum = a + b;
    const res4 = sum & 0xF;
    const cout = sum > 15 ? 1 : 0;

    // Bit-by-bit carries
    const carries = [0, 0, 0, 0, 0];
    for (let i = 0; i < 4; i++) {
      const ba = (a >> i) & 1;
      const bb = (b >> i) & 1;
      carries[i + 1] = (ba + bb + carries[i]) >= 2 ? 1 : 0;
    }
    const carryLine = `  Carry:   ${carries[4]} ${carries[3]} ${carries[2]} ${carries[1]} -`;
    const aLine     = `  A (${a.toString().padStart(2,' ')}):     ${a.toString(2).padStart(4,'0').split('').join(' ')}`;
    const bLine     = `+ B (${b.toString().padStart(2,' ')}):     ${b.toString(2).padStart(4,'0').split('').join(' ')}`;
    const rLine     = `  Saída:  [${cout}] ${res4.toString(2).padStart(4,'0').split('').join(' ')}  (= ${res4})`;
    document.getElementById('lab14-calc').textContent = `${carryLine}
${aLine}
${bLine}
------------------------
${rLine}`;

    document.getElementById('lab14-ovf').innerHTML = cout
      ? `<span class="led on-err"><span class="led-dot"></span>Carry-out = 1 (OVERFLOW! ${sum} mod 16 = ${res4})</span>`
      : `<span class="led on-ok"><span class="led-dot"></span>Carry-out = 0 (Dentro do limite 0..15)</span>`;

    drawCircle('lab14-svg', a, res4, false, cout === 1);
  }

  document.getElementById('lab14-a').addEventListener('input', (e) => { a = parseInt(e.target.value, 10); document.getElementById('lab14-a-val').textContent = a; render(); });
  document.getElementById('lab14-b').addEventListener('input', (e) => { b = parseInt(e.target.value, 10); document.getElementById('lab14-b-val').textContent = b; render(); });
  render();
}

// Shared SVG Circle drawer for Labs 1.4 & 1.5
function drawCircle(svgId, startIdx, endIdx, isSigned, hasOverflow) {
  const svg = document.getElementById(svgId);
  if (!svg) return;
  const cx = 135, cy = 135, r = 98;
  let html = `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="var(--border)" stroke-width="2"/>`;

  // Overflow wall line
  if (!isSigned) {
    // Wall between 15 and 0 (top-left)
    const ang = -Math.PI / 2 - Math.PI / 16;
    const x1 = cx + (r - 18) * Math.cos(ang), y1 = cy + (r - 18) * Math.sin(ang);
    const x2 = cx + (r + 18) * Math.cos(ang), y2 = cy + (r + 18) * Math.sin(ang);
    html += `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="#dc2626" stroke-width="3" stroke-dasharray="4,2"/>`;
  } else {
    // Wall between +7 (7) and -8 (8) (bottom)
    const ang = Math.PI / 2 - Math.PI / 16;
    const x1 = cx + (r - 18) * Math.cos(ang), y1 = cy + (r - 18) * Math.sin(ang);
    const x2 = cx + (r + 18) * Math.cos(ang), y2 = cy + (r + 18) * Math.sin(ang);
    html += `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="#dc2626" stroke-width="3" stroke-dasharray="4,2"/>`;
  }

  for (let i = 0; i < 16; i++) {
    const ang = -Math.PI / 2 + (i * 2 * Math.PI) / 16;
    const x = cx + r * Math.cos(ang);
    const y = cy + r * Math.sin(ang);
    const lx = cx + (r + 22) * Math.cos(ang);
    const ly = cy + (r + 22) * Math.sin(ang);
    const label = isSigned ? (i >= 8 ? i - 16 : '+' + i) : i;
    const isEnd = i === endIdx;
    const isStart = i === startIdx;
    const fill = isEnd ? (hasOverflow ? '#dc2626' : '#1d4ed8') : (isStart ? '#0ea5e9' : 'var(--surface)');
    html += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${isEnd ? 8 : 5}" fill="${fill}" stroke="var(--text)" stroke-width="1.2"/>`;
    html += `<text x="${lx.toFixed(1)}" y="${(ly + 3).toFixed(1)}" font-size="10" text-anchor="middle" font-family="monospace" font-weight="${isEnd ? 'bold' : 'normal'}" fill="currentColor">${label}</text>`;
  }

  // Pointer to endIdx
  const endAng = -Math.PI / 2 + (endIdx * 2 * Math.PI) / 16;
  const px = cx + (r - 14) * Math.cos(endAng);
  const py = cy + (r - 14) * Math.sin(endAng);
  html += `<line x1="${cx}" y1="${cy}" x2="${px.toFixed(1)}" y2="${py.toFixed(1)}" stroke="${hasOverflow ? '#dc2626' : '#1d4ed8'}" stroke-width="3"/>`;
  html += `<circle cx="${cx}" cy="${cy}" r="5" fill="var(--text)"/>`;
  svg.innerHTML = html;
}

// =========================================================================
// LAB 1.5: Roda Com Sinal, Carry vs Signed Overflow & Extensao de Sinal
// =========================================================================
function initLab15_SignedWheel() {
  const selA = document.getElementById('lab15-a');
  const selB = document.getElementById('lab15-b');
  if (!selA) return;

  function render() {
    const sa = parseInt(selA.value, 10); // -8..+7
    const sb = parseInt(selB.value, 10);
    const ua = (sa + 16) & 0xF;
    const ub = (sb + 16) & 0xF;
    const rawSum = ua + ub;
    const ures = rawSum & 0xF;
    const sres = ures >= 8 ? ures - 16 : ures;
    const cout = rawSum > 15 ? 1 : 0;

    // Cin into MSB (bit 3)
    const lowSum = (ua & 0x7) + (ub & 0x7);
    const cinMSB = lowSum > 7 ? 1 : 0;
    const signedOvf = (cinMSB ^ cout) === 1;

    document.getElementById('lab15-a-val').textContent = `${sa >= 0 ? '+' : ''}${sa} (${ua.toString(2).padStart(4, '0')})`;
    document.getElementById('lab15-b-val').textContent = `${sb >= 0 ? '+' : ''}${sb} (${ub.toString(2).padStart(4, '0')})`;
    document.getElementById('lab15-res').textContent = `${ures.toString(2).padStart(4, '0')} (${sres >= 0 ? '+' : ''}${sres})`;

    document.getElementById('lab15-cout').innerHTML = cout
      ? `<span class="led on-warn"><span class="led-dot"></span>Carry-out = 1 (Ignorado no Compl. de 2)</span>`
      : `<span class="led"><span class="led-dot"></span>Carry-out = 0</span>`;

    document.getElementById('lab15-sovf').innerHTML = signedOvf
      ? `<span class="led on-err"><span class="led-dot"></span>SIGNED OVERFLOW! (Cin_MSB=${cinMSB} ≠ Cout=${cout})</span>`
      : `<span class="led on-ok"><span class="led-dot"></span>Sem Overflow (Cin_MSB=${cinMSB} = Cout=${cout})</span>`;

    // Sign extension of A (4 -> 8 -> 32)
    const signBit = (ua >> 3) & 1;
    const bin4 = ua.toString(2).padStart(4, '0');
    const bin8 = (signBit ? '1111' : '0000') + bin4;
    const tele = signBit ? '-128 + 64 + 32 + 16 + 8 = -8 (peso preservado!)' : '0 + 0 + 0 + 0 + 0 = 0 (positivo preservado!)';
    document.getElementById('lab15-ext').innerHTML =
      `<strong>4 bits:</strong> <code>${bin4}</code> → <strong>8 bits:</strong> <code>${bin8}</code> → <strong>32 bits:</strong> <code>${signBit ? '1111...1111' : '0000...0000'}${bin4}</code><br><small style="color:var(--text-muted)">Soma telescópica dos bits extras: ${tele}</small>`;

    drawCircle('lab15-svg', ua, ures, true, signedOvf);
  }

  selA.addEventListener('input', render);
  selB.addEventListener('input', render);
  render();
}

// =========================================================================
// LAB 1.6: Microscopio IEEE 754 (32 bits clicaveis) + Reta Real Mini-Float
// =========================================================================
function initLab16_IEEE754() {
  let u32 = 0xC15A0000; // -13.625

  function setFromFloat(val) {
    const buf = new ArrayBuffer(4);
    new DataView(buf).setFloat32(0, val, false);
    u32 = new DataView(buf).getUint32(0, false);
    render();
  }

  function render() {
    const buf = new ArrayBuffer(4);
    new DataView(buf).setUint32(0, u32, false);
    const flt = new DataView(buf).getFloat32(0, false);
    const bin = u32.toString(2).padStart(32, '0');

    const signBit = parseInt(bin[0], 10);
    const expBits = bin.slice(1, 9);
    const mantBits = bin.slice(9);
    const expRaw = parseInt(expBits, 2);
    const mantRaw = parseInt(mantBits, 2);

    const makeGroup = (cls, start, end) => {
      let s = `<div class="ieee-group ${cls}">`;
      for (let i = start; i < end; i++) {
        const b = bin[i];
        s += `<button class="ibit ${b === '1' ? 'on' : ''}" onclick="lab16ToggleBit(${31 - i})" title="Bit ${31 - i}">${b}</button>`;
      }
      return s + '</div>';
    };

    document.getElementById('lab16-bits').innerHTML =
      makeGroup('g-sign', 0, 1) + makeGroup('g-exp', 1, 9) + makeGroup('g-mant', 9, 32);

    let clsLabel = 'Normalizado';
    let formula = `(-1)^${signBit} × (1,${mantBits.slice(0, 8)}...)₂ × 2^(${expRaw - 127})`;
    if (expRaw === 0 && mantRaw === 0) {
      clsLabel = signBit ? 'Zero Negativo (-0.0)' : 'Zero Positivo (+0.0)';
      formula = signBit ? '-0.0' : '+0.0';
    } else if (expRaw === 0) {
      clsLabel = 'Subnormal (sem bit implícito)';
      formula = `(-1)^${signBit} × (0,${mantBits.slice(0, 8)}...)₂ × 2^(-126)`;
    } else if (expRaw === 255 && mantRaw === 0) {
      clsLabel = signBit ? 'Infinito Negativo (-∞)' : 'Infinito Positivo (+∞)';
      formula = signBit ? '-Infinity' : '+Infinity';
    } else if (expRaw === 255) {
      clsLabel = 'NaN (Not a Number)';
      formula = 'Operação Indefinida (NaN)';
    }

    const valStr = Object.is(flt, -0) ? '-0' : (isNaN(flt) ? 'NaN' : flt.toString());
    document.getElementById('lab16-val').textContent = valStr;
    document.getElementById('lab16-hex').textContent = '0x' + u32.toString(16).toUpperCase().padStart(8, '0');
    document.getElementById('lab16-class').textContent = clsLabel;
    document.getElementById('lab16-formula').textContent = formula;
  }

  window.lab16ToggleBit = (bitPos) => {
    u32 = (u32 ^ (1 << bitPos)) >>> 0;
    render();
  };
  window.lab16ApplyInput = () => {
    const v = parseFloat(document.getElementById('lab16-in').value);
    if (!isNaN(v)) setFromFloat(v);
  };
  window.lab16Preset = (hexVal) => {
    u32 = hexVal >>> 0;
    render();
  };

  // Draw Mini-Float 8-bit positive number line (1S + 3E bias=3 + 4M)
  const lineSvg = document.getElementById('lab16-line-svg');
  if (lineSvg) {
    const pts = [];
    for (let e = 0; e < 7; e++) { // e=7 is Inf/NaN
      for (let m = 0; m < 16; m++) {
        let v = e === 0 ? (m / 16) * Math.pow(2, -2) : (1 + m / 16) * Math.pow(2, e - 3);
        pts.push({ v, e });
      }
    }
    const maxV = 15.5;
    const W = 680, pad = 25;
    let svg = `<line x1="${pad}" y1="45" x2="${W - pad}" y2="45" stroke="var(--text-muted)" stroke-width="2"/>`;
    [0, 1, 2, 4, 8, 12, 15].forEach(tick => {
      const x = pad + (tick / maxV) * (W - 2 * pad);
      svg += `<line x1="${x}" y1="38" x2="${x}" y2="52" stroke="var(--text)" stroke-width="1.5"/>`;
      svg += `<text x="${x}" y="68" font-size="11" text-anchor="middle" font-family="monospace" fill="currentColor">${tick}</text>`;
    });
    pts.forEach(p => {
      const x = pad + (p.v / maxV) * (W - 2 * pad);
      svg += `<line x1="${x.toFixed(1)}" y1="22" x2="${x.toFixed(1)}" y2="44" stroke="${p.e === 0 ? '#d97706' : '#2563eb'}" stroke-width="1.2" opacity="0.85"/>`;
    });
    lineSvg.innerHTML = svg;
  }

  render();
}
