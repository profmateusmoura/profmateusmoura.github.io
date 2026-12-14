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

## Ampliação pelos detalhamentos fornecidos
A pasta 8 é cumulativa. Cada capítulo ampliado foi comparado em bytes com sua versão na pasta de mesmo número (1 a 8).
Foram integradas todas as seções, os enunciados/gabaritos e 48 laboratórios. Os IDs dos controles da origem constam no manifesto e são verificados.
A busca contém 57 seções. O shell compartilhado não foi alterado.
Correções adicionais: intervalos de imediatos sem truncamento silencioso, x0..x31 no simulador CPU, entrada não finita no conversor, natureza heurística da cobertura de Karnaugh, clock gating, flags internas versus ISA, endianness, load-use e limites do preditor.
Os cronogramas são predefinidos; não constituem execução dinâmica de programas arbitrários. Tempos elétricos são didáticos.
Os scripts antigos de oito bancadas foram substituídos pelos oito scripts de capítulo.
Testes automatizados: inicialização das 48 bancadas e 127 ações estáticas, 16.384 codificações/decodificações de imediatos, três programas com laço/salto/memória, seis categorias binary32 e preditor TTTN.

### Conferência da ampliação no navegador
Os oito capítulos foram abertos na prévia em 390 px. Conferidos zero negativo, Karnaugh, BJT, roteamento, ULA com overflow, memória, recusa de imediato 2048 e aceitação de -2048, preditores (9/12 e 7/12), busca e tema escuro. Diagramas de gerações e componentes do pipeline receberam contenção adicional após identificar transbordamentos. Os links/IDs, 48 bancadas e 57 seções da busca passaram pelo validador. Scripts de temporização suspendem atualizações em aba oculta. Prévia remota: sem ensaio elétrico ou validação física.

## Tela inteira dos laboratórios
Cada uma das 48 bancadas recebe um único botão Abrir em tela inteira / Voltar ao material. Usa Fullscreen API quando permitida e expansão fixa quando bloqueada ou indisponível. A tecla Esc fecha a expansão, Tab permanece nos controles e o foco retorna ao ponto anterior. Os diagramas ampliam no modo de demonstração sem reiniciar a simulação.
Validação automatizada: node materiais/aoc/testes-tela-cheia.cjs cobre os 48 painéis nos três caminhos (nativo, bloqueado, indisponível), saída, foco, Tab e ausência de controles duplicados. A regressão de AOC também passou. Não houve nova conferência visual em navegador nesta alteração.

