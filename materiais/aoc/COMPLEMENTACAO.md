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

O ULA.circ original permanece intacto. A prática agora usa ULA-corrigida.circ:
sete portas recebem contagens explícitas de entradas e os blocos 4/8 bits corrigem
SLT com sinal por somaMSB XOR (CinMSB XOR CoutMSB). A hierarquia e as interfaces
foram preservadas. Os hashes das duas versões constam no manifesto.

O motor real do Logisim-evolution 3.8.0 (Java 17, headless, compatibilidade com
formato 2.7.1) conferiu todos os 65.536 pares de oito bits nas cinco operações:
327.680 vetores e 1.638.400 asserções, sem divergências. S, Cout, Zero, Overflow e
S0 são lidos no circuito e comparados com a referência. Os resumos das observações
também foram conferidos por uma segunda implementação, em Python. Não há
amostragem nessa verificação. A ULA corrigida não precisou de novas alterações.

Com a célula e os dois painéis de quatro bits, já testados exaustivamente no mesmo
arquivo, são 330.496 vetores distintos por circuito e configuração de entradas; a amostra
antiga de oito bits não é somada novamente. O diagnóstico inicial de 10.551 vetores
por versão permanece identificado como histórico: ele isolou os defeitos das
portas e a limitação de SLT. Sua amostra não define a cobertura atual da corrigida.

Guia, cinco logs exaustivos, resumo CSV/JSON e os dois programas de ensaio
acompanham o ZIP. O comando principal agora é arquivos/testar-logisim-8bits.py;
arquivos/testar-logisim.py continua reproduzindo o diagnóstico inicial. O modelo
do navegador é independente do motor e começa no modo com SLT corrigido.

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
publicado usa HTML/CSS/JavaScript sem dependências externas. O ensaio nativo do
Logisim tem comando separado, descrito em arquivos/guia-ULA.md. A interface gráfica
do clássico 2.7.1 e medições físicas de atraso/corrente não foram verificadas.

Para regenerar a busca após editar textos: `python -X utf8 materiais/aoc/atualizar-busca.py`.
Teste de navegador: `node materiais/aoc/browser.test.cjs`, com Playwright disponível no ambiente. `AOC_BROWSER_PATH` seleciona o executável e `AOC_TEST_ARTIFACTS` define a saída; por padrão, artefatos ficam em pasta temporária.

Conferidos no Chrome headless por file:// os dez capítulos, os 17 novos painéis e sua abertura/retorno em tela inteira, interações dos modelos, tema e viewport de 390 px. Capturas claro/escuro e telas estreitas foram inspecionadas.

## ULA visual em etapas

O laboratório de ULA do módulo 5 agora abre em oito bits, com oito exemplos,
palavras clicáveis e valores negativos em C2. Mantém o mesmo painel e o único
controle de tela inteira. O cálculo permanece em extensions-model.js; aluTrace
e aluFrame descrevem a ordem didática e a revelação dos sinais. alu-steps.js e
alu-steps.css cuidam apenas da apresentação dessa página.

AND/OR são mostrados como colunas independentes. Soma/subtração revelam o carry
do bit 0 ao MSB; SLT acrescenta sinal bruto, XOR com overflow e retorno ao Less0.
Os casos 255+1 e 127+1 separam carry de overflow; +127/−1 e −128/+1 demonstram
as duas direções do erro de sinal. Os arquivos .circ e seus hashes permanecem
os mesmos. O guia do ZIP inclui um roteiro de observação da nova demonstração.

Validação específica: node materiais/aoc/alu-steps.test.cjs e
node materiais/aoc/alu-steps.browser.test.cjs (Playwright no ambiente de teste).
O navegador confere os oito exemplos, etapas de carry, modos bruto/corrigido,
entradas inválidas, teclado, 1/4/8 bits, tela inteira única, temas, viewport móvel
e ausência de requisições externas na leitura por file://.
