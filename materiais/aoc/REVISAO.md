# Revisão de AOC
Origem: pasta aoc fornecida pelo professor. Originais em Downloads preservados.
## Técnica
Carry separado de overflow com sinal; extensão de sinal completa; binary32 classifica normais, zeros, subnormais, infinitos e NaNs. Corrigidos germânio em 1947, latch SR versus inversoras, latch versus flip-flop, modelo ideal de transistor, papel de Cin em SUB e implementação de Zero.
RV32I separado das escolhas de microarquitetura: 32 registradores, aritmética de 32 bits e campos ausentes por formato. Programa fixo usa seis tipos; não promete executar dez instruções ou decodificar binário. Pipeline declara forwarding inclusive para SW, load-use e limites do cronograma.
## Design
Shell e componentes compartilhados do portal: navegação, tema pi-theme, retorno, busca embarcada, sumário, progresso aoc_v1_progresso e código copiável. CSS local apenas para bancadas.
## Verificação
node materiais/aoc/testes.cjs
python -X utf8 materiais/aoc/validar.py
Conferência visual da prévia remota documentada no PR. Não se trata de simulador elétrico ou implementação completa da ISA.

Conferência em navegador: índice com oito cards; conversão de zero binary32; busca por forwarding; progresso após recarga; programa RV32I até RAM[0]=12; cronograma até C8; tema compartilhado e ausência de erros JS observados. Em 390 px não houve alargamento horizontal da página. Tabela do pipeline recebeu largura mínima e rolagem local após a inspeção. Testes elétricos físicos e acesso file:// não foram realizados.
