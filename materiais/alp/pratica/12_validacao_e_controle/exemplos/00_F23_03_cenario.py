# F23 — Insistir até receber um inteiro positivo · Negativo e acerto
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Sequência de textos terminada por um inteiro positivo; até 10 tentativas na demonstração.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "-1"
# "4"
# Saída esperada dos prints (sem as perguntas de input):
# Use valor positivo
# Quantidade: 4
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

valida = False
while (not valida):
    texto = input('Texto: ')
    try:
        quantidade = int(texto)
        if (quantidade > 0):
            valida = True
        else:
            print('Use valor positivo')
    except ValueError:
        print('Digite um inteiro')
print('Quantidade:', quantidade)
