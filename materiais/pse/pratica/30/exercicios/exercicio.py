"""AULA 30 — Máquina de Estados Finitos (FSM)

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (Misturador Industrial com FSM e Emergência) Modele um misturador
industrial de batelada com 5 estados ( REPOUSO , ENCHENDO , MISTURANDO , DRENANDO e EMERGENCIA
), sem usar nenhum time.sleep() bloqueante: Botão Iniciar ( GPIO 18 , PULL_UP ): inicia o ciclo
somente se estiver em REPOUSO . Botão Reset ( GPIO 19 , PULL_UP ): tira a máquina de EMERGENCIA
e retorna para REPOUSO (somente se a chave de emergência já estiver desativada). Chave
Emergência ( GPIO 21 , PULL_UP ): ativa em 0 ; interrompe qualquer etapa na próxima verificação
do programa. Atuadores (LEDs): Válvula Entrada (Azul, GPIO 25 ), Motor Misturador (Verde, GPIO
26 ), Válvula Saída (Amarelo, GPIO 27 ) e Alarme (Vermelho, GPIO 14 ). Regras de operação
Sequência automática: REPOUSO → (botão INICIAR ) → ENCHENDO ( 3000 ms , só LED Azul) →
MISTURANDO ( 4000 ms , só LED Verde) → DRENANDO ( 3000 ms , só LED Amarelo) → volta para REPOUSO
. Prioridade global de Emergência: se a chave sw_emg for ativada ( 0 ) em qualquer estado,
transite na próxima verificação do programa para EMERGENCIA (desliga Azul, Verde e Amarelo; liga
LED Vermelho). Rearme seguro ( latched ): desativar a chave de emergência não religa a máquina
sozinha! O sistema deve permanecer em EMERGENCIA até que a chave esteja desativada ( 1 ) e o
operador pressione RESET , voltando para REPOUSO . Imprima no console todas as transições de
estado no formato [FSM] ORIGEM -> DESTINO . Verificação obrigatória ao final da aula: Inicie um
ciclo completo e confirme a sequência limpa: Azul (3 s) → Verde (4 s) → Amarelo (3 s) → Tudo
apagado. Acione a chave de Emergência no meio de MISTURANDO : o LED Verde apaga na hora e o
Vermelho acende? Desative a chave de Emergência sem apertar RESET : o sistema permanece travado
em EMERGENCIA ? Aperte RESET (com a chave desativada) e confirme o retorno seguro para REPOUSO .

CONFERÊNCIA
Desenhe uma tabela estado × evento. Teste partida com emergência ativa, acionamento no meio de
uma fase e tentativa de rearme ainda com a emergência ativa.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
