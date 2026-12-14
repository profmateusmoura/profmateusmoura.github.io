"""AULA 18 — Intertravamento e Prioridade de Emergência

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (Portão com Fim de Curso e Emergência) Um portão industrial
motorizado possui os seguintes sinais (todos com Pin.PULL_UP , ativos em 0 ): Botão Abrir: GPIO
18 → aciona Motor Abrir (LED Verde, GPIO 25 ). Botão Fechar: GPIO 19 → aciona Motor Fechar (LED
Amarelo, GPIO 26 ). Chave de Emergência: GPIO 21 → desliga tudo e acende Alarme (LED Vermelho,
GPIO 27 ). Chave Fim de Curso Aberto: GPIO 22 → indica que o portão já chegou ao limite de
abertura. Regras de operação Emergência ( GPIO 21 ): desliga Abrir e Fechar na próxima
verificação do programa e acende o Alarme. Intertravamento: se Abrir e Fechar forem pressionados
juntos, ambos os motores ficam desligados. Limite de abertura ( GPIO 22 ): o comando Abrir só
pode acionar o motor se o Fim de Curso Aberto não estiver acionado (porém Fechar continua
permitido normalmente). Imprima no console o estado atual do portão (incluindo quando o fim de
curso bloquear a abertura). Verificação obrigatória ao final da aula (3 testes críticos): Teste
1: Pressione Abrir e Fechar juntos — ambos os LEDs de motor permanecem apagados? Teste 2: Acione
a chave Fim de Curso Aberto ( GPIO 22 ) e tente Abrir (deve bloquear), depois tente Fechar (deve
permitir). Teste 3: Com o portão fechando, acione a chave de Emergência ( GPIO 21 ) — o motor
desliga na hora e o Alarme acende? Próxima etapa (Aulas 19 a 23): nas Aulas 11 e 12 entraremos
nas Oficinas de Integração usando os diagram.json de peças soltas (sem fios) para validar a
ligação no Wokwi antes da montagem física na protoboard e das apresentações nas Aulas 14 e 15.

CONFERÊNCIA
Teste avançar → recuar e recuar → avançar, além dos botões simultâneos. Um portão ou prensa real
exige circuito de segurança e intertravamento físico dimensionados: este firmware demonstra
lógica de prioridade e não constitui parada de emergência certificada.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
