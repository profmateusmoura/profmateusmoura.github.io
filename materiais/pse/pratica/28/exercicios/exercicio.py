"""AULA 28 — Menu de Operação e Relatório Padronizado

OBJETIVO E ENUNCIADO
Parte 3 — Exercício Prático (Estação de Calibração Completa com OLED + Menu) Este exercício
reúne todas as competências do Parte 2 em um único firmware modular (modelo direto para os
projetos das oficinas complementares): NTC 10 kΩ ( GPIO 34 ) + DHT22 ( GPIO 18 ) + OLED SSD1306
( GPIO 21/22 ) . Botão MENU ( GPIO 19 , Pin.PULL_UP ): abre o menu de configuração e relatórios
no console sem perder o histórico. Lembrete do OLED: mantenha o arquivo ssd1306.py (da Aula 26)
salvo na mesma pasta do main.py no Wokwi/ESP32. Regras de operação Modo Monitoramento (padrão):
a cada 2 segundos, leia NTC e DHT22, aplique o filtro ativo ( MEDIA ou MEDIANA ), grave o
registro {"b": bruta, "f": filtrada, "d": digital, "e": erro} em um Buffer Circular de 5
posições e atualize o Display OLED mostrando o filtro ativo, NTC , DIG e ERR % . Modo Menu (ao
pressionar o botão MENU ): pause o loop de leitura e exiba no console: 1 — Alternar filtro entre
MEDIA e MEDIANA . 2 — Imprimir relatório padronizado das últimas 5 leituras do buffer circular
em ordem cronológica. 3 — Imprimir resumo estatístico ( Erro Médio e Erro Máximo do buffer
atual). 0 — Voltar ao monitoramento contínuo. Qualquer outra entrada no menu deve exibir "Opcao
invalida!" e continuar no menu sem travar. Verificação obrigatória ao final da aula: Deixe
coletar ao menos 5 amostras, pressione MENU e use a opção 2 : a tabela sai no formato Raiz Bruta
| Raiz Filtrada | Digital | Diferença relativa K % ? Teste a opção 1 e volte ao monitoramento (
0 ): o nome do filtro no OLED muda de MEDIA para MEDIANA ? Digite uma opção inválida (ex.: 9 ou
abc ) no menu e confirme que o sistema rejeita sem travar. Próxima etapa (Aulas 19 a 23): nas
Aulas 11 e 12 entraremos nas Oficinas de Calibração usando os diagram.json de peças soltas dos 6
pares (Raiz vs. Digital) antes da montagem física na bancada , Code Freeze (Aula 21) e
apresentações (Aulas 14 e 15).

CONFERÊNCIA
Menus com input interrompem este monitoramento; isso é deliberado na parte 2. Preserve pelo
menos 2 s entre leituras do DHT22, inclusive quando o usuário pede novas leituras rapidamente. A
parte 3 apresenta temporização cooperativa.

AMBIENTE
ESP32 clássico com MicroPython. Não execute código machine no CPython.
Implemente sua solução abaixo; confira o gabarito somente depois de tentar.
"""

# TODO: planejar entradas, saídas, estados e testes antes de programar.
