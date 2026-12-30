# Roteiro visual — objetos e referências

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
