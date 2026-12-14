# Aula 17: Laço while e Saída PWM
# Objetivo: acompanhar o bloco terminal da página correspondente.
# Entradas, pinagem e comportamento esperado: consulte README.md desta aula.
# Ambiente: terminal Python/MicroPython; confira input/loops/arquivos antes de executar.
pressao = int(input("Pressao inicial (bar): "))

while pressao > 2:
    print(f"AVISO: Pressao alta ({pressao} bar). Aliviando...")
    pressao = int(input("Nova leitura de pressao (bar): "))

print("Pressao segura! Acesso liberado.")
