(function(scope){
  'use strict';
  const math=typeof module!=='undefined'&&module.exports?require('./modelos.js'):scope.AMCModels;
  const names=['LDI','MOV','ADD','SUB','AND','OR','XOR','NOT'];
  function decode(byte){
    if(!Number.isInteger(byte)||byte<0||byte>255)throw new RangeError('A instrução deve ser um byte de 0 a 255.');
    const opcode=byte>>>5,dest=byte>>>3&3,source=byte>>>1&3,immediate=byte&7;
    if(opcode!==0&&(byte&1)!==0)throw new Error('O bit reservado deve ser 0.');
    return{byte,opcode,name:names[opcode],dest,source:opcode===0?null:source,immediate:opcode===0?immediate:null,
      assembly:opcode===0?`LDI R${dest}, ${immediate}`:`${names[opcode]} R${dest}, R${source}`,
      fields:opcode===0?[['opcode',opcode,3],['destino',dest,2],['constante',immediate,3]]:[['opcode',opcode,3],['destino',dest,2],['origem',source,2],['reservado',0,1]]};
  }
  function assemble(source){
    const rows=[];
    String(source).split(/\r?\n/).forEach((line,i)=>{
      const text=line.replace(/[;#].*$/,'').trim().toUpperCase();if(!text)return;
      const match=text.match(/^(LDI|MOV|ADD|SUB|AND|OR|XOR|NOT)\s+R([0-3])\s*,\s*(\d+|R[0-3])$/);
      if(!match)throw new Error('Linha '+(i+1)+': use LDI R0, 5 ou uma das operações MOV, ADD, SUB, AND, OR, XOR, NOT com dois registradores de R0 a R3.');
      const opcode=names.indexOf(match[1]),dest=Number(match[2]);let byte;
      if(opcode===0){if(!/^\d+$/.test(match[3])||Number(match[3])>7)throw new Error('Linha '+(i+1)+': LDI aceita constante inteira de 0 a 7.');byte=dest<<3|Number(match[3]);}
      else{if(!/^R[0-3]$/.test(match[3]))throw new Error('Linha '+(i+1)+': esta operação precisa de um registrador de origem.');byte=opcode<<5|dest<<3|Number(match[3][1])<<1;}
      rows.push({...decode(byte),line:i+1,address:rows.length});
      if(rows.length>256)throw new Error('O programa pode ter no máximo 256 instruções de um byte.');
    });
    if(!rows.length)throw new Error('Escreva pelo menos uma instrução.');
    return rows;
  }
  function initial(code){
    if(!Array.isArray(code)||!code.length||code.length>256)throw new Error('Carregue de 1 a 256 bytes.');code.forEach(decode);
    return{code:[...code],pc:0,ir:null,phase:0,lastPhase:null,regs:[0,0,0,0],flags:{c:null,z:null,n:null,v:null},latch:{},completed:0,finished:false,message:'Programa carregado. R0 a R3 começam em 000. Próxima etapa: busca.'};
  }
  function step(before){
    const s=JSON.parse(JSON.stringify(before));if(s.finished)return s;
    switch(s.phase){
      case 0:s.ir=s.code[s.pc];s.latch={address:s.pc};s.message='Busca: PC='+s.pc+' → memória de programa → IR='+s.ir.toString(2).padStart(8,'0')+'. Registradores preservados.';break;
      case 1:{const instruction=decode(s.ir);s.latch={...s.latch,instruction,a:s.regs[instruction.dest],b:instruction.source===null?null:s.regs[instruction.source]};s.message='Decodificação: '+instruction.assembly+'. '+(instruction.opcode===0?'Constante de três bits: '+instruction.immediate+'.':'Destino atual='+s.latch.a+'; origem='+s.latch.b+'.')+' Nenhuma escrita ainda.';break;}
      case 2:{const x=s.latch,ins=x.instruction;
        if(ins.opcode===0){x.result=ins.immediate;x.path='constante de três bits → destino';}
        else if(ins.opcode===1){x.result=x.b;x.path='registrador de origem → destino';}
        else if(ins.opcode===2||ins.opcode===3){const r=math.addBits(x.a,x.b,3,ins.opcode===3);x.result=r.result;x.pendingFlags={c:r.carry,z:r.zero,n:r.negative,v:r.overflow};x.trace=r.trace;x.path=ins.opcode===2?'destino + origem → ULA → destino':'destino + NOT origem + 1 → ULA → destino';}
        else{const values={4:x.a&x.b,5:x.a|x.b,6:x.a^x.b,7:(~x.b)&7};x.result=values[ins.opcode];x.pendingFlags={c:null,z:Number(x.result===0),n:x.result>>>2&1,v:null};x.path=ins.opcode===7?'NOT origem (três bits) → destino':ins.name+' entre destino e origem → destino';}
        s.message='Execução: '+x.path+'. Resultado preparado: '+x.result+' ('+x.result.toString(2).padStart(3,'0')+'). O banco ainda não foi alterado.';break;}
      case 3:{const x=s.latch,dest=x.instruction.dest,old=s.regs[dest];s.regs[dest]=x.result;if(x.pendingFlags)s.flags={...x.pendingFlags};s.completed++;s.pc=(s.pc+1)&255;s.finished=s.completed===s.code.length;
        s.message='Gravação: R'+dest+' muda de '+old+' para '+x.result+'. '+(x.pendingFlags?'Flags atualizadas conforme a operação.':'Flags preservadas.')+' PC='+s.pc+'.'+(s.finished?' Fim do programa carregado: encerramento externo, sem instrução HALT.':'');break;}
    }
    s.lastPhase=s.phase;s.phase=(s.phase+1)%4;return s;
  }
  const api={names,decode,assemble,initial,step};
  if(typeof module!=='undefined'&&module.exports)module.exports=api;else scope.AMCCPU3=api;
})(typeof window!=='undefined'?window:globalThis);
