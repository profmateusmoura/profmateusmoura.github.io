/* Laboratorio Interativo Completo - Capitulo 7 (6 Simulacoes RV32I Monociclo) */

document.addEventListener('DOMContentLoaded', () => {
  initLab71_Dissector();
  initLab72_ImmGen();
  initLab73_Datapath();
  initLab74_ControlUnit();
  initLab75_CpuSim();
  initLab76_CriticalPath();
});

// Helper: encode RV32I instruction into 32-bit unsigned int
function encodeRV32I(op, rd, rs1, rs2, imm) {
  if (![rd,rs1,rs2].every(x=>Number.isInteger(x)&&x>=0&&x<=31)) throw new RangeError('Registradores devem estar entre x0 e x31.');
  const range=op==='BEQ'?[-4096,4094]:op==='JAL'?[-1048576,1048574]:[-2048,2047];
  if (!Number.isInteger(imm) || imm<range[0] || imm>range[1]) throw new RangeError('Imediato fora da faixa: '+range.join(' a '));
  if ((op==='BEQ'||op==='JAL')&&imm%2!==0) throw new RangeError('B/J exigem deslocamento múltiplo de dois; RV32I sem C exige alvo tomado alinhado em quatro bytes.');
  rd &= 0x1F; rs1 &= 0x1F; rs2 &= 0x1F;
  const i12 = imm & 0xFFF;
  switch (op) {
    case 'ADD':  return ((0x00 << 25) | (rs2 << 20) | (rs1 << 15) | (0x0 << 12) | (rd << 7) | 0x33) >>> 0;
    case 'SUB':  return ((0x20 << 25) | (rs2 << 20) | (rs1 << 15) | (0x0 << 12) | (rd << 7) | 0x33) >>> 0;
    case 'AND':  return ((0x00 << 25) | (rs2 << 20) | (rs1 << 15) | (0x7 << 12) | (rd << 7) | 0x33) >>> 0;
    case 'OR':   return ((0x00 << 25) | (rs2 << 20) | (rs1 << 15) | (0x6 << 12) | (rd << 7) | 0x33) >>> 0;
    case 'XOR':  return ((0x00 << 25) | (rs2 << 20) | (rs1 << 15) | (0x4 << 12) | (rd << 7) | 0x33) >>> 0;
    case 'ADDI': return ((i12 << 20) | (rs1 << 15) | (0x0 << 12) | (rd << 7) | 0x13) >>> 0;
    case 'LW':   return ((i12 << 20) | (rs1 << 15) | (0x2 << 12) | (rd << 7) | 0x03) >>> 0;
    case 'SW': {
      const hi = (i12 >> 5) & 0x7F;
      const lo = i12 & 0x1F;
      return ((hi << 25) | (rs2 << 20) | (rs1 << 15) | (0x2 << 12) | (lo << 7) | 0x23) >>> 0;
    }
    case 'BEQ': {
      const i13 = (imm & ~1) & 0x1FFF;
      const b12   = (i13 >> 12) & 1;
      const b10_5 = (i13 >> 5) & 0x3F;
      const b4_1  = (i13 >> 1) & 0xF;
      const b11   = (i13 >> 11) & 1;
      return ((b12 << 31) | (b10_5 << 25) | (rs2 << 20) | (rs1 << 15) | (0x0 << 12) | (b4_1 << 8) | (b11 << 7) | 0x63) >>> 0;
    }
    case 'JAL': {
      const i21 = (imm & ~1) & 0x1FFFFF;
      const b20    = (i21 >> 20) & 1;
      const b10_1  = (i21 >> 1) & 0x3FF;
      const b11    = (i21 >> 11) & 1;
      const b19_12 = (i21 >> 12) & 0xFF;
      return ((b20 << 31) | (b10_1 << 21) | (b11 << 20) | (b19_12 << 12) | (rd << 7) | 0x6F) >>> 0;
    }
  }
  return 0;
}

