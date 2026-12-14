"""AULA 19 — Dicionários ( dict ), Busca e Buffer Circular

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (Caixa-Preta de Anomalias com Busca por ID) Uma máquina industrial
monitora vibração/corrente no GPIO 34 . O sistema precisa funcionar como uma caixa-preta :
Potenciômetro ( GPIO 34 ): sinal do sensor ( 0 a 4095 ). Limiar de anomalia: >= 3200 . LED
Vermelho ( GPIO 26 ) e Buzzer ( GPIO 27 ): sinalizam o disparo da anomalia. Botão Consulta (
GPIO 18 , PULL_UP ): pausa o monitoramento para buscar um registro pelo seu ID via terminal.
Regras de operação A cada 0.4 s , grave no buffer circular de 5 posições um dicionário: {"id":
seq, "valor": leitura, "status": "ALERTA" ou "OK"} . Se a leitura atingir >= 3200 , acenda o LED
Vermelho, emita um pulso de 150 ms no Buzzer e imprima automaticamente as 5 amostras mais
recentes em ordem cronológica (mostrando o que aconteceu na próxima verificação do programa
antes da falha). Ao pressionar o botão BUSCAR ( GPIO 18 ), peça um número de ID via input() e
use uma função buscar_registro(id_alvo) para exibir os dados daquele registro — ou "ID nao
encontrado no buffer atual." caso já tenha sido sobrescrito. Verificação obrigatória ao final da
aula: Deixe o programa rodar por mais de 10 leituras e depois gire o potenciômetro acima de 3200
: o relatório mostra exatamente as 5 últimas leituras em ordem crescente de ID ? Clique em
BUSCAR e digite um ID que está entre os últimos 5 — o registro aparece completo? Digite um ID
antigo (ex.: 1 ) que já foi sobrescrito — o programa informa que não foi encontrado sem gerar
erro?

CONFERÊNCIA
Grave sete IDs em cinco posições e preveja quais ainda podem ser encontrados. O menu input pausa
a aquisição nesta demonstração; explique essa limitação antes de chamá-la de registrador
contínuo.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
