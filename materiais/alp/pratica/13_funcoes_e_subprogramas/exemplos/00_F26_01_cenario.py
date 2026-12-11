# F26 — Uma função responde à regra de retirada · Solicitação aceita
# Objetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.
# Domínio: Saldo inteiro não negativo; quantidade inteira.
# Dados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.
# Execução guiada: responda a cada input, nesta ordem.
# As aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.
# "8"
# "3"
# Saída esperada dos prints (sem as perguntas de input):
# Solicitada: True
# Acima do saldo: False
# Saldo: 8
# Antes de executar, faça o percurso no fluxograma e registre sua previsão.

def pode_retirar(saldo, quantidade):
    """Devolve um resultado; não lê nem imprime."""
    return ((quantidade > 0) and (quantidade <= saldo))


texto_saldo = input('Saldo: ')
saldo = int(texto_saldo)
texto_quantidade = input('Quantidade: ')
quantidade = int(texto_quantidade)
permitida = pode_retirar(saldo, quantidade)
acima = pode_retirar(saldo, (saldo + 1))
print('Solicitada:', permitida)
print('Acima do saldo:', acima)
print('Saldo:', saldo)
