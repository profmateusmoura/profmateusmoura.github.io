"""AULA 17 — Matrizes e Teclado 4×4 sem Biblioteca

OBJETIVO E ENUNCIADO
Parte 4 — Exercício Prático (Painel de Acesso por Código Multi-Dígito) Uma bancada de ensaios
exige a digitação de um código de operador no teclado 4×4 antes de liberar a máquina: Código
válido: "2026" . Tecla # : confirma e valida o código digitado. Tecla * : cancela e apaga o que
foi digitado até o momento. LED Verde ( GPIO 19 ): acende por 2 segundos quando o código for
aceito. LED Vermelho ( GPIO 21 ): acende por 2 segundos quando o código for inválido. Regras de
operação Reaproveite a função ler_tecla() da demonstração. A cada dígito pressionado (exceto * e
# ), concatene na variável digitado (limitando a no máximo 6 caracteres) e imprima o valor atual
no console. Se pressionar * , limpe digitado = "" e imprima "Entrada cancelada." . Se pressionar
# , compare digitado == "2026" , acione o LED correspondente por 2 segundos e zere digitado para
a próxima tentativa. Verificação obrigatória ao final da aula: Digite 2026# e confirme que o LED
Verde acende por 2 segundos. Digite 1234# e confirme que o LED Vermelho acende por 2 segundos.
Digite 99*2026# e confirme que o * apagou o erro anterior e permitiu o acesso. Nota do Plano +
Marco da Aula 17: o teclado 4×4 sem biblioteca é exigido somente nesta aula (não é obrigatório
nos projetos do Parte 2). Reserve os últimos 15 minutos para a Conferência Rápida 1 dos Projetos
: mostre ao professor a leitura inicial do seu sensor analógico "raiz".

CONFERÊNCIA
A rotina didática espera a tecla ser solta, portanto bloqueia o restante do fluxo. Trabalhe com
uma tecla de cada vez: sem diodos por tecla pode ocorrer ghosting. Um teclado de senha não torna
este exemplo um sistema de controle de acesso seguro.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
