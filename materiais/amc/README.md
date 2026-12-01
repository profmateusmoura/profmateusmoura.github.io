# AMC — Arquitetura e Manutenção de Computadores

Primeira trilha: 12 cadernos do ábaco ao MIPS. História; representações; aritmética; ponto flutuante; lógica; somadores; seleção; ULA; memória; CPU; MIPS; ponte para o PC.

13 tipos de laboratório em 13 instâncias nos 12 cadernos. Inclui soroban com dez desafios, decodificador editável e diagrama de pipeline com hipóteses explícitas. Busca, tema e navegação usam os componentes compartilhados. Progresso independente: pi-amc-read. O laboratório MIPS executa um programa fixo com cinco etapas conceituais, sem delay slots; não é um emulador completo.

Prática: 36 questões comentadas, uma atividade de extensão por caderno, exemplos textuais e ZIPs por assunto. Manutenção física detalhada ainda é uma próxima frente, não um conteúdo concluído.

Conferência dos novos modelos: `node materiais/amc/tests/aprofundamentos.test.cjs` (sem dependências externas).

O caderno 10 usa uma CPU didática própria: dados/ULA de 3 bits, quatro registradores, oito operações e instruções de 8 bits. MIPS32 fica no caderno 11. CPU3 não implementa saltos, memória de dados nem HALT; o encerramento é externo ao fim do programa. LDI/MOV preservam flags; lógicas atualizam Z/N e deixam C/V não aplicáveis.

Montagem: circuitos/index.html contém quatro folhas SVG, equações e mapa de ligações. A rede JSON usa somente portas AND/OR/XOR/NOT; as saídas D ligam-se a 37 flip-flops e a ROM é externa. O arquivo JSON não é nativo de simulador. Conferência independente: node materiais/amc/tests/cpu3-gates.test.cjs.
