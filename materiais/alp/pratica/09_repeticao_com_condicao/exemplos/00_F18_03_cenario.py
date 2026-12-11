# F18 — Reposição por pequenas entregas · Ultrapassar o mínimo
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Saldo e mínimo inteiros não negativos, até 20. Cada entrega acrescenta exatamente 2.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "3"
# "8"
# Saída esperada dos prints (sem as perguntas de input):
# Após entrega: 5
# Após entrega: 7
# Após entrega: 9
# Saldo final: 9
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

texto_saldo = input('Saldo: ')
saldo = int(texto_saldo)
texto_minimo = input('Minimo: ')
minimo = int(texto_minimo)
while (saldo < minimo):
    saldo = (saldo + 2)
    print('Após entrega:', saldo)
print('Saldo final:', saldo)