// =========================================================================
// LAB 7.1: Montador & Dissecador Binario RV32I (Assembly <-> 32 Bits)
// =========================================================================
function initLab71_Dissector() {
  const opEl = document.getElementById('lab71-op');
  if (!opEl) return;

  window.lab71Update = () => {
    const op  = document.getElementById('lab71-op').value;
    const rd  = parseInt(document.getElementById('lab71-rd').value, 10) || 0;
    const rs1 = parseInt(document.getElementById('lab71-rs1').value, 10) || 0;
    const rs2 = parseInt(document.getElementById('lab71-rs2').value, 10) || 0;
    let imm   = parseInt(document.getElementById('lab71-imm').value, 10) || 0;

    const fmtMap = { ADD:'R', SUB:'R', AND:'R', OR:'R', XOR:'R', ADDI:'I', LW:'I', SW:'S', BEQ:'B', JAL:'J' };
    const fmt = fmtMap[op];

    document.getElementById('lab71-rd').disabled  = (fmt === 'S' || fmt === 'B');
    document.getElementById('lab71-rs1').disabled = (fmt === 'J');
    document.getElementById('lab71-rs2').disabled = (fmt === 'I' || fmt === 'J');
    document.getElementById('lab71-imm').disabled = (fmt === 'R');

    try { encodeRV32I(op,rd,rs1,rs2,fmt==='R'?0:imm); }
    catch(e) {document.getElementById('lab71-asm').textContent=e.message;document.getElementById('lab71-hex').textContent='—';document.getElementById('lab71-fields').innerHTML='';return;}
    if(fmt==='R') imm=0;
    const word = encodeRV32I(op, rd, rs1, rs2, imm);
    const bin = word.toString(2).padStart(32, '0');
    const hex = '0x' + word.toString(16).toUpperCase().padStart(8, '0');

    let asm = '';
    if (fmt === 'R') asm = `${op.toLowerCase()} x${rd}, x${rs1}, x${rs2}`;
    if (op === 'ADDI') asm = `addi x${rd}, x${rs1}, ${imm}`;
    if (op === 'LW')   asm = `lw x${rd}, ${imm}(x${rs1})`;
    if (op === 'SW')   asm = `sw x${rs2}, ${imm}(x${rs1})`;
    if (op === 'BEQ')  asm = `beq x${rs1}, x${rs2}, ${imm}`;
    if (op === 'JAL')  asm = `jal x${rd}, ${imm}`;

    document.getElementById('lab71-asm').textContent = `${asm}   [Formato ${fmt}]`;
    document.getElementById('lab71-hex').textContent = hex;

    const fields = [];
    if (fmt === 'R') {
      fields.push({ cls:'f-imm', name:'funct7', bits:bin.slice(0,7),   pos:'31..25' });
      fields.push({ cls:'f-rs2', name:'rs2',    bits:bin.slice(7,12),  pos:'24..20' });
      fields.push({ cls:'f-rs1', name:'rs1',    bits:bin.slice(12,17), pos:'19..15' });
      fields.push({ cls:'f-f3',  name:'funct3', bits:bin.slice(17,20), pos:'14..12' });
      fields.push({ cls:'f-rd',  name:'rd',     bits:bin.slice(20,25), pos:'11..7' });
      fields.push({ cls:'f-op',  name:'opcode', bits:bin.slice(25,32), pos:'6..0' });
    } else if (fmt === 'I') {
      fields.push({ cls:'f-imm', name:'imm[11:0]', bits:bin.slice(0,12),  pos:'31..20' });
      fields.push({ cls:'f-rs1', name:'rs1',       bits:bin.slice(12,17), pos:'19..15' });
      fields.push({ cls:'f-f3',  name:'funct3',    bits:bin.slice(17,20), pos:'14..12' });
      fields.push({ cls:'f-rd',  name:'rd',        bits:bin.slice(20,25), pos:'11..7' });
      fields.push({ cls:'f-op',  name:'opcode',    bits:bin.slice(25,32), pos:'6..0' });
    } else if (fmt === 'S') {
      fields.push({ cls:'f-imm', name:'imm[11:5]', bits:bin.slice(0,7),   pos:'31..25' });
      fields.push({ cls:'f-rs2', name:'rs2',       bits:bin.slice(7,12),  pos:'24..20' });
      fields.push({ cls:'f-rs1', name:'rs1',       bits:bin.slice(12,17), pos:'19..15' });
      fields.push({ cls:'f-f3',  name:'funct3',    bits:bin.slice(17,20), pos:'14..12' });
      fields.push({ cls:'f-imm', name:'imm[4:0]',  bits:bin.slice(20,25), pos:'11..7' });
      fields.push({ cls:'f-op',  name:'opcode',    bits:bin.slice(25,32), pos:'6..0' });
    } else if (fmt === 'B') {
      fields.push({ cls:'f-imm', name:'imm[12|10:5]', bits:bin.slice(0,7),   pos:'31..25' });
      fields.push({ cls:'f-rs2', name:'rs2',          bits:bin.slice(7,12),  pos:'24..20' });
      fields.push({ cls:'f-rs1', name:'rs1',          bits:bin.slice(12,17), pos:'19..15' });
      fields.push({ cls:'f-f3',  name:'funct3',       bits:bin.slice(17,20), pos:'14..12' });
      fields.push({ cls:'f-imm', name:'imm[4:1|11]',  bits:bin.slice(20,25), pos:'11..7' });
      fields.push({ cls:'f-op',  name:'opcode',       bits:bin.slice(25,32), pos:'6..0' });
    } else {
      fields.push({ cls:'f-imm', name:'imm[20|10:1|11|19:12]', bits:bin.slice(0,20),  pos:'31..12' });
      fields.push({ cls:'f-rd',  name:'rd',                    bits:bin.slice(20,25), pos:'11..7' });
      fields.push({ cls:'f-op',  name:'opcode',                bits:bin.slice(25,32), pos:'6..0' });
    }

    document.getElementById('lab71-fields').innerHTML = fields.map(f =>
      `<div class="inst-field ${f.cls}">
        <div class="f-name">${f.name}</div>
        <div class="f-bits">${f.bits}</div>
        <div class="f-pos">bits ${f.pos}</div>
      </div>`
    ).join('');
  };

  window.lab71Update();
}

