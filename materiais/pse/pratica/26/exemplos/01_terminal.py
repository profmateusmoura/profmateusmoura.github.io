# Aula 26: Barramentos I2C e Display OLED SSD1306
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
enderecos_encontrados = [60, 104]   # Retorno tipico de i2c.scan() em decimal

for addr in enderecos_encontrados:
    print(f"Decimal: {addr:3d} -> Hexadecimal: {hex(addr)}")

# Um OLED 128x64 com fonte padrao (8x8 px) comporta 16 caracteres por linha!
linha = f"NTC: {25.43:5.1f} C"
print(f"Texto: '{linha}' | Tamanho: {len(linha)}/16 caracteres")
