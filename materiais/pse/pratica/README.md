# PSE — prática completa

38 pastas numeradas, uma para cada aula. Comece pelo README da aula.
Os enunciados estão também em exercicios/exercicio.py; os gabaritos estão separados.
Não execute todos os arquivos de uma vez: cada bloco é um programa independente.

## Ambiente e dependências
- Placa de referência: ESP32 DevKitC clássico / WROOM, MicroPython.
- Terminal sem hardware: somente os blocos que não importam módulos de placa.
- Wokwi: projeto ESP32 MicroPython; copie código escolhido para main.py e JSON de circuito para diagram.json.
- Os JSON de circuito NÃO são configurações da aplicação. Arquivos config.json/sistema.json são criados pela aula 35 no diretório atual do ESP32.
- OLED: copie bibliotecas/ssd1306.py para a raiz do dispositivo/projeto.
- MQTT: instale o pacote umqtt.simple da micropython-lib no ESP32 (Thonny: gerenciar pacotes; mpremote: mip install umqtt.simple). No Wokwi, adicione a biblioteca compatível ao projeto. Ela não está embutida neste pacote.
- Fonte da biblioteca MQTT: https://github.com/micropython/micropython-lib/tree/master/micropython/umqtt.simple
- Configure turma/equipe e rede na aula 37; um broker público é apenas uma bancada compartilhada de teste.
- A aula 35 grava na flash; faça backup de arquivos de mesmo nome antes de testar. O bloco terminal dessa aula também grava no diretório atual.
- Para interromper um laço: Ctrl+C no terminal ou parar a simulação.

## Conferência
Os testes automatizados verificam sintaxe Python/JSON, links e contratos de cálculo.
Isso não equivale a executar firmware em placa ou testar eletricamente os circuitos.
Antes de uma montagem física, revise pinagem, faixa do ADC, alimentação e drivers.

As aulas 01–08 são fundamentos; as duas primeiras começam no papel. Critérios de exercícios dessas aulas estão em arquivos TXT separados.