// =========================================================================
// LAB 7.2: Raio-X do ImmGen (Extracao de Fios + Extensao de Sinal)
// =========================================================================
function initLab72_ImmGen() {
  const fmtEl = document.getElementById('lab72-fmt');
  if (!fmtEl) return;

  window.lab72Update = () => {
    const fmt = document.getElementById('lab72-fmt').value;
    let val = parseInt(document.getElementById('lab72-val').value, 10) || 0;
    if (fmt === 'B' || fmt === 'J') val = val & ~1;
    if (fmt === 'I' || fmt === 'S') val = Math.max(-2048, Math.min(2047, val));
    if (fmt === 'B') val = Math.max(-4096, Math.min(4094, val));
    if (fmt === 'J') val = Math.max(-1048576, Math.min(1048574, val));

    document.getElementById('lab72-val').value=val;
    const sampleOp = fmt === 'I' ? 'ADDI' : (fmt === 'S' ? 'SW' : (fmt === 'B' ? 'BEQ' : 'JAL'));
    const inst = encodeRV32I(sampleOp, 1, 2, 3, val);
    const ibin = inst.toString(2).padStart(32, '0');
    const signBit = ibin[0];

    const u32 = (val >>> 0);
    const outBin = u32.toString(2).padStart(32, '0');
    const outHex = '0x' + u32.toString(16).toUpperCase().padStart(8, '0');

    let mapText = '';
    if (fmt === 'I') {
      mapText = `Inst[31] (${signBit}) repetido 20x  |  Inst[31:20] = ${ibin.slice(0,12)}`;
    } else if (fmt === 'S') {
      mapText = `Inst[31] (${signBit}) repetido 20x  |  Inst[31:25] (${ibin.slice(0,7)}) + Inst[11:7] (${ibin.slice(20,25)})`;
    } else if (fmt === 'B') {
      mapText = `Inst[31] (${signBit}) repetido 19x  |  Inst[31] (${ibin[0]}) + Inst[7] (${ibin[24]}) + Inst[30:25] (${ibin.slice(1,7)}) + Inst[11:8] (${ibin.slice(20,24)}) + 0 fixo`;
    } else {
      mapText = `Inst[31] (${signBit}) repetido 11x  |  Inst[31] (${ibin[0]}) + Inst[19:12] (${ibin.slice(12,20)}) + Inst[20] (${ibin[11]}) + Inst[30:21] (${ibin.slice(1,11)}) + 0 fixo`;
    }

    document.getElementById('lab72-map').textContent = mapText;
    document.getElementById('lab72-out-bin').textContent = outBin.match(/.{1,4}/g).join(' ');
    document.getElementById('lab72-out-dec').textContent = `${val}  (${outHex})`;
  };
  window.lab72Update();
}

