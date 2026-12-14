"""AULA 07 — Detecção de Borda e Debounce

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (Contador de Lote de 5 Peças com Reset) Uma esteira embala caixas em
lotes de 5 peças . O circuito possui: Botão Peça ( GPIO 19 , PULL_UP ): simula o sensor de
passagem de cada peça. Botão Reset ( GPIO 18 , PULL_UP ): libera o início de um novo lote. LED
Verde ( GPIO 25 ): aceso enquanto o lote está em contagem ( < 5 ). LED Vermelho ( GPIO 26 ):
acende quando o lote completa 5 peças . Buzzer ( GPIO 27 ): emite um pulso curto ao atingir 5
peças. Regras de operação Inicie com contagem = 0 , LED Verde aceso e LED Vermelho apagado. A
cada borda de descida do botão Peça (e somente enquanto contagem < 5 ), some +1 e imprima Pecas
no lote: X/5 . Ao chegar exatamente em 5 peças , apague o LED Verde, acenda o LED Vermelho,
acione o buzzer por 200 ms e imprima "LOTE COMPLETO! Aguardando Reset." . Novos cliques no botão
Peça devem ser ignorados enquanto o lote estiver cheio. Ao pressionar o botão Reset (borda de
descida), zere a contagem, volte ao LED Verde aceso e imprima "Novo lote iniciado." .
Verificação obrigatória ao final da aula: Segure o botão Peça por 3 segundos e confirme no
terminal que a contagem subiu apenas +1 . Ao atingir 5 peças, clique mais vezes no botão Peça e
confirme que a contagem não passa de 5. Pressione Reset e verifique se o sistema volta na
próxima verificação do programa para 0/5 com o LED Verde aceso. Marco da Aula 07 — Conferência
Rápida 1 dos Projetos: reserve os últimos 15 minutos da aula para mostrar ao professor a
primeira função operante do projeto da sua equipe no Wokwi e alinhar o próximo teste de
contorno.

CONFERÊNCIA
Mantenha o botão pressionado: uma borda deve gerar uma contagem. Depois clique rapidamente e
explique os eventos perdidos. Na parte 3, substitua a espera por estabilidade medida com
ticks_ms e estados.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
