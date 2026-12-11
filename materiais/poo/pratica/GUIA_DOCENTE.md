# Guia docente — POO

Ciclo sugerido: situação → previsão individual → desenho com cartões → código → experimento → teste → prática.

Use números de instância (#1, #2) no lugar de endereços de memória. Dados sintéticos das Lojas Blue; preços em centavos.

## 01 — Estado, responsabilidade e abstração

Abertura: Uma situação que você já conhece. Use o diagrama e o laboratório para comparar cenários.

Pergunta de fechamento: Uma retirada recusada deve diminuir o estoque?

Referência: Não. A validação acontece antes da alteração; o estado anterior deve ser preservado.

Prática: dez exercícios; conferir justificativa e limites, além do resultado.

## 02 — Classes e instâncias

Abertura: Uma descrição e dois objetos. Use o diagrama e o laboratório para comparar cenários.

Pergunta de fechamento: Duas instâncias da mesma classe precisam ter o mesmo estado?

Referência: Não. Elas compartilham a definição da classe, mas podem guardar valores diferentes.

Prática: dez exercícios; conferir justificativa e limites, além do resultado.

## 03 — Métodos, self e formas de chamada

Abertura: Chamar uma operação pelo objeto. Use o diagrama e o laboratório para comparar cenários.

Pergunta de fechamento: Um método que consulta disponibilidade precisa alterar o saldo?

Referência: Não. Uma consulta pode retornar uma resposta sem modificar o estado.

Prática: dez exercícios; conferir justificativa e limites, além do resultado.

## 04 — Inicialização e ciclo de vida

Abertura: Antes de usar, estabelecer um estado válido. Use o diagrama e o laboratório para comparar cenários.

Pergunta de fechamento: del a garante destruir imediatamente o objeto?

Referência: Não. Remove a ligação de a; outras referências podem manter o objeto acessível.

Prática: dez exercícios; conferir justificativa e limites, além do resultado.

## 05 — Encapsulamento, invariantes e propriedades

Abertura: Uma regra que deve continuar verdadeira. Use o diagrama e o laboratório para comparar cenários.

Pergunta de fechamento: Validar apenas na criação garante a regra para sempre?

Referência: Não. Cada operação que altera o estado também precisa preservar a invariante.

Prática: dez exercícios; conferir justificativa e limites, além do resultado.

## 06 — Composição de objetos

Abertura: Um objeto pode usar outro. Use o diagrama e o laboratório para comparar cenários.

Pergunta de fechamento: Uma linha de pedido é uma subclasse natural de Produto?

Referência: Não. Ela usa um produto e uma quantidade; a relação é de colaboração, não de substituição.

Prática: dez exercícios; conferir justificativa e limites, além do resultado.

## 07 — Identidade, representação e dados

Abertura: is pergunta sobre identidade. Use o diagrama e o laboratório para comparar cenários.

Pergunta de fechamento: Anotar um campo como int valida automaticamente seu valor em execução?

Referência: Não. A anotação é informação de tipo; o contrato pode exigir validação explícita.

Prática: dez exercícios; conferir justificativa e limites, além do resultado.

## 08 — Herança e especialização

Abertura: Uma especialização preserva um contrato. Use o diagrama e o laboratório para comparar cenários.

Pergunta de fechamento: Reaproveitar código é motivo suficiente para criar herança?

Referência: Não. A relação também precisa preservar o significado e o contrato esperado pelos clientes.

Prática: dez exercícios; conferir justificativa e limites, além do resultado.

## 09 — Polimorfismo e contratos

Abertura: Uma pergunta, respostas implementadas de formas diferentes. Use o diagrama e o laboratório para comparar cenários.

Pergunta de fechamento: É necessário testar isinstance para cada estratégia no cliente?

Referência: Não. O cliente pode usar a operação contratada; testes de tipo para cada variante eliminariam parte dessa flexibilidade.

Prática: dez exercícios; conferir justificativa e limites, além do resultado.

## 10 — Classes abstratas e interfaces

Abertura: Uma tomada com nome, entradas e resultado. Use o diagrama e o laboratório para comparar cenários.

Pergunta de fechamento: ABC garante que um cálculo devolva um preço válido?

Referência: Não. Exige a implementação dos métodos abstratos; as regras dos valores precisam de validação e testes.

Prática: dez exercícios; conferir justificativa e limites, além do resultado.

## 11 — Acoplamento e inversão de dependência

Abertura: A regra principal e o detalhe que pode mudar. Use o diagrama e o laboratório para comparar cenários.

Pergunta de fechamento: Receber um objeto no construtor é suficiente para aplicar todo o princípio?

Referência: Não. É injeção; a inversão exige que o cliente se apoie numa abstração adequada, sem conhecer detalhes exclusivos.

Prática: dez exercícios; conferir justificativa e limites, além do resultado.

## 12 — Strategy: variar uma regra

Abertura: A variação que já conhecemos. Use o diagrama e o laboratório para comparar cenários.

Pergunta de fechamento: Strategy exige uma subclasse para cada valor de frete?

Referência: Não. Uma mesma estratégia parametrizada pode atender vários valores; a classe representa a regra, não cada número.

Prática: dez exercícios; conferir justificativa e limites, além do resultado.

## 13 — Factory: decidir como criar

Abertura: O problema é escolher a construção. Use o diagrama e o laboratório para comparar cenários.

Pergunta de fechamento: Uma função criar_frete com if já é Factory Method?

Referência: É uma fábrica simples. Factory Method organiza um criador com um método de criação especializado por subclasses.

Prática: dez exercícios; conferir justificativa e limites, além do resultado.

## 14 — Observer: acompanhar acontecimentos

Abertura: Um acontecimento, vários interessados. Use o diagrama e o laboratório para comparar cenários.

Pergunta de fechamento: Cancelar uma inscrição apaga notificações já recebidas?

Referência: Não. Impede chamadas futuras; o histórico que o observador já guardou continua existindo.

Prática: dez exercícios; conferir justificativa e limites, além do resultado.

## 15 — Singleton: uma instância e suas consequências

Abertura: Uma instância não é apenas um nome global. Use o diagrama e o laboratório para comparar cenários.

Pergunta de fechamento: Singleton de um processo garante unicidade entre vários processos?

Referência: Não. O escopo do exemplo é o processo; outros processos têm memória e instâncias próprias.

Prática: dez exercícios; conferir justificativa e limites, além do resultado.

## 16 — Objetos, arquivos e JSON

Abertura: JSON não guarda uma instância Python diretamente. Use o diagrama e o laboratório para comparar cenários.

Pergunta de fechamento: Um JSON válido garante um Produto válido?

Referência: Não. A sintaxe do documento e as regras do domínio são verificações diferentes.

Prática: dez exercícios; conferir justificativa e limites, além do resultado.

## 17 — Projeto integrado: reposição e contratos

Abertura: Uma operação envolve duas posições de estoque. Use o diagrama e o laboratório para comparar cenários.

Pergunta de fechamento: Validar antes de alterar torna o exemplo uma transação persistente?

Referência: Não. Aqui a garantia é limitada ao fluxo didático em memória; concorrência e persistência exigem outros mecanismos.

Prática: dez exercícios; conferir justificativa e limites, além do resultado.