// =========================================================================
// LAB 7.3: Construtor Incremental do Datapath + Mapa Vivo por Instrucao
// =========================================================================
function initLab73_Datapath() {
  let active = 'ALL';

  window.lab73Select = (mode) => {
    active = mode;
    document.querySelectorAll('#lab73-btns button').forEach(b => {
      b.classList.toggle('btn-primary', b.dataset.m === mode);
    });
    render();
  };

  function render() {
    const svg = document.getElementById('lab73-svg');
    if (!svg) return;

    // Determine which functional units are visible/highlighted
    const show = {
      fetch: true,
      rf:    ['S2','S3','S4','ALL','R','ADDI','LW','SW','BEQ','JAL'].includes(active),
      alu:   ['S2','S3','S4','ALL','R','ADDI','LW','SW','BEQ'].includes(active),
      imm:   ['S3','S4','ALL','ADDI','LW','SW','BEQ','JAL'].includes(active),
      dmem:  ['S3','S4','ALL','LW','SW'].includes(active),
      br:    ['S4','ALL','BEQ','JAL'].includes(active)
    };

    const isHi = (part) => {
      if (active === 'ALL' || active.startsWith('S')) return show[part];
      if (part === 'fetch') return true;
      if (part === 'rf')   return ['R','ADDI','LW','SW','BEQ','JAL'].includes(active);
      if (part === 'imm')  return ['ADDI','LW','SW','BEQ','JAL'].includes(active);
      if (part === 'alu')  return ['R','ADDI','LW','SW','BEQ'].includes(active);
      if (part === 'dmem') return ['LW','SW'].includes(active);
      if (part === 'br')   return ['BEQ','JAL'].includes(active);
      if (part === 'wb')   return ['R','ADDI','LW','JAL'].includes(active);
      return false;
    };

    const stBox = (p) => isHi(p) ? 'var(--primary)' : 'var(--border)';
    const flBox = (p) => isHi(p) ? 'var(--primary-soft)' : 'var(--surface)';
    const opBox = (p) => show[p] ? '1' : '0.22';
    const wCol  = (p) => isHi(p) ? '#2563eb' : '#94a3b8';

    const descMap = {
      S1:  'Etapa 1 (Fetch): PC envia endereço para IMem e somador +4 prepara o próximo endereço.',
      S2:  'Etapa 2 (Tipo R): RegFile lê rs1 e rs2 em paralelo → ULA calcula → resultado volta para rd.',
      S3:  'Etapa 3 (ADDI / LW / SW): Adiciona ImmGen, MUX ALUSrc, Memória de Dados (DMem) e MUX ResultSrc.',
      S4:  'Etapa 4 (BEQ / JAL): Adiciona Somador (PC + ImmExt), MUX PCSrc e entrada PC+4 no ResultSrc.',
      ALL: 'Datapath RV32I Monociclo Completo: todas as cápsulas integradas em 1 único ciclo de Clock.',
      R:   'Tipo R (ADD..XOR): PC → IMem → RegFile (rs1,rs2) → MUX ALUSrc=0 → ULA → MUX ResultSrc=00 → rd.',
      ADDI:'ADDI: RegFile (rs1) + ImmGen → MUX ALUSrc=1 → ULA (ADD) → MUX ResultSrc=00 → rd.',
      LW:  'LW (Load Word): ULA calcula endereço (rs1 + ImmExt) → DMem lê palavra → MUX ResultSrc=01 → rd.',
      SW:  'SW (Store Word): ULA calcula endereço (rs1 + ImmExt) → DMem grava RD2 (MemWrite=1, RegWrite=0).',
      BEQ: 'BEQ: ULA faz SUB (rs1 - rs2) → se Zero=1, PCSrc=1 escolhe PC + ImmExt no MUX do PC.',
      JAL: 'JAL: Somador calcula PC + ImmExt (PCSrc=1) e MUX ResultSrc=10 salva PC + 4 no registrador rd!'
    };
    document.getElementById('lab73-desc').textContent = descMap[active] || '';

    svg.innerHTML = `
      <!-- PC -->
      <rect x="20" y="105" width="44" height="60" rx="6" fill="${flBox('fetch')}" stroke="${stBox('fetch')}" stroke-width="2.2"/>
      <text x="42" y="139" font-size="12" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">PC</text>

      <!-- Adder +4 -->
      <rect x="85" y="20" width="70" height="36" rx="6" fill="${flBox('fetch')}" stroke="${stBox('fetch')}" stroke-width="2"/>
      <text x="120" y="42" font-size="11" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">PC + 4</text>
      <line x1="64" y1="120" x2="76" y2="120" stroke="${wCol('fetch')}" stroke-width="2.5"/>
      <line x1="76" y1="120" x2="76" y2="38" stroke="${wCol('fetch')}" stroke-width="2.5"/>
      <line x1="76" y1="38" x2="85" y2="38" stroke="${wCol('fetch')}" stroke-width="2.5"/>

      <!-- IMem -->
      <rect x="92" y="100" width="76" height="72" rx="8" fill="${flBox('fetch')}" stroke="${stBox('fetch')}" stroke-width="2.2"/>
      <text x="130" y="132" font-size="11" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">IMem</text>
      <text x="130" y="148" font-size="9" text-anchor="middle" font-family="monospace" fill="currentColor">(ROM)</text>
      <line x1="64" y1="135" x2="92" y2="135" stroke="${wCol('fetch')}" stroke-width="2.8"/>

      <!-- RegFile -->
      <g opacity="${opBox('rf')}">
        <rect x="200" y="88" width="90" height="86" rx="8" fill="${flBox('rf')}" stroke="${stBox('rf')}" stroke-width="2.2"/>
        <text x="245" y="126" font-size="11" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">RegFile</text>
        <text x="245" y="142" font-size="9" text-anchor="middle" font-family="monospace" fill="currentColor">x0..x31</text>
        <line x1="168" y1="132" x2="200" y2="132" stroke="${wCol('rf')}" stroke-width="2.8"/>
      </g>

      <!-- ImmGen -->
      <g opacity="${opBox('imm')}">
        <rect x="205" y="192" width="80" height="44" rx="8" fill="${flBox('imm')}" stroke="${stBox('imm')}" stroke-width="2.2"/>
        <text x="245" y="218" font-size="11" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">ImmGen</text>
        <polyline points="184,132 184,214 205,214" fill="none" stroke="${wCol('imm')}" stroke-width="2.4"/>
      </g>

      <!-- MUX ALUSrc -->
      <g opacity="${opBox('imm')}">
        <polygon points="315,126 340,134 340,174 315,182" fill="var(--surface)" stroke="${stBox('alu')}" stroke-width="2"/>
        <text x="327" y="158" font-size="8" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">M1</text>
        <polyline points="285,214 305,214 305,168 315,168" fill="none" stroke="${wCol('imm')}" stroke-width="2.2"/>
      </g>

      <!-- ULA 32-bit -->
      <g opacity="${opBox('alu')}">
        <polygon points="365,94 425,112 425,168 365,186 365,152 380,140 365,128" fill="${flBox('alu')}" stroke="${stBox('alu')}" stroke-width="2.2"/>
        <text x="401" y="144" font-size="11" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">ULA</text>
        <line x1="290" y1="112" x2="365" y2="112" stroke="${wCol('alu')}" stroke-width="2.8"/>
        <line x1="290" y1="146" x2="315" y2="146" stroke="${wCol('alu')}" stroke-width="2.4"/>
        <line x1="340" y1="154" x2="365" y2="154" stroke="${wCol('alu')}" stroke-width="2.8"/>
      </g>

      <!-- Adder PC + ImmExt -->
      <g opacity="${opBox('br')}">
        <rect x="355" y="20" width="90" height="36" rx="6" fill="${flBox('br')}" stroke="${stBox('br')}" stroke-width="2.2"/>
        <text x="400" y="42" font-size="10" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">PC + Imm</text>
        <polyline points="285,214 300,214 300,45 355,45" fill="none" stroke="${wCol('br')}" stroke-width="2" stroke-dasharray="4,3"/>
      </g>

      <!-- DMem (RAM) -->
      <g opacity="${opBox('dmem')}">
        <rect x="465" y="100" width="76" height="72" rx="8" fill="${flBox('dmem')}" stroke="${stBox('dmem')}" stroke-width="2.2"/>
        <text x="503" y="132" font-size="11" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">DMem</text>
        <text x="503" y="148" font-size="9" text-anchor="middle" font-family="monospace" fill="currentColor">(RAM)</text>
        <line x1="425" y1="140" x2="465" y2="140" stroke="${wCol('dmem')}" stroke-width="2.8"/>
      </g>

      <!-- MUX ResultSrc (WriteBack) -->
      <g opacity="${opBox('rf')}">
        <polygon points="570,104 598,114 598,166 570,176" fill="var(--surface)" stroke="${stBox('wb')}" stroke-width="2.2"/>
        <text x="584" y="144" font-size="8" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">M2</text>
        <line x1="541" y1="136" x2="570" y2="136" stroke="${wCol('dmem')}" stroke-width="2.4"/>
        <polyline points="445,140 445,190 555,190 555,156 570,156" fill="none" stroke="${wCol('alu')}" stroke-width="2.2"/>
        <!-- Writeback return wire -->
        <polyline points="598,140 620,140 620,252 192,252 192,158 200,158" fill="none" stroke="${wCol('wb')}" stroke-width="2.6"/>
        <text x="410" y="246" font-size="9" text-anchor="middle" font-family="monospace" fill="currentColor">WriteBack → WD3 (rd)</text>
      </g>

      <!-- MUX PCSrc -->
      <g opacity="${opBox('br')}">
        <polygon points="485,12 512,20 512,56 485,64" fill="var(--surface)" stroke="${stBox('br')}" stroke-width="2"/>
        <text x="498" y="41" font-size="8" font-weight="bold" text-anchor="middle" font-family="monospace" fill="currentColor">M3</text>
        <line x1="155" y1="28" x2="485" y2="28" stroke="${wCol('fetch')}" stroke-width="2"/>
        <line x1="445" y1="42" x2="485" y2="42" stroke="${wCol('br')}" stroke-width="2.2"/>
        <polyline points="512,38 530,38 530,6 10,6 10,135 20,135" fill="none" stroke="${wCol('fetch')}" stroke-width="2.2"/>
      </g>
    `;
  }
  render();
}

