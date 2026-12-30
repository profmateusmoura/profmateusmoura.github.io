# Roteiro visual — o objeto que recebe self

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
