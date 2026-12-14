"""AULA 14 — Filtro de Média Móvel e Filtro RC

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (LDR Estabilizado: Janela Curta vs. Janela Longa) Um sensor de
luminosidade LDR ( GPIO 34 ) controla uma luminária (LED amarelo no GPIO 25 ) em um galpão com
interferência elétrica. Vamos comparar duas médias móveis ao mesmo tempo sobre o mesmo sinal
ruidoso: uma rápida ( N = 3 ) e uma suave ( N = 10 ). Regras de operação Crie a função
ler_ldr_ruidoso() somando random.randint(-120, 120) à leitura de ldr.read() (limitado entre 0 e
4095 ). Crie uma única função atualizar_media(janela, valor, tamanho) e use-a para manter duas
listas separadas: janela_3 ( N = 3 ) e janela_10 ( N = 10 ). Acione o LED ( GPIO 25 ) usando a
saída da janela de 10 amostras com histerese (acende se >= 2500 , apaga se <= 2000 ). Exiba no
console, a cada 0.2 s : Bruto | Media(3) | Media(10) | LED . Verificação obrigatória ao final da
aula: Com o LDR parado, observe que Media(10) oscila bem menos que Bruto e Media(3) . Mude a
luminosidade do LDR bruscamente (degrau de claro para escuro) e observe que Media(3) acompanha
rápido, enquanto Media(10) leva cerca de 2 segundos para estabilizar. Explique ao professor por
que usar N = 100 seria ruim para um sensor de segurança ou fim de curso.

CONFERÊNCIA
Para R = 1 kΩ e C = 100 nF, τ = 100 µs e fc ≈ 1592 Hz. Isso não equivale à média móvel de cinco
amostras de 100 ms. Antes de digitalizar sinais rápidos, considere aliasing e filtragem
analógica.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
