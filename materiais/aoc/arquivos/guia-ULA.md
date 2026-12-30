# ULA no Logisim — explorar, comparar e testar

Abra **ULA-corrigida.circ** para a prática. **ULA.circ** é o original, preservado para estudar os defeitos e comparar resultados. Ambos declaram formato Logisim 2.7.1. O ensaio automatizado executou o motor real do **Logisim-evolution 3.8.0 com Java 17**, em modo de compatibilidade, sem interface gráfica. Não foi um ensaio no aplicativo clássico 2.7.1 nem uma inspeção visual de sua janela.

## 1. Conheça a hierarquia

- **ULA:** célula de um bit. Há um somador e operações lógicas em paralelo; o seletor escolhe o resultado S.
- **4bits:** quatro células ULA ligadas pelo carry.
- **Uso4Bits:** painel com os operandos A3..A0 e B3..B0. Comece por ele.
- **8bits:** oito células ULA diretamente encadeadas. Não há uma ULA de 32 bits neste arquivo.

ADD, identificado visualmente como **CpS+**, é a soma bruta antes da seleção. **Less** é uma entrada da célula, não um cálculo de comparação feito dentro dela. Os controles que reaparecem na borda inferior apenas encaminham o comando para a célula seguinte.

## 2. Prepare o painel

Mantenha invA (¬A no desenho) em zero. Os controles são bits: 0 significa desligado; 1, ligado. Nos circuitos de vários bits, invB também alimenta o Cin do bit 0. Assim, inverter B fornece o +1 da subtração A + ¬B + 1.

| Operação | M1 | M0 | invB |
|---|---:|---:|---:|
| AND | 0 | 0 | 0 |
| OR | 0 | 1 | 0 |
| Soma | 1 | 0 | 0 |
| Subtração | 1 | 0 | 1 |
| SLT com sinal | 1 | 1 | 1 |

Mantenha **Less dos bits superiores em zero**. Em Uso4Bits, o pino auxiliar (620,690) distribui esse zero. O Less do bit 0 recebe o resultado da comparação. O indicador SLT externo espelha S0: só interprete esse indicador como comparação quando selecionar SLT. Zero é calculado a partir da palavra **selecionada**, inclusive em SLT. Cout pertence ao somador paralelo, mesmo em AND/OR/SLT.

## 3. Veja o que foi corrigido

Um fio desenhado até o corpo de uma porta não garante uma entrada elétrica: a propriedade **Número de entradas** precisa corresponder ao desenho. Sete portas estavam sem a quantidade explícita, sendo carregadas com duas entradas no motor testado:

| Circuito e porta | Localização | Entradas corretas | Por quê |
|---|---|---:|---|
| ULA, quatro AND de seleção | (1010,280), (1010,370), (1010,450), (1010,530) | 3 cada | Dois bits de controle e o dado selecionado |
| ULA, OR do carry | (670,610) | 3 | AB, ACin e BCin |
| ULA, OR final | (1150,510) | 4 | Uma contribuição de cada operação |
| 4bits, OR antes de Zero | (1300,320) | 4 | Examinar todos os bits de S |

A versão corrigida declara essas quantidades e acrescenta duas XOR em **4bits e 8bits**. Túneis com o mesmo nome conectam os sinais dentro de cada instância: CinMSB, CoutMSB, SumMSB, Overflow e SignedLess. Isso evita cruzar a folha com novos fios longos. Os blocos à direita calculam:

```
Overflow = carry que entra no MSB XOR carry que sai do MSB
SignedLess = soma bruta no MSB XOR Overflow
SignedLess → Less do bit 0
```

O somador, os operandos, a propagação de carry e a interface dos blocos permanecem reconhecíveis. Alguns nomes de pinos foram tornados únicos para evitar que a importação no evolution apague rótulos duplicados. O arquivo original conserva seus bytes e seu SHA-256 no manifesto.

## 4. Por que o sinal sozinho não resolve SLT?

