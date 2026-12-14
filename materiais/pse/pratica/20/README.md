# Aula 20 — Menu de Operação e Relatório Padronizado

Parte 2: Sensores e Sinais.

## Objetivo e domínio
As colunas bruta, filtrada e digital devem informar a mesma unidade. Para temperatura, o campo de diferença relativa usa kelvin; diferenças absolutas em °C devem acompanhar a comparação. Uma calibração exige referência e procedimento, não somente colocar dois sensores lado a lado.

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
Parte 3 — Exercício Prático (Estação de Calibração Completa com OLED + Menu) Este exercício reúne todas as competências do Parte 2 em um único firmware modular (modelo direto para os projetos das oficinas complementares): NTC 10 kΩ ( GPIO 34 ) + DHT22 ( GPIO 18 ) + OLED SSD1306 ( GPIO 21/22 ) . Botão MENU ( GPIO 19 , Pin.PULL_UP ): abre o menu de configuração e relatórios no console sem perder o histórico. Lembrete do OLED: mantenha o arquivo ssd1306.py (da Aula 18) salvo na mesma pasta do main.py no Wokwi/ESP32. Regras de operação Modo Monitoramento (padrão): a cada 2 segundos, leia NTC e DHT22, aplique o filtro ativo ( MEDIA ou MEDIANA ), grave o registro {"b": bruta, "f": filtrada, "d": digital, "e": erro} em um Buffer Circular de 5 posições e atualize o Display OLED mostrando o filtro ativo, NTC , DIG e ERR % . Modo Menu (ao pressionar o botão MENU ): pause o loop de leitura e exiba no console: 1 — Alternar filtro entre MEDIA e MEDIANA . 2 — Imprimir relatório padronizado das últimas 5 leituras do buffer circular em ordem cronológica. 3 — Imprimir resumo estatístico ( Erro Médio e Erro Máximo do buffer atual). 0 — Voltar ao monitoramento contínuo. Qualquer outra entrada no menu deve exibir "Opcao invalida!" e continuar no menu sem travar. Verificação obrigatória ao final da aula: Deixe coletar ao menos 5 amostras, pressione MENU e use a opção 2 : a tabela sai no formato Raiz Bruta | Raiz Filtrada | Digital | Diferença relativa K % ? Teste a opção 1 e volte ao monitoramento ( 0 ): o nome do filtro no OLED muda de MEDIA para MEDIANA ? Digite uma opção inválida (ex.: 9 ou abc ) no menu e confirme que o sistema rejeita sem travar. Próxima etapa (Aulas 11 a 15): nas Aulas 11 e 12 entraremos nas Oficinas de Calibração usando os diagram.json de peças soltas dos 6 pares (Raiz vs. Digital) antes da montagem física na bancada , Code Freeze (Aula 13) e apresentações (Aulas 14 e 15).

## Critério de conferência
Menus com input interrompem este monitoramento; isso é deliberado na parte 2. Preserve pelo menos 2 s entre leituras do DHT22, inclusive quando o usuário pede novas leituras rapidamente. A parte 3 apresenta temporização cooperativa.

## Blocos independentes
- 01_terminal.py: python, terminal.
- 02_circuito_demonstracao.json: json, circuito_demonstracao.
- 03_demonstracao.py: python, demonstracao.
- 04_circuito_exercicio.json: json, circuito_exercicio.
- 05_gabarito.py: python, gabarito.
