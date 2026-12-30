"""Aprofundamento autoral dos cadernos 02 e 03 e roteiros offline."""
sections = {
2: [
('Da classe ao primeiro objeto: acompanhe a construção', '''Imagine a ficha de um produto das Lojas Blue. A classe descreve quais instruções inicializam essa ficha; a instância é uma ficha concreta, com seu próprio estado. Definir class Produto não cria um produto do estoque. A expressão Produto("Creme", 8) solicita uma instância. Neste modelo simples, a criação é seguida pela execução de __init__, que recebe a própria instância em self.

Percorra a construção sem saltar etapas: uma instância #1 existe inicialmente sem os atributos nome e estoque; self aponta para ela durante __init__; self.nome recebe "Creme"; self.estoque recebe 8. Apenas ao terminar a chamada à classe o nome a passa a referenciar o resultado. O laboratório distingue esse nome externo do parâmetro temporário self. Se já existisse uma ligação de a, a nova atribuição só a substituiria depois de a expressão da direita terminar com sucesso.

__init__ inicializa uma instância já criada; não é ele que devolve o objeto. Sem return explícito, termina com None. A chamada à classe, por sua vez, entrega a instância ao programa. Essa diferença evita a impressão de que todo método retorna o objeto que modifica. O ciclo completo com __new__ será retomado no caderno 04.

Os identificadores #1 e #2 servem para acompanhar a identidade. Não são endereços físicos, nem representam posições contíguas. Textos e inteiros também são objetos em Python, mas aqui os mostramos como valores nas células para concentrar a atenção nas instâncias de Produto.'''),
('Quatro experiências: compartilhar, construir, copiar e religar', '''Em b = a, a expressão da direita obtém a referência guardada em a e a atribuição liga b à mesma instância. Não se executa __init__, não se duplicam atributos e a não perde sua ligação. Desenhe dois nomes e uma única caixa. Ao executar b.estoque = 3, siga a seta de b: a escrita chega à mesma caixa que a observa. Por isso a.estoque passa a mostrar 3.

Em b = Produto("Creme", 8), a chamada cria outra instância. Desenhe duas caixas com valores inicialmente iguais e setas independentes. a is b será False. Escrever b.estoque não escreve a.estoque. Essa independência não vem de os valores serem diferentes: duas instâncias podem começar com exatamente o mesmo estado.

Em b = copy(a), usando copy da biblioteca copy, há uma nova instância com uma cópia rasa do estado neste exemplo. Não ocorre uma nova chamada ao nosso __init__. Nome e estoque são texto e inteiro, ambos imutáveis. Se acrescentássemos uma lista como atributo, a cópia rasa manteria referência à mesma lista. Portanto, não generalize esta demonstração como garantia de independência de todo objeto interno; coleções aninhadas exigem outro desenho.

No último cenário, execute b = a e depois b = Produto("Batom", 3). Durante a construção da nova instância, b ainda aponta para a antiga. Quando a chamada termina, só a seta de b muda para #2. O produto #1 continua acessível por a, com estoque 8. Religação de nome e escrita de atributo são eventos diferentes; o laboratório os identifica sem chamar toda mudança de tela de alteração do objeto.'''),
('Uma leitura guiada antes de clicar', '''Comece pelo cenário b = a, com saldo 8 e novo saldo 3. Registre a previsão para a.estoque. Avance até a ligação de b e pare: quantas instâncias existem? Avance até a escrita e localize o campo que recebeu o valor. Só então observe o terminal. Volte uma etapa para verificar que os valores anteriores são recuperados; o controle apenas navega por fotografias da execução, não executa instruções inversas em Python.

Repita com nova instância e com cópia rasa. Use os mesmos valores para que a identidade seja a única diferença inicial. Por fim experimente novo saldo 8: a saída mostra valores iguais, mas is continua distinguindo as instâncias. Na troca de referência, a seta muda sem escrever o estoque da primeira caixa.

No caderno, desenhe uma coluna de nomes e outra de instâncias. Para cada instrução registre: nome ligado, objeto alcançado, atributo escrito, valor anterior e posterior, identidade e saída. No pacote, o arquivo ROTEIRO_VISUAL.md oferece perguntas progressivas e uma tabela para preencher. A finalidade é explicar a causa do resultado, não memorizar a animação.''')],
3: [
('Antes do ponto: descubra quem recebe self', '''Leia e.repor(3) da esquerda para a direita: e identifica o receptor, repor seleciona o método e 3 é o argumento explícito. Ao chamar um método de instância por e, Python fornece automaticamente essa instância como primeiro argumento. No corpo do método, o parâmetro self permite acessar essa mesma instância. self é um nome convencional, não uma palavra reservada; use a convenção para que seu código seja legível.

Considere e = Estoque(2) e outro = Estoque(9). Existe uma definição do método na classe e duas instâncias com saldos próprios. Na chamada e.repor(3), self aponta para #1. Na chamada outro.repor(3), self aponta para #2. O corpo não foi copiado para cada instância: o receptor determina qual estado ele acessa. O laboratório mostra os dois objetos ao mesmo tempo para tornar visível qual permaneceu intacto.

Para esse método comum, Estoque.repor(e, 3) realiza a mesma operação que e.repor(3): a instância é fornecida explicitamente. Isso ajuda a entender o argumento que a sintaxe com ponto acrescenta. Não escreva e.repor(e, 3), pois a instância seria fornecida duas vezes. A equivalência tratada aqui é de métodos de instância comuns; classmethod e staticmethod têm outras regras, descritas nesta página como segunda leitura.'''),
('Dentro da chamada: ler, calcular, escrever e retornar', '''Ao entrar em repor, surgem os nomes locais self e quantidade. O quadro local do laboratório mostra self como referência à instância e quantidade como valor do argumento inteiro. A instrução self.saldo += quantidade primeiro obtém o saldo, calcula a soma e atribui o resultado ao atributo. Para os inteiros deste exemplo, o valor anterior não é modificado internamente; o atributo passa a referenciar o novo resultado. A marca de escrita registra a atribuição mesmo se os valores coincidirem.

Com saldo 2 e quantidade 3, a leitura obtém 2, a soma produz 5 e o atributo saldo de #1 passa a mostrar 5. A instância #2 mantém 9. Como repor termina sem return explícito, a chamada devolve None. Em r = e.repor(3), r recebe None; o saldo 5 permanece no objeto. Não conclua que nada aconteceu porque o retorno é None, nem que o retorno contém automaticamente o novo saldo.

Agora compare disponivel: return self.saldo >= quantidade lê os dois valores e entrega True ou False. Não há atribuição ao atributo. Se saldo é 2 e quantidade é 3, r recebe False e o saldo continua 2. Não há impressão automática: só print(r, e.saldo, outro.saldo) envia esses resultados ao terminal. Consulta, efeito no estado, retorno e apresentação são observações distintas.'''),
('Quando o método termina, o que continua existindo?', '''Ao retornar, a execução volta à linha que chamou o método. No modelo simples desta página, o quadro local deixa de estar ativo: self e quantidade já não são nomes disponíveis ao programa externo. Isso não apaga a instância, pois e ou outro continuam referenciando-a. self não fica guardado como um atributo mágico, nem é um nome global que aponta sempre para o último objeto usado.

A expressão da chamada é avaliada antes da atribuição a r. Pare na etapa de retorno: o valor já foi produzido pelo método, mas ainda não foi ligado a r no quadro do programa. Avance e veja a atribuição. Depois acompanhe print. Essa separação é um recurso de teste de mesa para tornar a ordem observável, não uma promessa sobre detalhes internos da máquina virtual ou tempo físico de execução.

No laboratório, comece por repor, depois compare a consulta, a chamada no outro objeto e a chamada explícita pela classe. Antes de avançar, aponte com o dedo a instância que self vai alcançar. Em seguida preveja três coisas separadas: saldo de e, saldo de outro e valor recebido por r. Use a faixa de etapas para comparar a entrada do método, a escrita e o retorno. Os limites de entrada do simulador não substituem as validações de domínio ensinadas nos cadernos 04 e 05.''')]
}