// =========================================================================
// LAB 7.4: Painel da Unidade de Controle (Main Decoder + ALU Decoder)
// =========================================================================
function initLab74_ControlUnit() {
  let zero = 1;
  const selEl = document.getElementById('lab74-inst');
  if (!selEl) return;

  window.lab74ToggleZero = () => { zero = zero ? 0 : 1; window.lab74Update(); };

  window.lab74Update = () => {
    const inst = document.getElementById('lab74-inst').value;
    const zBtn = document.getElementById('lab74-zero');
    zBtn.textContent = `Flag Zero = ${zero}`;
    zBtn.className = 'btn btn-sm ' + (zero ? 'btn-primary' : '');

    const table = {
      ADD:  { op:'0110011', rw:'1', imm:'XX', asrc:'0', mw:'0', rsrc:'00 (ULA)',  br:'0', jmp:'0', aluop:'10', aluctrl:'0010 (ADD)', why:'Lê rs1 e rs2 (ALUSrc=0), ULA soma via funct3/7 e grava em rd (RegWrite=1).' },
      SUB:  { op:'0110011', rw:'1', imm:'XX', asrc:'0', mw:'0', rsrc:'00 (ULA)',  br:'0', jmp:'0', aluop:'10', aluctrl:'0110 (SUB)', why:'funct7[5]=1 sinaliza ao ALU Decoder para acionar SUB (B_inv=1, Cin0=1).' },
      AND:  { op:'0110011', rw:'1', imm:'XX', asrc:'0', mw:'0', rsrc:'00 (ULA)',  br:'0', jmp:'0', aluop:'10', aluctrl:'0000 (AND)', why:'funct3=111 seleciona o canal AND dentro da ULA de 32 bits.' },
      OR:   { op:'0110011', rw:'1', imm:'XX', asrc:'0', mw:'0', rsrc:'00 (ULA)',  br:'0', jmp:'0', aluop:'10', aluctrl:'0001 (OR)',  why:'funct3=110 seleciona o canal OR dentro da ULA de 32 bits.' },
      XOR:  { op:'0110011', rw:'1', imm:'XX', asrc:'0', mw:'0', rsrc:'00 (ULA)',  br:'0', jmp:'0', aluop:'10', aluctrl:'0100 (XOR)', why:'funct3=100 seleciona o canal XOR dentro da ULA de 32 bits.' },
      ADDI: { op:'0010011', rw:'1', imm:'00 (I)', asrc:'1', mw:'0', rsrc:'00 (ULA)', br:'0', jmp:'0', aluop:'00', aluctrl:'0010 (ADD)', why:'ALUSrc=1 envia o imediato I-Type estendido para a ULA somar com rs1.' },
      LW:   { op:'0000011', rw:'1', imm:'00 (I)', asrc:'1', mw:'0', rsrc:'01 (RAM)', br:'0', jmp:'0', aluop:'00', aluctrl:'0010 (ADD)', why:'ULA calcula endereço (rs1+imm); ResultSrc=01 traz a palavra lida da RAM para rd.' },
      SW:   { op:'0100011', rw:'0', imm:'01 (S)', asrc:'1', mw:'1', rsrc:'XX',       br:'0', jmp:'0', aluop:'00', aluctrl:'0010 (ADD)', why:'MemWrite=1 grava RD2 na RAM; RegWrite=0 garante que nenhum registrador muda.' },
      BEQ:  { op:'1100011', rw:'0', imm:'10 (B)', asrc:'0', mw:'0', rsrc:'XX',       br:'1', jmp:'0', aluop:'01', aluctrl:'0110 (SUB)', why:'ALUOp=01 força SUB na ULA; se Zero=1, PCSrc=(Branch·Zero)+Jump desvia o PC!' },
      JAL:  { op:'1101111', rw:'1', imm:'11 (J)', asrc:'X', mw:'0', rsrc:'10 (PC+4)',br:'0', jmp:'1', aluop:'XX', aluctrl:'XXXX',       why:'Jump=1 força PCSrc=1 (salto incondicional) e ResultSrc=10 salva PC+4 em rd.' }
    };

    const row = table[inst];
    const pcSrc = ((row.br === '1' && zero === 1) || row.jmp === '1') ? '1 (PC+Imm)' : '0 (PC+4)';

    const chips = [
      ['opcode', row.op],
      ['RegWrite', row.rw],
      ['ImmSrc', row.imm],
      ['ALUSrc', row.asrc],
      ['MemWrite', row.mw],
      ['ResultSrc', row.rsrc],
      ['Branch', row.br],
      ['Jump', row.jmp],
      ['ALUOp', row.aluop],
      ['ALUControl', row.aluctrl],
      ['PCSrc', pcSrc]
    ];

    document.getElementById('lab74-grid').innerHTML = chips.map(([k, v]) => {
      const isDC = v.startsWith('X');
      const isOn = !isDC && (v === '1' || v.startsWith('1 ') || k === 'ALUControl' || k === 'opcode');
      return `<div class="ctrl-chip ${isDC ? 'c-dc' : (isOn ? 'c-on' : '')}">
        <div class="c-lbl">${k}</div>
        <div class="c-val">${v}</div>
      </div>`;
    }).join('');

    document.getElementById('lab74-why').textContent = row.why;
  };
  window.lab74Update();
}

