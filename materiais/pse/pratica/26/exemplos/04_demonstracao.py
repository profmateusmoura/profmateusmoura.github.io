# Aula 26: Barramentos I2C e Display OLED SSD1306
# Objetivo: acompanhar o bloco demonstracao da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: MicroPython/ESP32; requer montagem ou Wokwi.
from machine import Pin, I2C
import ssd1306
import time

i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=400000)

dispositivos = i2c.scan()
print("Dispositivos I2C encontrados:", [hex(d) for d in dispositivos])

if 0x3C not in i2c.scan():
    raise OSError("OLED 0x3C ausente: confira SDA, SCL e alimentacao")
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

contador = 0
while True:
    oled.fill(0)                              # Limpa o buffer da tela
    oled.text("MECATRONICA", 18, 0)
    oled.text("Barramento I2C", 8, 18)
    oled.text(f"Addr: {hex(0x3C)}", 0, 36)
    oled.text(f"Ciclo: {contador}", 0, 52)
    oled.show()                               # Envia o buffer para o display

    contador += 1
    time.sleep(1)
