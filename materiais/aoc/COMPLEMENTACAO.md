# Complementação de AOC

A trilha passa de oito para dez módulos. Os 48 laboratórios anteriores e seus
identificadores são preservados; 17 novos experimentos elevam o total a 65.
Os novos painéis usam os mesmos controles de acessibilidade e tela inteira.

## Integração do texto fornecido

- 01: extensão de sinal/zero após Complemento de 2; Gray, paridade e Hamming.
- 02: construção da XOR com quatro NAND e encapsulamento após De Morgan.
- 03: caminhos de condução resistivos/CMOS após portas discretas.
- 04: decodificação de regiões e MMIO após decodificadores.
- 05: roteiro do ULA.circ com 1/4/8 bits e limitações de SLT; propagação do carry.
- 06: distribuição dos bytes, endianness e alinhamento.
- 07: ponte explícita entre extensão, ImmGen, cargas e o subconjunto RV32I-Edu.
- 08: rastreio de load-use, bolha/flush e estados fracos/fortes dos preditores.
- 09: localidade, geometria da cache, políticas de escrita, LRU, matriz, AMAT e TLB.
- 10: tempo de CPU, Amdahl, E/S/DMA e ILP/DLP/TLP.

Foram corrigidas generalizações do rascunho: CMOS real tem fuga e corrente
transitória; o imediato U ocupa os bits superiores; dois erros só são necessários
para inverter a previsão partindo de um estado forte; TLB miss não implica page
fault; page fault não significa necessariamente leitura de disco; Sv32 usa VPN
de 20 bits e PPN de até 22 bits; write-back também pode ocorrer por limpeza explícita;
DMA não elimina arbitragem/coerência nem garante menor latência.

Não foi criado link para um curso SEM inexistente. A ligação com PSE identifica
que o ESP32 clássico da trilha é Xtensa, diferente de um ESP32-C3 RISC-V.

## Circuito fornecido

O ULA.circ foi copiado sem alteração e seu hash está no manifesto e no roteiro.
O XML declara Logisim 2.7.1 e contém ULA, 4bits, Uso4Bits e 8bits. O último usa oito
células ULA, não duas instâncias de 4bits. O arquivo não contém implementação de
32 bits nem correção de overflow no retorno Less.

O verificador XML confere conexões de ¬B/Cin0, Cout/Cin e ADD_MSB/Less0.
Não executa os gates no Logisim. O laboratório do navegador é um modelo numérico
com modo de comparação bruto/corrigido, e não executa o arquivo .circ.
O ZIP de apoio contém arquivo original, guia, exercícios e vetores CSV para ensaio.

## Referências usadas na revisão

- [ISA RV32I](https://docs.riscv.org/reference/isa/unpriv/rv32.html): imediatos U/I e comportamento das operações/cargas.
- [ISA privilegiada, Sv32](https://docs.riscv.org/reference/isa/priv/supervisor.html): paginação e permissões.
- [Cornell, predição dinâmica](https://web.csl.cornell.edu/courses/ece4750/handouts/ece4750-T10-ap-branchpred.pdf): estados dos preditores.
- [UC Berkeley CS61C, hierarquia completa](https://notes.cs61c.org/content/vm/memory-hierarchy-full/): distinção entre TLB miss, cache miss e page fault.
- [MIT, memória virtual](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c16/c16s1/): tradução e proteção.
- [GWU, potência do inversor CMOS](https://www2.seas.gwu.edu/~vlsi/ece218/SPRING/reference/lab6_power_dissipation): componentes estática e dinâmica.

## Verificação reproduzível

`python -X utf8 materiais/aoc/validar.py`

O comando confere os onze HTMLs, dez módulos por menu, âncoras, busca, preservação
dos laboratórios anteriores, novos modelos, XML e pacote ZIP. Os testes novos
enumeram todos os pares de operandos de 1/4/8 bits e verificam flags, SLT e 4096
extensões, além de políticas de cache, LRU, AMAT, paginação e desempenho.

Testes de navegador precisam de Playwright apenas no ambiente de teste; o site
publicado usa HTML/CSS/JavaScript sem dependências externas. Ensaios no aplicativo
Logisim e medições físicas de atraso, corrente e hardware não são substituídos
pelos modelos e permanecem fora desta verificação automatizada.

Para regenerar a busca após editar textos: `python -X utf8 materiais/aoc/atualizar-busca.py`.
Teste de navegador: `node materiais/aoc/browser.test.cjs`, com Playwright disponível no ambiente. `AOC_BROWSER_PATH` seleciona o executável e `AOC_TEST_ARTIFACTS` define a saída; por padrão, artefatos ficam em pasta temporária.

Conferidos no Chrome headless por file:// os dez capítulos, os 17 novos painéis e sua abertura/retorno em tela inteira, interações dos modelos, tema e viewport de 390 px. Capturas claro/escuro e telas estreitas foram inspecionadas.
