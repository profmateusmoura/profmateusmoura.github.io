"""AULA 13 — Listas ( list ), Índices e Extremos

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (Histórico de 6 Leituras de Tensão com Proteção) Um registrador de
bancada armazena até 6 leituras de tensão (em Volts, usando adc.read_uv() ) no GPIO 34 : Botão
Gravar ( GPIO 18 , PULL_UP ): registra a tensão atual na próxima posição livre. Botão Limpar (
GPIO 19 , PULL_UP ): zera o contador e libera a lista para um novo lote. LED Verde ( GPIO 25 ):
aceso enquanto houver espaço disponível ( contador < 6 ). LED Vermelho ( GPIO 26 ): acende
quando a memória atingir 6 leituras (cheia). Regras de operação Crie uma lista de tamanho fixo
CAPACIDADE = 6 e use uma função ler_volts() baseada em adc.read_uv() / 1_000_000 . A cada clique
em Gravar (detecção de borda + debounce ), armazene a leitura arredondada para 2 casas decimais
e imprima [X/6] Gravado: Y.YY V . Ao tentar gravar a 7ª leitura (ou mais), o programa não pode
travar nem sobrescrever os dados anteriores: deve imprimir "MEMORIA CHEIA! Nenhum dado
alterado." e mostrar novamente a lista intacta com Mínimo , Máximo e Amplitude . Ao clicar em
Limpar , zere o índice, limpe a lista, acenda o LED Verde e apague o Vermelho. Verificação
obrigatória ao final da aula: Grave 6 valores diferentes girando o potenciômetro entre cada
clique — o LED muda de Verde para Vermelho na 6ª gravação? Clique em Gravar uma 7ª vez e
confirme no console que os 6 valores originais permaneceram idênticos e sem erro de índice.
Clique em Limpar e confirme que o registrador aceita um novo lote de 6 leituras normalmente.

CONFERÊNCIA
Experimente lista vazia e apenas uma amostra antes de aplicar min, max ou média. Defina se a
função deve rejeitar a entrada ou retornar um resultado especial.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