Em complemento de dois com quatro bits, o intervalo é −8 a +7. Para comparar **+7 < −1**, subtraímos 0111 − 1111. O resultado matemático +8 não cabe: a palavra de quatro bits é **1000**, cujo sinal é 1. Usar esse sinal como resposta diria incorretamente que +7 é menor que −1. O overflow é 1; portanto, **1 XOR 1 = 0**, resposta correta.

O erro também ocorre no sentido contrário: **−8 − 1** produz 0111. O sinal bruto é 0, mas −8 é menor que +1. Overflow=1 transforma o Less em 1. Sem overflow, XOR com zero mantém o sinal. Em oito bits, repita com **+127 e −1**, depois **−128 e +1**. Essa regra compara valores **com sinal**. Comparação sem sinal exige lógica própria de carry/borrow; carry e overflow não são sinônimos.

## 5. Roteiro progressivo de bancada

Antes de mudar os pinos, anote sua previsão. Espere a propagação estabilizar e registre S e as indicações.

1. **Seleção lógica:** A=0001, B=0000. AND deve resultar 0000; OR, 0001. Alterne apenas M0 e explique o que o seletor faz.
2. **Carry:** some 0001 + 0001: S=0010. Depois 1111 + 0001: S=0000, Cout=1 e Zero=1. O carry saiu da palavra; não é um bit adicional de S.
3. **Zero olha todos os bits:** escolha OR, A=0010 e B=0000. S=0010 e Zero=0. Repita com 0100. Esses casos detectam entradas esquecidas na redução OR.
4. **Subtração:** 0101 − 0011 = 0010. Inverta os operandos: 0011 − 0101 = 1110, que representa −2.
5. **SLT sem overflow:** compare +3 com +5: S=0001. Compare +5 com +3: S=0000. Os outros bits ficam zero.
6. **SLT com overflow:** compare +7 com −1 e −8 com +1. S deve ser, respectivamente, 0000 e 0001. Siga os túneis Overflow e SignedLess até as duas XOR.
7. **Oito bits:** repita os casos limites +127/−1 e −128/+1. Depois compare −128 com +127 e +127 com −128.
8. **Investigação do original:** abra outra cópia com ULA.circ. Confira primeiro as quantidades de entradas. Não atribua todas as divergências ao SLT: os defeitos das portas afetam outras operações. Após acertar as sete portas em uma cópia de estudo, o retorno direto SumMSB→Less0 ainda falha nos casos de overflow.

## Demonstração visual da página — roteiro de observação

O laboratório começa em oito bits. Selecione um dos oito exemplos; o menu **Alterar valores, operação ou largura** aceita números de −128 a 255. Negativos são codificados em C2. As palavras A/B também têm bits clicáveis; o rótulo mostra as interpretações com e sem sinal. Outras larguras (4 e 1 bit) continuam disponíveis.

Use **Avançar**, **Voltar** ou o controle de etapas. **Recomeçar** mantém os valores e volta à preparação; **Ver resultado** vai diretamente à última etapa. A palavra final permanece com interrogações até ser montada. A tabela dos sinais permite conferir a conta. Em tela inteira, o mesmo laboratório reúne o circuito e os indicadores, com um único botão de expansão; **Escolher exemplo** volta aos controles.

1. **Carry atravessando oito bits:** escolha 255+1. Preveja cada coluna antes de avançar. O bit 0 resolve 1+1+0: guarda 0 e transporta 1. Esse carry continua até o MSB. C8=1, mas C7=1 também; overflow=0. Sem sinal, 256 exige um nono bit; em C2, −1+1=0 cabe.
2. **Overflow sem carry final:** escolha 127+1. Agora C7=1 e C8=0: overflow=1. A palavra 10000000 representa −128 em C2, embora a soma matemática tenha sido +128. Explique por que olhar só Cout não detectaria o problema.
3. **Subtração com o mesmo somador:** escolha 5−3. Primeiro B=00000011 vira B′=11111100. O +1 entra por C0, não por uma segunda soma depois da palavra pronta. Acompanhe A+B′+1 até 00000010.
4. **AND/OR:** observe uma coluna por vez. As colunas lógicas não esperam carry. O desenho não apresenta setas de dependência entre elas. Os indicadores Cout/Overflow no final pertencem ao somador paralelo, não ao caminho lógico selecionado.
5. **SLT com overflow nos dois sentidos:** escolha +127/−1 e depois −128/+1. A sequência revela A−B, C7/C8, sinal bruto, XOR com overflow e retorno de Less ao bit 0. O bloco de retorno recebe explicitamente a soma do MSB; não confunda esse sinal interno com a saída selecionada da célula. Os demais Less são zero.
6. **Compare as ligações:** ao chegar ao resultado, alterne “circuito corrigido” e “sinal bruto”. A etapa é mantida para comparar as respostas lado a lado. A indicação de erro usa texto e símbolo, além de cor. No caso sem overflow, os dois modos coincidem.

