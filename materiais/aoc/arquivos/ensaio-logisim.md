# Ensaio nativo da ULA no Logisim — cobertura exaustiva de oito bits

**Todos os 65.536 pares de operandos de oito bits passaram em cada operação: AND, OR, ADD, SUB e SLT com sinal.** São **327.680 vetores e 1.638.400 asserções sem divergências** no motor real do Logisim-evolution 3.8.0, com Java 17, pela API pública em modo headless. A versão corrigida não precisou de novas alterações; o SHA-256 do circuito é o mesmo registrado após a correção de portas e SLT.

## Resultado das cinco operações

| Operação | Pares A/B | Vetores | Asserções | Divergências |
|---|---:|---:|---:|---:|
| AND | 65.536 | 65.536 | 327.680 | 0 |
| OR | 65.536 | 65.536 | 327.680 | 0 |
| ADD | 65.536 | 65.536 | 327.680 | 0 |
| SUB | 65.536 | 65.536 | 327.680 | 0 |
| SLT com sinal | 65.536 | 65.536 | 327.680 | 0 |

Cada vetor altera os pinos, executa a propagação e confere **S, Cout, Zero, Overflow e a saída que espelha S0**. Sinais indefinidos e oscilações interrompem o ensaio. A soma paralela determina Cout e Overflow mesmo quando AND ou OR está selecionado. Zero refere-se ao resultado escolhido, inclusive ao 0/1 de SLT. A referência calcula overflow pelo intervalo matemático −128 a +127, independentemente da implementação com XOR dos carries.

A varredura percorre A=0..255 e B=0..255, sem sorteios. Cada padrão é interpretado em complemento de dois ao comparar com sinal: 128 representa −128 e 255 representa −1. invA=0, Less superior=0 e invB/M1/M0 seguem a tabela de operações do guia. A classe verifica que todos os 65.536 pares foram visitados uma vez em cada operação. Este resultado não pretende cobrir outras configurações arbitrárias de controle nem atrasos físicos.

O motor produz um SHA-256 da sequência completa de observações `(A, B, S, Cout, Zero, Overflow, S0)` por operação. O script Python gera a mesma sequência com uma segunda referência matemática e exige os cinco hashes iguais. Os resultados estão em **ensaio-8bits.json**, **resultados-8bits-logisim.csv** e nos cinco **logisim-8bits-OPERACAO.log**. O CSV é um resumo por operação; os logs registram progresso a cada 4.096 pares e o fechamento em 65.536.

## Cobertura combinada da corrigida

| Circuito | Cobertura | Vetores distintos |
|---|---|---:|
| ULA, um bit | Todas as 256 combinações de suas oito entradas | 256 |
| 4bits | Todos os 256 pares nas cinco operações | 1.280 |
| Uso4Bits | Os mesmos pares pela interface do painel | 1.280 |
| 8bits | Todos os 65.536 pares nas cinco operações | 327.680 |
| Total | Por circuito e configuração completa de entradas | **330.496** |

Os ensaios de um/quatro bits foram executados anteriormente sobre o mesmo circuito, sem alteração de seu hash. Seus logs foram preservados. Os 7.735 vetores da amostra antiga de oito bits já estão contidos no conjunto exaustivo e não entram novamente no total. O JSON principal identifica separadamente a cobertura atual e o diagnóstico inicial das três versões.

O carregador informa compatibilidade com o formato antigo 2.7.1 e conversão de rótulos; o aviso fica nos logs. Este não é um ensaio manual na interface do clássico 2.7.1. O JAR foi obtido da [distribuição oficial 3.8.0](https://github.com/logisim-evolution/logisim-evolution/releases/tag/v3.8.0), com hash fixado no programa de teste. O ensaio não mede temporização, corrente ou funcionamento em FPGA.

## Diagnóstico inicial das três versões — histórico

| Versão ensaiada | Vetores | Asserções divergentes | Comparações SLT que divergem da referência com sinal |
|---|---:|---:|---:|
| Original, sem alterar bytes | 10.551 | 11.188 | 803 |
| Intermediária: somente sete contagens de entradas corrigidas | 10.551 | 0 contra a hipótese de Less bruto | 484 |
| Corrigida: entradas e SLT com overflow | 10.551 | **0** | **0** |

A tabela acima pertence ao ensaio inicial, que usou 1.547 pares selecionados de oito bits para separar os dois defeitos. A cobertura atual da corrigida é exaustiva, como mostrado no início deste relatório.

Uma asserção corresponde a um sinal conferido; há várias por vetor. Portanto, 11.188 asserções divergentes não significam 11.188 vetores diferentes. No ensaio intermediário, esperar Less bruto serve para isolar a ligação; isso **não** significa que SLT já esteja correto. Ele ainda erra em **64/256 pares no 4bits, nos mesmos 64 pares pelo Uso4Bits e em 356/1.547 pares no 8bits**. Os dois painéis de quatro bits repetem a mesma comparação por interfaces diferentes.

O intermediário é gerado temporariamente a partir do original pelo script de teste e não é o circuito indicado para prática. Suas sete mudanças são as quantidades de entradas descritas no guia. Depois dessas mudanças, AND, OR, ADD e SUB, os transportes e Zero passam nos vetores aplicados; a divergência restante de comparação é eliminada com as duas XOR em cada largura.

## SLT: casos que distinguem as ligações

| Bits | A | B | Palavra de A−B | Overflow | Less bruto | Less correto e observado na corrigida |
|---:|---:|---:|---|---:|---:|---:|
| 4 | +7 | −1 | 1000 | 1 | 1 | 0 |
| 4 | −8 | +1 | 0111 | 1 | 0 | 1 |
| 4 | −8 | +7 | 0001 | 1 | 0 | 1 |
| 8 | +127 | −1 | 10000000 | 1 | 1 | 0 |
| 8 | −128 | +1 | 01111111 | 1 | 0 | 1 |
| 8 | −128 | +127 | 00000001 | 1 | 0 | 1 |

O CSV resultados-SLT-logisim.csv contém linhas observadas nas três versões. Colunas com “referencia” são calculadas matematicamente; S, Zero e Cout são leituras do motor. Os CASEs são uma seleção de exemplos do diagnóstico inicial, não a listagem da varredura completa. Os logs registram totais de cada circuito e as primeiras asserções divergentes do original.

## Reprodução

Com JDK 17, Python e o JAR oficial 3.8.0, execute na pasta dos arquivos:

```
python testar-logisim-8bits.py --jar /caminho/logisim-evolution-3.8.0-all.jar --logs /caminho/resultados --jobs 2
```

O script compila Exhaustive8.java e NativeTest.java em uma pasta temporária. Cada operação usa uma instância independente do motor e percorre o conjunto completo. --jobs aceita 1..5; muda apenas a quantidade de processos simultâneos. --java e --javac permitem informar executáveis fora do PATH. Nenhum relatório é marcado como completo antes de as cinco operações, os indicadores e as referências independentes passarem. O processo exaustivo termina com sucesso apenas sem divergências.

Para reproduzir o diagnóstico inicial comparando original, intermediário e corrigida, use o comando separado:

```
python testar-logisim.py --jar /caminho/logisim-evolution-3.8.0-all.jar --logs /caminho/diagnostico
```

Esse segundo programa mantém o conjunto inicial de 10.551 vetores por versão e espera que o original reproduza as falhas conhecidas. Ele não substitui o ensaio exaustivo acima. O intermediário é criado temporariamente. O JAR e as classes compiladas não são distribuídos no ZIP; os circuitos, as fontes, os resultados e os comandos ficam disponíveis.
