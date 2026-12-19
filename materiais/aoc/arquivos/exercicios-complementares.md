# Exercícios complementares de AOC

Resolva antes de abrir os critérios de conferência das páginas. Identifique hipóteses, unidades, entradas e resultados esperados.

## Módulo 01
- Estenda 1000 de 4 para 8 bits, primeiro preservando o valor sem sinal e depois C2.
- Um byte 0xFF é lido com lb e lbu. Qual valor aparece em 32 bits?
- Por que inverter dois bits pode passar pela paridade par?
- Compare 3→4 em binário e em Gray.

## Módulo 02
- Teste as quatro combinações de A/B sem usar XOR pronta.
- Como a XOR encapsulada reaparece no meio-somador?

## Módulo 03
- O que ocorre em uma NAND resistiva quando só um NMOS da série conduz?
- Por que desprezar resistência de canal e capacitâncias impede calcular o clock máximo real?

## Módulo 04
- Qual região atende 0x7FFC? E 0xC000?
- Por que GPIO mapeado em memória não é uma variável comum em RAM?

## Módulo 05
- Rastreie 1111 + 0001, uma célula por passo, até resolver Cout e Zero. Explique por que não interpretar a saída antes do assentamento completo.
- Localize no arquivo o transporte do bit 0 ao bit 1, o retorno de ADD e a geração de Zero.
- Teste 3−5, 5−3, 7−(−1) em quatro bits. Qual caso evidencia a limitação de Less bruto?
- O que seria necessário para transformar esse arquivo em uma ULA RV32I completa?

## Módulo 06
- Qual byte está em 0x1002 no exemplo little-endian?
- 0x1006 está alinhado para halfword e para word?

## Módulo 07
- Por que 0xFFF em ADDI representa −1 e não 4095?
- Qual valor LUI forma a partir do campo 0x12345?

## Módulo 08
- Parta de 01 e observe T. Qual é a nova previsão?
- Por que uma falha de previsão não é corrigida apenas esperando um ciclo?

## Módulo 09
- O que se repete e o que avança em um laço que soma um vetor?
- Execute a sequência nas configurações direta e duas vias.
- Escreva 0x04 em write-back e provoque sua expulsão. O que o dirty muda?
- Hit=1, penalidade=80: qual taxa máxima mantém AMAT≤5?
- Por que dividir os AMATs não dá sempre o speedup de toda a CPU?
- Com página de 4096 bytes, qual é o offset de 0x12345ABC?
- Por que TLB hit não garante acesso permitido?
- Uma page fault de permissão deve trazer automaticamente a página do disco?

## Módulo 10
- Um compilador reduz instruções em 20% e aumenta CPI de 1 para 1,1. Mantendo clock, qual a mudança no tempo?
- Se metade do tempo melhora 10×, qual o ganho global? E o limite?
- Por que quatro núcleos podem produzir menos que o ganho indicado pela conta ideal?
- Por que DMA pode ajudar ao transferir 100 KiB de uma interface rápida?
- Uma interrupção garante que os dados transferidos pelo DMA estejam prontos para a CPU sem qualquer cuidado adicional?
- Classifique: somar muitos pixels; executar pedidos independentes; adiantar uma soma enquanto um load anterior espera sem dependência dela.
- Por que duplicar núcleos não garante metade do tempo de uma tarefa?

## Entregas
Para o circuito: tabela de entradas/controles/saídas, anotando divergências. Para cache: linha/conjunto, tag, hit/miss e vítima a cada acesso. Para desempenho: equação, unidades e interpretação do ganho.
