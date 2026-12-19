# ULA.circ — roteiro de leitura e ensaio

Arquivo original fornecido para AOC, sem alteração. SHA-256: 2db613d1af88d0da58f152c23ef742fdca3369d24f10ce5774d1d7b77391ad02
Formato declarado: Logisim 2.7.1; abertura, renderização e ensaio no aplicativo devem ser conferidos na versão instalada.

## Encontrar os circuitos
1. Ao abrir, o circuito principal é ULA (1 bit). Identifique A, B, Cin, controle ¬A/¬B, M1/M0, S e Cout.
2. O nome XML ADD tem legenda visual CpS+: é a soma bruta. O pino XML SLT aparece como Less na caixa.
3. Selecione Uso4Bits para um painel com A3..A0 e B3..B0 rotulados.
4. Abra 4bits para seguir quatro células; abra 8bits para seguir oito células ULA. Não há circuito pronto de 32 bits.

## Preparação
Antes de testar, coloque ¬A=0. Para AND/OR/soma, ¬B=0. Para subtração, ¬B=1 e seleção ADD. Os blocos 4bits/8bits conectam ¬B ao Cin0.
Em SLT, mantenha as entradas Less dos bits superiores em zero; alguns pinos auxiliares não têm rótulo.
Os controles com saída na borda inferior são passagens do mesmo comando para encadear células, não resultados aritméticos.

## Passos e resultados a observar
- AND: M1M0=00; OR: 01; soma/subtração: 10; Less: 11.
- Some 0011 e 0001: S=0100. Depois 1111 e 0001: S=0000 e Cout=1.
- Subtraia 0011 de 0101: S=0010. Inverta operandos: S=1110 (-2 em C2).
- Em uma operação que produza palavra zero, confira OR das saídas e a inversão de Zero.
- Para comparar com sinal, use A=0111 e B=1111: a soma bruta da subtração é 1000, mas 7 não é menor que -1.
  O retorno direto do sinal dá Less=1; a correção sinal XOR overflow daria 0. Essa limitação é preservada no arquivo original.

## O que foi inspecionado automaticamente
Foram lidos os quatro subcircuitos, suas quantidades de células e pinos; conectividade XML verifica ¬B→Cin0, todos Cout→Cin seguintes e ADD_MSB→Less0 em 4bits e 8bits.
Isso não é uma execução do Logisim nem valida todos os estados possíveis. Vetores CSV são expectativas matemáticas para orientar ensaio manual.
O simulador da página representa os conceitos e distingue SLT bruto/corrigido; não executa este .circ.
