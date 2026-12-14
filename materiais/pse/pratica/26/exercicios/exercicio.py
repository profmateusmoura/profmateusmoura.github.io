"""AULA 26 — Barramentos I2C e Display OLED SSD1306

OBJETIVO E ENUNCIADO
Parte 4 — Exercício Prático (IHM Local: NTC Raiz vs. DHT22 no OLED) Vamos evoluir a bancada
comparativa da Aula 24 para exibir o relatório em tempo real diretamente no Display OLED SSD1306
(sem depender do computador): NTC 10 kΩ (Sensor Raiz): ligado ao GPIO 34 (ADC1). DHT22
(Referência Digital): ligado ao GPIO 18 . Display OLED SSD1306 (IHM): ligado ao I2C ( SDA = GPIO
21 , SCL = GPIO 22 ). Regras de operação Na inicialização, execute i2c.scan() e confirme no
terminal que o endereço 0x3c foi detectado. A cada 2 segundos , leia o NTC 10 kΩ (com equação
Beta) e o DHT22, e calcule o erro percentual. Crie uma função atualizar_oled(t_ntc, t_dig, erro)
que limpa a tela ( oled.fill(0) ) e desenha 4 linhas bem alinhadas: y = 0 : "RAIZ vs DIGITAL" y
= 16 : f"NTC: {t_ntc:5.1f} C" y = 32 : f"DIG: {t_dig:5.1f} C" y = 48 : f"ERR: {erro:5.1f} %" Não
esqueça de chamar oled.show() ao final da função! Verificação obrigatória ao final da aula: As 4
linhas aparecem nítidas no OLED sem sobreposição de caracteres (confirmando o uso de
oled.fill(0) )? Ao alterar a temperatura do NTC ou do DHT22 no simulador, o display atualiza
automaticamente a cada 2 segundos? Você consegue explicar ao professor o que acontece se
esquecer de chamar oled.fill(0) antes de escrever um novo número?

CONFERÊNCIA
Antes de criar o display, confira a presença de 0x3C. Não use o primeiro endereço da lista como
se ele necessariamente fosse o OLED. O pacote inclui o driver didático ssd1306.py usado nestas
páginas.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
