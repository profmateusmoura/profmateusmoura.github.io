"""AULA 24 — Linearização de NTC 10k e Comparação de Medidas

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (Bancada Comparativa: NTC Raiz vs. DHT22 Digital) Este exercício
antecipa a arquitetura oficial dos projetos do Parte 2: comparar um sensor analógico "raiz" (NTC
10 kΩ no GPIO 34 ) com um sensor digital de comparação ( DHT22 no GPIO 18 ). Regras de operação
Leia a temperatura do NTC usando ler_temp_ntc() e passe a leitura por um filtro de média móvel
de 5 amostras . Leia a temperatura de referência do DHT22 usando o módulo nativo import dht (
sensor_dig = dht.DHT22(Pin(18)) , chamando sensor_dig.measure() e sensor_dig.temperature() a
cada 2 segundos). Calcule o erro percentual entre a média filtrada do NTC e o valor do DHT22.
Imprima no formato padrão do Parte 2: NTC Bruto | NTC Filtrado | Digital (DHT22) | Diferença
relativa K % . Verificação obrigatória ao final da aula: Ajuste o NTC e o DHT22 para a mesma
temperatura no Wokwi (ex.: 25 °C e depois 40 °C ) e verifique se o erro percentual fica próximo
de 0% . Altere o NTC para 27 °C mantendo o DHT22 em 25 °C e confira manualmente se o erro
percentual calculado bate com 8.00% . Confirme que o intervalo de leitura respeita o tempo
mínimo do DHT22 ( 2.0 s ).

CONFERÊNCIA
Registre primeiro a diferença absoluta em °C. Quando o relatório mostrar diferença relativa, o
denominador será referência + 273,15, em kelvin. Assim 0 °C continua válido. Essa porcentagem
não mede exatidão. Em 25,6 °C contra 25,0 °C, a diferença é 0,6 °C e cerca de 0,20% em K.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