As etapas são uma decomposição para estudo: não são ciclos de clock nem uma medida de atraso do circuito físico. O modelo usa o mesmo cálculo aritmético já validado; o ensaio nativo do .circ e seus resultados continuam separados abaixo.

## 6. Resultados e reprodução

Consulte **ensaio-logisim.md**, os logs e **resultados-SLT-logisim.csv** para as observações executadas. O CSV identifica separadamente a referência matemática e o valor observado no circuito. **vetores-ULA.csv** continua sendo uma lista de expectativas para a prática, não o log do motor.

A versão corrigida foi conferida com **todos os 65.536 pares de operandos de oito bits em AND, OR, ADD, SUB e SLT**. São **327.680 vetores e 1.638.400 asserções**, sem divergências. Em cada par/operação, o motor fornece S, Cout, Zero, Overflow e a saída que espelha S0. Os resultados são comparados com referências matemáticas independentes. A sequência completa das observações, na ordem A/B, também produz um resumo SHA-256 conferido por uma segunda referência em Python. Nenhum par é sorteado ou omitido; a classe Java verifica pares repetidos e ausentes.

Os testes anteriores da célula de um bit (256 combinações) e dos dois painéis de quatro bits (256 pares × cinco operações por painel) completam **330.496 vetores distintos, considerando o circuito e todas as entradas de dados e controle**. A amostra antiga de oito bits está contida no ensaio completo e não é somada novamente. invA=0 e Less superior=0 nos blocos de vários bits; a célula isolada também tem todas as inversões testadas.

**resultados-8bits-logisim.csv** resume as cinco operações; **ensaio-8bits.json** registra cobertura, hashes e resultados; os cinco arquivos **logisim-8bits-OPERACAO.log** documentam o avanço até 65.536 pares por operação. O CSV de exemplos de SLT continua sendo apenas uma seleção para leitura em aula. O diagnóstico inicial de 10.551 vetores por versão, usado para separar os defeitos das portas do defeito de SLT, foi preservado no relatório como histórico e não limita mais a cobertura da corrigida.

Obtenha o JAR oficial do [Logisim-evolution 3.8.0](https://github.com/logisim-evolution/logisim-evolution/releases/tag/v3.8.0), instale Java/JDK 17 e, na pasta dos arquivos, execute:

```
python testar-logisim-8bits.py --jar /caminho/logisim-evolution-3.8.0-all.jar --logs /caminho/resultados
```

Se necessário, informe os caminhos dos executáveis com `--java` e `--javac`. O teste compila Exhaustive8.java e seu apoio NativeTest.java em uma pasta temporária e usa a API pública do simulador para alterar pinos e propagar sinais. Use --jobs 1 para uma operação por vez ou até --jobs 5 para executar as cinco em paralelo; a cobertura é a mesma. testar-logisim.py preserva o diagnóstico inicial comparativo das três versões. O JAR não está incluído no pacote. O aviso de compatibilidade com arquivos antigos é esperado e fica nos logs. Esses ensaios são digitais e não medem atraso físico, corrente, temporização real ou funcionamento em uma FPGA.

O laboratório da página é um modelo numérico independente. Seu seletor “sinal bruto” isola apenas a hipótese do SLT sem correção; **não reproduz os defeitos das portas do arquivo original** e não executa um .circ.
