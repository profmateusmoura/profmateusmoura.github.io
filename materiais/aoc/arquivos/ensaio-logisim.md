# Ensaio nativo da ULA no Logisim

O motor real do **Logisim-evolution 3.8.0**, em Java 17, executou os arquivos por sua API pública, sem interface gráfica. Cada vetor altera os pinos, solicita a propagação e lê os sinais resultantes. A verificação rejeita sinais indefinidos e oscilações. Não se trata do modelo JavaScript da página nem de uma análise somente do XML.

O carregador informa compatibilidade com formato antigo 2.7.1 e conversão de rótulos. Esse aviso está preservado nos logs. O aplicativo clássico 2.7.1 e a operação manual em sua interface gráfica não foram testados. O JAR veio da [distribuição oficial 3.8.0](https://github.com/logisim-evolution/logisim-evolution/releases/tag/v3.8.0); seu hash e os hashes dos circuitos estão em ensaio-logisim.json.

## Cobertura

Por versão, **10.551 vetores**:

| Circuito | Pares/combinações | Operações | Vetores |
|---|---:|---|---:|
| ULA, um bit | Todas as 256 combinações de A, B, Cin, invA, invB, M1, M0 e Less | Todos os controles | 256 |
| 4bits | Todos os 256 pares de operandos | AND, OR, ADD, SUB, SLT | 1.280 |
| Uso4Bits | Os mesmos 256 pares, pela interface do painel | As mesmas cinco | 1.280 |
| 8bits | 1.547 pares distintos: fronteiras, padrões e amostra determinística | As mesmas cinco | 7.735 |

Oito bits **não foram enumerados exaustivamente**. A amostra usa todos os 256 valores de B em um padrão de A, todas as combinações de 17 valores de fronteira/padrão e 1.024 sorteios com semente 20261029; pares repetidos são removidos. O ensaio mantém invA=0 nos blocos de vários bits e Less superior=0. Na célula de um bit, testa todas as combinações de inversões e Less.

São conferidos S, Cout, ADD bruto da célula, Zero da palavra, a saída que espelha S0 e as quatro passagens de controle da célula. Na versão corrigida também é lido e comparado o Overflow interno de 4bits e 8bits, inclusive quando o resultado escolhido é lógico. Propagação digital não mede atrasos físicos ou consumo.

## Diagnóstico isolado

| Versão ensaiada | Vetores | Asserções divergentes | Comparações SLT que divergem da referência com sinal |
|---|---:|---:|---:|
| Original, sem alterar bytes | 10.551 | 11.188 | 803 |
| Intermediária: somente sete contagens de entradas corrigidas | 10.551 | 0 contra a hipótese de Less bruto | 484 |
| Corrigida: entradas e SLT com overflow | 10.551 | **0** | **0** |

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

O CSV resultados-SLT-logisim.csv contém linhas observadas nas três versões. Colunas com “referencia” são calculadas matematicamente; S, Zero e Cout são leituras do motor. Os CASEs são uma seleção de exemplos do ensaio, não todos os 10.551 vetores. Os logs registram totais de cada circuito e as primeiras asserções divergentes do original.

## Reprodução

Com JDK 17, Python e o JAR oficial da versão 3.8.0, execute na pasta dos arquivos:

```
python testar-logisim.py --jar /caminho/logisim-evolution-3.8.0-all.jar --logs /caminho/resultados
```

O script compila NativeTest.java em uma pasta temporária, ensaia original, intermediário e corrigida e verifica os resultados. Espera que o original reproduza falhas e que a corrigida termine sem divergências; o código de saída 1 do processo Java do original é, portanto, uma evidência esperada. A execução completa do script Python termina com sucesso quando os três comportamentos são confirmados. Use --somente-corrigida para executar apenas a versão de prática. Os caminhos de Java e javac podem ser informados com --java e --javac.

O JAR e as classes compiladas não são distribuídos no ZIP. O circuito original também pode ser conferido pelo SHA-256, preservado desde o material fornecido.
