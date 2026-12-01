(function (scope) {
  'use strict';
  const signed = (value, bits) => value & (1 << (bits - 1)) ? value - 2 ** bits : value;
  function addBits(a, b, bits, subtract = false) {
    if (!Number.isInteger(bits) || bits < 1 || bits > 8) throw new RangeError('Use de 1 a 8 bits.');
    const mask = 2 ** bits - 1;
    if (![a,b].every(x => Number.isInteger(x) && x >= 0 && x <= mask)) throw new RangeError('Operandos fora da largura.');
    let carry = Number(subtract), result = 0;
    const trace = [];
    for (let i = 0; i < bits; i++) {
      const ai = a >> i & 1, originalB = b >> i & 1, bi = originalB ^ Number(subtract), cin = carry;
      const sum = ai ^ bi ^ cin;
      carry = ai & bi | (ai ^ bi) & cin;
      result |= sum << i;
      trace.push({bit:i, a:ai, originalB, b:bi, cin, sum, cout:carry});
    }
    const sign = 1 << (bits - 1);
    const overflow = Boolean((subtract ? (a ^ b) : ~(a ^ b)) & (a ^ result) & sign);
    return {result:result & mask, carry, overflow:Number(overflow), negative:Number(Boolean(result & sign)), zero:Number(result===0), trace};
  }
  function alu(a,b,bits,operation) {
    const ar = addBits(a,b,bits,operation==='SUB'||operation==='SLT');
    let result;
    switch (operation) {
      case 'ADD': case 'SUB': return ar;
      case 'AND': result=a & b; break;
      case 'OR': result=a | b; break;
      case 'XOR': result=a ^ b; break;
      case 'SLT': result=ar.negative ^ ar.overflow; break;
      default: throw new Error('Operação não implementada.');
    }
    return {result, zero:Number(result===0), negative:result>>(bits-1)&1, carry:null, overflow:null, trace:ar.trace};
  }
  const gates = {AND:(a,b)=>a&b, OR:(a,b)=>a|b, XOR:(a,b)=>a^b, NOT:a=>a^1,
    NAND:(a,b)=>(a&b)^1, NOR:(a,b)=>(a|b)^1, XNOR:(a,b)=>(a^b)^1};
  function float32(value) {
    const data=new DataView(new ArrayBuffer(4)); data.setFloat32(0,value,false);
    const raw=data.getUint32(0,false), bits=raw.toString(2).padStart(32,'0');
    const sign=raw>>>31, exponent=raw>>>23&255, fraction=raw&0x7fffff;
    const category=exponent===255?(fraction?'NaN':'infinito'):exponent===0?(fraction?'subnormal':'zero'):'normal';
    return {raw,bits,sign,exponent,fraction,category,value:data.getFloat32(0,false)};
  }
  const program=[
    {text:'addiu $t0, $zero, 5',op:'ADDIU',dst:'t0',a:'zero',imm:5},
    {text:'addiu $t1, $zero, 3',op:'ADDIU',dst:'t1',a:'zero',imm:3},
    {text:'addu $t2, $t0, $t1',op:'ADDU',dst:'t2',a:'t0',b:'t1'},
    {text:'sw $t2, 0($zero)',op:'SW',a:'zero',b:'t2',imm:0},
    {text:'lw $t3, 0($zero)',op:'LW',dst:'t3',a:'zero',imm:0},
    {text:'beq $t2, $t3, 1',op:'BEQ',a:'t2',b:'t3',imm:1},
    {text:'addiu $t0, $zero, 99',op:'ADDIU',dst:'t0',a:'zero',imm:99},
    {text:'addiu $t1, $zero, 1',op:'ADDIU',dst:'t1',a:'zero',imm:1}
  ];
  function cpuInitial() {return {pc:0,phase:0,regs:{zero:0,t0:0,t1:0,t2:0,t3:0},memory:[0,0,0,0],latch:{},message:'PC=0. A próxima ação é buscar a instrução.',halted:false};}
  function cpuStep(before) {
    const s=JSON.parse(JSON.stringify(before));
    if (s.halted) return s;
    const ins=program[s.pc/4];
    if(!ins) {s.halted=true;s.message='Fim do programa didático.';return s;}
    const r=s.regs, x=s.latch;
    switch(s.phase) {
      case 0: s.latch={text:ins.text};s.message='Busca: memória de instruções entrega '+ins.text+' no endereço '+s.pc+'.'; break;
      case 1: x.a=r[ins.a];x.b=ins.b?r[ins.b]:0;x.imm=ins.imm||0;s.message='Decodificação: fonte A='+x.a+', fonte B='+x.b+', imediato='+x.imm+'. Nenhuma escrita.'; break;
      case 2:
        x.result=ins.op==='ADDU'?(x.a+x.b)>>>0:ins.op==='BEQ'?(x.a-x.b)>>>0:(x.a+x.imm)>>>0;
        x.nextPC=s.pc+4;
        if(ins.op==='BEQ'&&x.a===x.b)x.nextPC=s.pc+4+x.imm*4;
        s.message='Execução: '+(ins.op==='BEQ'?'comparação '+x.a+' = '+x.b+'; próximo PC preparado: '+x.nextPC:((ins.op==='LW'||ins.op==='SW')?'endereço efetivo = ':'resultado da ULA = ')+x.result)+'.';break;
      case 3:
        if(ins.op==='SW'){s.memory[x.result/4]=x.b;s.message='Memória: palavra no endereço '+x.result+' recebe '+x.b+'. Registradores preservados.';}
        else if(ins.op==='LW'){x.loaded=s.memory[x.result/4];s.message='Memória: leitura no endereço '+x.result+' entrega '+x.loaded+'.';}
        else s.message='Memória de dados não é acessada por esta instrução.';
        break;
      case 4:
        if(ins.dst)r[ins.dst]=ins.op==='LW'?x.loaded:x.result;
        r.zero=0;s.pc=x.nextPC;s.message='Escrita: '+(ins.dst?'$'+ins.dst+' recebe '+r[ins.dst]+'. ':'nenhum registrador geral é alterado. ')+'PC recebe '+s.pc+'.';
        if(!program[s.pc/4]){s.halted=true;s.message+=' Fim do programa didático.';}
        break;
    }
    s.phase=(s.phase+1)%5;
    return s;
  }
  const api={signed,addBits,alu,gates,float32,program,cpuInitial,cpuStep};
  if(typeof module!=='undefined'&&module.exports)module.exports=api;
  else scope.AMCModels=api;
})(typeof window!=='undefined'?window:globalThis);
