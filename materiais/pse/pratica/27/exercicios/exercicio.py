"""AULA 27 — Persistência em JSON na Memória Flash

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (Registrador de Limiar e Logs Persistentes) Crie um sistema de
monitoramento industrial que guarda tanto a configuração do limiar quanto os últimos 5 eventos
de alarme dentro de um arquivo sistema.json : Potenciômetro ( GPIO 34 ): leitura do sensor ( 0 a
100% ). Botão SALVAR LIMIAR ( GPIO 18 , PULL_UP ): define o valor atual do potenciômetro como o
novo limiar_alarme e grava na Flash. Botão RESET FÁBRICA ( GPIO 19 , PULL_UP ): apaga o
histórico de logs, restaura limiar_alarme = 75 e grava na Flash. LED Verde ( GPIO 25 ): operação
normal ( leitura = limiar_alarme ). Regras de operação Estrutura padrão de sistema.json :
{"limiar": 75, "logs": []} . Detecção de borda de alarme: quando a leitura cruzar de normal para
alarme ( >= limiar ), adicione o valor à lista dados["logs"] (mantendo no máximo os 5 últimos
registros com pop(0) ) e salve na próxima verificação do programa na Flash — somente na
transição , nunca repetidamente enquanto permanecer em alarme! Ao pressionar SALVAR , atualize
dados["limiar"] com a leitura atual e grave na Flash. Ao pressionar FABRICA , restaure
{"limiar": 75, "logs": []} e grave na Flash. Imprima o status no console a cada 1000 ms usando
time.ticks_ms() . Verificação obrigatória ao final da aula: Ajuste o potenciômetro para 60% e
clique em SALVAR — o limiar muda para 60% ? Cruze acima de 60% duas vezes (descendo abaixo de
60% entre elas) e confirme que logs registrou exatamente 2 eventos (sem gravar em loop). Clique
em FABRICA e confirme que limiar volta para 75% e logs fica vazio ( [] ). Marco da Aula 27 —
Conferência Rápida 1 dos Projetos do Parte 3: reserve os últimos 15 minutos da aula para mostrar
ao professor a FSM básica e a malha de controle/temporização não bloqueante da sua equipe
operando no Wokwi.

CONFERÊNCIA
A gravação direta pode perder o arquivo se a energia cair durante a escrita. O fallback permite
reiniciar com padrões; ele não garante recuperar a última versão. Evolua para arquivo
temporário, duas cópias/versionamento e recuperação, verificando o sistema de arquivos.
Contabilize gravações; uma leitura oscilando no limiar pode gerar muitas bordas e exige
histerese ou intervalo mínimo.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
