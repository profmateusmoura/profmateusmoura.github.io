# Aula 18 — Barramentos I2C e Display OLED SSD1306

Parte 2: Sensores e Sinais.

## Objetivo e domínio
SDA e SCL precisam de pull-ups para 3,3 V; muitos módulos já os incluem, e resistores em paralelo alteram o valor equivalente. Os GPIO 21/22 são uma escolha desta montagem. 0x3C é o endereço esperado para o OLED; scan vazio não prova uma causa única.

## Montagem e execução
ESP32 DevKitC clássico (WROOM), MicroPython. Os exemplos que importam machine,
network, framebuf, dht ou micropython não executam em CPython comum.
No Wokwi, crie um projeto ESP32 MicroPython. Use SOMENTE o circuito do exemplo
ou exercício escolhido. Copie o respectivo programa para main.py.
Os JSON de circuito são diagram.json, não arquivos de configuração do programa.
Não concatene os programas: eles são alternativas independentes, alguns com laço infinito.
No terminal, Ctrl+C interrompe o programa. Pare a simulação antes de alterar fios.
As entradas permitidas, pinos, tempos e saídas esperadas estão no enunciado abaixo.
Para OLED, copie bibliotecas/ssd1306.py para a raiz do projeto.
Para MQTT, instale umqtt.simple conforme instruções do README geral.

## Exercício
Parte 4 — Exercício Prático (IHM Local: NTC Raiz vs. DHT22 no OLED) Vamos evoluir a bancada comparativa da Aula 16 para exibir o relatório em tempo real diretamente no Display OLED SSD1306 (sem depender do computador): NTC 10 kΩ (Sensor Raiz): ligado ao GPIO 34 (ADC1). DHT22 (Referência Digital): ligado ao GPIO 18 . Display OLED SSD1306 (IHM): ligado ao I2C ( SDA = GPIO 21 , SCL = GPIO 22 ). Regras de operação Na inicialização, execute i2c.scan() e confirme no terminal que o endereço 0x3c foi detectado. A cada 2 segundos , leia o NTC 10 kΩ (com equação Beta) e o DHT22, e calcule o erro percentual. Crie uma função atualizar_oled(t_ntc, t_dig, erro) que limpa a tela ( oled.fill(0) ) e desenha 4 linhas bem alinhadas: y = 0 : "RAIZ vs DIGITAL" y = 16 : f"NTC: {t_ntc:5.1f} C" y = 32 : f"DIG: {t_dig:5.1f} C" y = 48 : f"ERR: {erro:5.1f} %" Não esqueça de chamar oled.show() ao final da função! Verificação obrigatória ao final da aula: As 4 linhas aparecem nítidas no OLED sem sobreposição de caracteres (confirmando o uso de oled.fill(0) )? Ao alterar a temperatura do NTC ou do DHT22 no simulador, o display atualiza automaticamente a cada 2 segundos? Você consegue explicar ao professor o que acontece se esquecer de chamar oled.fill(0) antes de escrever um novo número?

## Critério de conferência
Antes de criar o display, confira a presença de 0x3C. Não use o primeiro endereço da lista como se ele necessariamente fosse o OLED. O pacote inclui o driver didático ssd1306.py usado nestas páginas.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_demonstracao.py: python, demonstracao.
- 03_circuito_demonstracao.json: json, circuito_demonstracao.
- 04_demonstracao.py: python, demonstracao.
- 05_circuito_exercicio.json: json, circuito_exercicio.
- 06_gabarito.py: python, gabarito.
