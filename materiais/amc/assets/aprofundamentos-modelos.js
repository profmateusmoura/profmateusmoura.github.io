(function(scope){
  'use strict';
  function sorobanDigits(value,columns=5){
    if(!Number.isInteger(columns)||columns<1||columns>9||!Number.isInteger(value)||value<0||value>=10**columns)throw new RangeError('Número fora das ordens do soroban.');
    return String(value).padStart(columns,'0').split('').map(Number);
  }
  function sorobanValue(digits){
    if(!Array.isArray(digits)||!digits.length||digits.some(d=>!Number.isInteger(d)||d<0||d>9))throw new RangeError('Cada ordem deve conter um dígito de 0 a 9.');
    return digits.reduce((value,d)=>value*10+d,0);
  }
  function moveBead(digits,column,kind,index=0){
    sorobanValue(digits);
    if(!Number.isInteger(column)||column<0||column>=digits.length)throw new RangeError('Ordem inválida.');
    const next=[...digits],d=digits[column],upper=d>=5,lower=d%5;
    if(kind==='upper')next[column]=d+(upper?-5:5);
    else if(kind==='lower'&&Number.isInteger(index)&&index>=1&&index<=4)next[column]=(upper?5:0)+(index<=lower?index-1:index);
    else throw new RangeError('Conta inválida.');
    return next;
  }
  const registers=['zero','at','v0','v1','a0','a1','a2','a3','t0','t1','t2','t3','t4','t5','t6','t7','s0','s1','s2','s3','s4','s5','s6','s7','t8','t9','k0','k1','gp','sp','fp','ra'];
  function decodeMIPS(word,pc=0){
    if(!Number.isInteger(word)||word<0||word>0xffffffff||!Number.isInteger(pc)||pc<0||pc>0xfffffffc||pc%4)throw new RangeError('Use uma palavra de 32 bits e um PC alinhado.');
    const opcode=word>>>26,rs=word>>>21&31,rt=word>>>16&31,rd=word>>>11&31,shamt=word>>>6&31,funct=word&63,immediate=word&0xffff,signedImmediate=immediate>=0x8000?immediate-0x10000:immediate,index=word&0x3ffffff;
    const format=opcode===0?'R':opcode===2||opcode===3?'J':'I';
    const rNames={0:'sll',32:'add',33:'addu',34:'sub',35:'subu',36:'and',37:'or',38:'xor',39:'nor',42:'slt',43:'sltu'};
    const iNames={4:'beq',5:'bne',8:'addi',9:'addiu',12:'andi',13:'ori',14:'xori',15:'lui',35:'lw',43:'sw'};
    const name=format==='R'?rNames[funct]:format==='J'?(opcode===2?'j':'jal'):iNames[opcode];
    const reg=n=>'$'+registers[n];
    let assembly='Operação não reconhecida por este decodificador',explanation='Os campos são exibidos, mas este modelo não interpreta essa combinação como uma das instruções suportadas.';
    if(name){
      if(format==='R'){
        assembly=name==='sll'?`sll ${reg(rd)}, ${reg(rt)}, ${shamt}`:`${name} ${reg(rd)}, ${reg(rs)}, ${reg(rt)}`;
        explanation=name==='sll'?'rt é a fonte, rd é o destino e shamt é a quantidade de deslocamento.':'rs e rt são fontes; rd é destino. Opcode e funct identificam a operação. ADD e SUB podem sinalizar overflow; ADDU e SUBU não geram essa exceção.';
      }else if(format==='J'){
        const target=(((pc+4)&0xf0000000)|(index<<2))>>>0;
        assembly=`${name} 0x${target.toString(16).toUpperCase().padStart(8,'0')}`;
        explanation='Alvo = 4 bits superiores de PC+4, seguidos dos 26 bits do índice e de 00. Não é o deslocamento relativo usado em BEQ.';
      }else if(name==='lw'||name==='sw'){
        assembly=`${name} ${reg(rt)}, ${signedImmediate}(${reg(rs)})`;
        explanation=name==='lw'?'rs fornece a base; o imediato com sinal forma o deslocamento; rt recebe o dado lido.':'rs fornece a base; rt fornece o dado a guardar. Não há destino geral a escrever em SW.';
      }else if(name==='beq'||name==='bne'){
        const target=(pc+4+signedImmediate*4)>>>0;
        assembly=`${name} ${reg(rs)}, ${reg(rt)}, ${signedImmediate}`;
        explanation='rs e rt são fontes de comparação. Se o desvio for tomado, o alvo no modelo sem delay slot é PC+4+imediato×4 = 0x'+target.toString(16).toUpperCase().padStart(8,'0')+'.';
      }else if(name==='lui'){
        assembly=`lui ${reg(rt)}, ${immediate}`;explanation='O imediato ocupa os 16 bits superiores de rt; os inferiores recebem zero. rs deve ser zero nessa codificação.';
      }else{
        const zeroExtended=['andi','ori','xori'].includes(name);
        assembly=`${name} ${reg(rt)}, ${reg(rs)}, ${zeroExtended?immediate:signedImmediate}`;
        explanation=zeroExtended?'O imediato é estendido com zeros; rs é fonte e rt é destino.':'O imediato é estendido com sinal; rs é fonte e rt é destino. ADDIU também usa extensão de sinal.';
      }
    }
    const field=(name,start,width,value)=>({name,start,width,value,bits:value.toString(2).padStart(width,'0')});
    const fields=[field('opcode',26,6,opcode)];
    if(format==='J')fields.push(field('índice',0,26,index));
    else{fields.push(field('rs',21,5,rs),field('rt',16,5,rt));if(format==='R')fields.push(field('rd',11,5,rd),field('shamt',6,5,shamt),field('funct',0,6,funct));else fields.push(field('imediato',0,16,immediate));}
    // Algumas funções exigem campos reservados em zero; sinalize-os ao explorar bits.
    const canonical=!(format==='R'&&name&&(name==='sll'?rs!==0:shamt!==0))&&!(name==='lui'&&rs!==0);
    if(!canonical)explanation+=' Atenção: há campos reservados fora do valor exigido; esta combinação não é uma codificação válida da instrução indicada.';
    return {word,pc,format,name:name||null,assembly,explanation,fields,canonical,registers,signedImmediate};
  }
  function pipelineSchedule(scenario='alu',forwarding=true,writeFirst=true){
    if(!['alu','load','independent'].includes(scenario))throw new RangeError('Cenário inválido.');
    const stalls=scenario==='independent'?0:forwarding?(scenario==='load'?1:0):(writeFirst?2:3);
    const ex=4+stalls,total=ex+2;
    const producer=['IF','ID','EX','MEM','WB',...Array(total-5).fill('—')];
    const consumer=Array(total).fill('—'),bubbles=Array(total).fill('—');
    consumer[1]='IF';for(let cycle=3;cycle<ex;cycle++)consumer[cycle-1]=cycle===ex-1?'ID · lê fontes':'ID · espera';
    consumer[ex-1]='EX';consumer[ex]='MEM';consumer[ex+1]='WB';
    for(let cycle=4;cycle<ex;cycle++)bubbles[cycle-1]='Bolha em EX';
    const instructions=scenario==='load'?['lw $t0, 0($s0)','subu $t3, $t0, $t4']:scenario==='independent'?['addu $t0, $t1, $t2','subu $t3, $t4, $t5']:['addu $t0, $t1, $t2','subu $t3, $t0, $t4'];
    const path=scenario==='independent'?'Não há dependência entre as duas instruções.':forwarding?(scenario==='load'?'MEM/WB → EX, após uma bolha de load-use.':'EX/MEM → EX, sem bolha.'):('A segunda instrução aguarda a escrita no banco. '+(writeFirst?'WB escreve antes de ID ler no mesmo ciclo.':'ID só lê o novo dado no ciclo seguinte ao WB.'));
    const sourceCycle=scenario==='independent'?null:forwarding?(scenario==='load'?4:3):5;
    const targetCycle=scenario==='independent'?null:forwarding?ex:ex-1;
    return{stalls,total,ex,producer,consumer,bubbles,instructions,path,scenario,forwarding,writeFirst,sourceCycle,targetCycle};
  }
  const api={sorobanDigits,sorobanValue,moveBead,decodeMIPS,pipelineSchedule};
  if(typeof module!=='undefined'&&module.exports)module.exports=api;else scope.AMCExtensions=api;
})(typeof window!=='undefined'?window:globalThis);