guides = {
2: '''# Roteiro visual — objetos e referências

Abra o laboratório do caderno 02. Pode também executar os exemplos desta pasta. Antes de executar, desenhe nomes à esquerda e instâncias à direita; use #1 e #2 como identidades simbólicas.

## Uma instrução por vez

1. Com saldo inicial 8 e novo saldo 3, acompanhe a construção de a. Quando self aparece? Em que momento a recebe a instância?
2. Faça b = a. Quantas instâncias existem? Qual atributo foi escrito nessa instrução?
3. Preveja a.estoque depois de b.estoque = 3. Explique seguindo as setas.
4. Repita criando b com Produto. Compare identidade e estado antes de escrever.
5. Repita com copy(a). Por que a cópia rasa é suficiente para os atributos imutáveis mostrados? Acrescente uma lista num experimento próprio e procure o compartilhamento interno.
6. Ligue b a a e depois a um novo produto. Durante a inicialização, para onde b ainda aponta? O estoque da primeira instância foi alterado?
7. Use 8 também como novo saldo. Valores iguais provam identidade? Confirme usando is.
8. Escreva um programa de até 20 linhas que diferencie religação de nome e escrita de atributo. Inclua asserts sobre identidade e valores.

| Etapa/linha | Nomes e setas | Instâncias | Escrita: antes → depois | Saída |
| --- | --- | --- | --- | --- |
| Preencha uma linha por etapa | | | | |

## Sem computador

Recorte cartões a, b e self; duas fichas Produto (#1 e #2); cartões de valores e setas de papel. Um colega lê as instruções, outro movimenta referências e um terceiro registra a tabela. Retire self ao terminar a inicialização. Não copie uma ficha quando a instrução apenas liga outro nome. Na rodada seguinte troquem as funções.

Entrega: quatro desenhos finais, tabela de uma execução completa e justificativa de duas etapas em que não houve escrita. O roteiro não substitui os dez exercícios Python da pasta.
''',
3: '''# Roteiro visual — o objeto que recebe self

Use o laboratório do caderno 03 e os exemplos desta pasta. Trabalhe inicialmente com e.saldo = 2, outro.saldo = 9 e quantidade = 3.

1. Desenhe os dois objetos antes da chamada. Quantas definições de repor existem?
2. Em e.repor(3), aponte o receptor e desenhe self no quadro local. Qual objeto ele alcança?
3. Separe a leitura de self.saldo, a soma e a escrita. Qual instância ficou intacta?
4. Registre em caixas distintas: retorno do método, variável r e saldo do objeto. Em que momento cada caixa pode receber um valor?
5. Repita com e.disponivel(3). Procure uma escrita: ela existe? Explique o booleano retornado.
6. Repita com outro.repor(3). O código do método mudou? E o alvo de self?
7. Compare e.repor(3) com Estoque.repor(e, 3). Escreva a correspondência dos argumentos.
8. Execute duas chamadas seguidas e registre a saída final. O segundo método recebe uma cópia do estado inicial?
9. No retorno, retire os cartões self e quantidade. Explique por que os objetos continuam acessíveis.
10. Crie um método consultar_saldo que devolva o saldo sem modificá-lo. Compare com repor e escreva asserts que confirmem os dois contratos.

| Linha | Receptor/self | Argumentos | Leitura | Escrita | Retorno | r | Terminal |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Preencha uma linha por etapa | | | | | | | |

## Sem computador

Distribua os papéis: programa chamador, quadro local, objeto #1, objeto #2 e terminal. Use uma seta self para o receptor. Só o quadro local pode solicitar uma escrita durante o método; só o terminal apresenta o que print recebeu. Ao retornar, entregue um cartão None ou booleano ao chamador e desfaça o quadro local. Repita trocando o receptor, sem trocar o texto do método.

Entrega: quatro previsões de saída, tabela completa de repor e disponivel e um programa próprio com teste de consulta sem mutação. Resolva também os dez exercícios Python.
'''
}