// =========================================================================
// LAB 7.5: Simulador Completo da CPU RV32I Monociclo (3 Programas)
// =========================================================================
function initLab75_CpuSim() {
  const programs = {
    loop: [
      { asm:'addi x1, x0, 3',  op:'ADDI', rd:1, rs1:0, rs2:0, imm:3 },
      { asm:'addi x2, x0, 0',  op:'ADDI', rd:2, rs1:0, rs2:0, imm:0 },
      { asm:'addi x3, x0, 1',  op:'ADDI', rd:3, rs1:0, rs2:0, imm:1 },
      { asm:'add  x2, x2, x1', op:'ADD',  rd:2, rs1:2, rs2:1, imm:0 },
      { asm:'sub  x1, x1, x3', op:'SUB',  rd:1, rs1:1, rs2:3, imm:0 },
      { asm:'beq  x1, x0, 8',  op:'BEQ',  rd:0, rs1:1, rs2:0, imm:8 },
      { asm:'jal  x0, -12',    op:'JAL',  rd:0, rs1:0, rs2:0, imm:-12 },
      { asm:'sw   x2, 0(x0)',  op:'SW',   rd:0, rs1:0, rs2:2, imm:0 }
    ],
    logic: [
      { asm:'addi x1, x0, 12', op:'ADDI', rd:1, rs1:0, rs2:0, imm:12 },
      { asm:'addi x2, x0, 10', op:'ADDI', rd:2, rs1:0, rs2:0, imm:10 },
      { asm:'and  x3, x1, x2', op:'AND',  rd:3, rs1:1, rs2:2, imm:0 },
      { asm:'or   x4, x1, x2', op:'OR',   rd:4, rs1:1, rs2:2, imm:0 },
      { asm:'xor  x5, x1, x2', op:'XOR',  rd:5, rs1:1, rs2:2, imm:0 },
      { asm:'sw   x5, 4(x0)',  op:'SW',   rd:0, rs1:0, rs2:5, imm:4 },
      { asm:'lw   x6, 4(x0)',  op:'LW',   rd:6, rs1:0, rs2:0, imm:4 }
    ],
    jal: [
      { asm:'addi x2, x0, 15', op:'ADDI', rd:2, rs1:0, rs2:0, imm:15 },
      { asm:'jal  x1, 8',      op:'JAL',  rd:1, rs1:0, rs2:0, imm:8 },
      { asm:'addi x3, x0, 99', op:'ADDI', rd:3, rs1:0, rs2:0, imm:99 },
      { asm:'add  x4, x2, x2', op:'ADD',  rd:4, rs1:2, rs2:2, imm:0 },
      { asm:'sw   x4, 8(x0)',  op:'SW',   rd:0, rs1:0, rs2:4, imm:8 }
    ]
  };

  let curKey = 'loop';
  let regs = Array(32).fill(0);
  let ram = { 0:0, 4:0, 8:0, 12:0 };
  let pc = 0;
  let cycles = 0;
  let lastBus = 'Aguardando 1º pulso de Clock (clique em Step).';
  let runTimer = null;

  window.lab75LoadProg = (key) => {
    curKey = key;
    window.lab75Reset();
  };

  window.lab75Reset = () => {
    if (runTimer) { clearInterval(runTimer); runTimer = null; document.getElementById('lab75-run').textContent = 'Run ▶'; }
    regs = Array(32).fill(0);
    ram = { 0:0, 4:0, 8:0, 12:0 };
    pc = 0;
    cycles = 0;
    lastBus = 'CPU resetada. PC = 0x00.';
    render();
  };

  window.lab75Step = () => {
    const prog = programs[curKey];
    const idx = pc >> 2;
    if (idx < 0 || idx >= prog.length) {
      if (runTimer) { clearInterval(runTimer); runTimer = null; document.getElementById('lab75-run').textContent = 'Run ▶'; }
      lastBus = `Programa concluído em ${cycles} ciclos!`;
      render();
      return;
    }

    const ins = prog[idx];
    const srcA = regs[ins.rs1] | 0;
    const rd2  = regs[ins.rs2] | 0;
    let srcB = rd2, aluRes = 0, nextPc = pc + 4, pcSrc = 0;

    if (ins.op === 'ADDI') {
      srcB = ins.imm; aluRes = (srcA + srcB) | 0;
      if (ins.rd !== 0) regs[ins.rd] = aluRes;
    } else if (ins.op === 'ADD') {
      aluRes = (srcA + srcB) | 0;
      if (ins.rd !== 0) regs[ins.rd] = aluRes;
    } else if (ins.op === 'SUB') {
      aluRes = (srcA - srcB) | 0;
      if (ins.rd !== 0) regs[ins.rd] = aluRes;
    } else if (ins.op === 'AND') {
      aluRes = srcA & srcB;
      if (ins.rd !== 0) regs[ins.rd] = aluRes;
    } else if (ins.op === 'OR') {
      aluRes = srcA | srcB;
      if (ins.rd !== 0) regs[ins.rd] = aluRes;
    } else if (ins.op === 'XOR') {
      aluRes = srcA ^ srcB;
      if (ins.rd !== 0) regs[ins.rd] = aluRes;
    } else if (ins.op === 'SW') {
      srcB = ins.imm; aluRes = (srcA + srcB) | 0;
      ram[aluRes] = rd2;
    } else if (ins.op === 'LW') {
      srcB = ins.imm; aluRes = (srcA + srcB) | 0;
      if (ins.rd !== 0) regs[ins.rd] = ram[aluRes] || 0;
    } else if (ins.op === 'BEQ') {
      aluRes = (srcA - srcB) | 0;
      if (aluRes === 0) { nextPc = pc + ins.imm; pcSrc = 1; }
    } else if (ins.op === 'JAL') {
      if (ins.rd !== 0) regs[ins.rd] = pc + 4;
      nextPc = pc + ins.imm; pcSrc = 1;
    }

    cycles++;
    lastBus = `[Ciclo ${cycles}] ${ins.asm}  |  SrcA=${srcA}, SrcB=${srcB}, ALUResult=${aluRes}, PCSrc=${pcSrc} → Próximo PC=0x${nextPc.toString(16).toUpperCase().padStart(2,'0')}`;
    pc = nextPc;
    render();
  };

  window.lab75ToggleRun = () => {
    const btn = document.getElementById('lab75-run');
    if (runTimer) {
      clearInterval(runTimer); runTimer = null; btn.textContent = 'Run ▶';
    } else {
      btn.textContent = 'Pausar ⏸';
      runTimer = setInterval(() => {if(!document.hidden)window.lab75Step();}, 550);
    }
  };

  function render() {
    const progEl = document.getElementById('lab75-prog');
    if (!progEl) return;
    const prog = programs[curKey];
    const curIdx = pc >> 2;

    progEl.innerHTML = prog.map((ins, i) => {
      const addr = '0x' + (i * 4).toString(16).toUpperCase().padStart(2, '0');
      const hex = '0x' + encodeRV32I(ins.op, ins.rd, ins.rs1, ins.rs2, ins.imm).toString(16).toUpperCase().padStart(8, '0');
      return `<div class="cpu-prog-line ${i === curIdx ? 'pc-cur' : ''}">
        <span>${addr}: ${ins.asm}</span>
        <span style="opacity:0.8">${hex}</span>
      </div>`;
    }).join('');

    document.getElementById('lab75-pc').textContent = `0x${pc.toString(16).toUpperCase().padStart(2,'0')} (${pc})`;
    document.getElementById('lab75-cyc').textContent = cycles;
    document.getElementById('lab75-bus').textContent = lastBus;

    document.getElementById('lab75-regs').innerHTML = regs.map((v, i) =>
      `<div class="readout"><div class="readout-label">x${i}${i === 0 ? ' (GND)' : ''}</div><div class="readout-val">${v}</div></div>`
    ).join('');

    document.getElementById('lab75-ram').innerHTML = [0, 4, 8, 12].map(a =>
      `<div class="readout"><div class="readout-label">RAM[0x${a.toString(16).toUpperCase().padStart(2,'0')}]</div><div class="readout-val">${ram[a] || 0}</div></div>`
    ).join('');
  }
  render();
}

// =========================================================================
// LAB 7.6: Analisador de Caminho Critico Monociclo (ps -> MHz)
// =========================================================================
function initLab76_CriticalPath() {
  const sAlu = document.getElementById('lab76-alu');
  const sMem = document.getElementById('lab76-mem');
  if (!sAlu) return;

  function render() {
    const tAlu = parseInt(sAlu.value, 10);
    const tMem = parseInt(sMem.value, 10);
    const tPc = 30, tRf = 150, tMux = 25, tSetup = 20;

    document.getElementById('lab76-alu-v').textContent = `${tAlu} ps`;
    document.getElementById('lab76-mem-v').textContent = `${tMem} ps`;

    const tR   = tPc + tMem + tRf + tMux + tAlu + tMux + tSetup;
    const tBeq = tPc + tMem + tRf + tMux + tAlu + 20 + tMux + tSetup;
    const tSw  = tPc + tMem + tRf + tMux + tAlu + tMem;
    const tLw  = tPc + tMem + tRf + tMux + tAlu + tMem + tMux + tSetup; // Critical path!

    const tClk = tLw;
    const fMhz = (1e6 / tClk).toFixed(0);
    const fGhz = (1000 / tClk).toFixed(2);
    const wasteR = tClk - tR;

    document.getElementById('lab76-tclk').textContent = `${tClk} ps`;
    document.getElementById('lab76-fmax').textContent = `${fMhz} MHz (${fGhz} GHz)`;
    document.getElementById('lab76-waste').textContent = `${wasteR} ps ociosos em todo ADD!`;

    const rows = [
      { name: 'Tipo R (ADD/SUB)', total: tR,   segs: [['IMem', tMem, '#2563eb'], ['RF', tRf, '#d97706'], ['ULA', tAlu, '#16a34a'], ['WB', tPc+2*tMux+tSetup, '#dc2626']] },
      { name: 'BEQ (Desvio)',     total: tBeq, segs: [['IMem', tMem, '#2563eb'], ['RF', tRf, '#d97706'], ['ULA', tAlu, '#16a34a'], ['PC', tPc+2*tMux+20+tSetup, '#0ea5e9']] },
      { name: 'SW (Store Word)',  total: tSw,  segs: [['IMem', tMem, '#2563eb'], ['RF', tRf, '#d97706'], ['ULA', tAlu, '#16a34a'], ['DMem', tMem, '#9333ea']] },
      { name: 'LW (CRÍTICO!)',    total: tLw,  segs: [['IMem', tMem, '#2563eb'], ['RF', tRf, '#d97706'], ['ULA', tAlu, '#16a34a'], ['DMem', tMem, '#9333ea'], ['WB', tPc+2*tMux+tSetup, '#dc2626']] }
    ];

    document.getElementById('lab76-bars').innerHTML = rows.map(r => {
      const segsHtml = r.segs.map(([lbl, v, col]) => {
        const w = (v / tClk) * 100;
        return `<div class="tb-seg" style="width:${w.toFixed(1)}%;background:${col}" title="${lbl}: ${v} ps">${lbl}</div>`;
      }).join('');
      const idleW = ((tClk - r.total) / tClk) * 100;
      const idleHtml = idleW > 0.5 ? `<div class="tb-seg tb-idle" style="width:${idleW.toFixed(1)}%">Ocioso</div>` : '';
      return `<div class="time-bar-row">
        <div class="time-bar-hdr"><span>${r.name}</span><span>${r.total} ps / ${tClk} ps</span></div>
        <div class="time-bar-track">${segsHtml}${idleHtml}</div>
      </div>`;
    }).join('');
  }

  sAlu.addEventListener('input', render);
  sMem.addEventListener('input', render);
  render();
}
