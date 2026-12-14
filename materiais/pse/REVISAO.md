> Registro da revisão inicial de 30 aulas. A sequência atual de 38 aulas está em REORGANIZACAO.md.

# Revisão de PSE

## Organização didática

O material de origem tem uma boa rotina de aula: previsão, aquecimento no terminal,
conceito, demonstração, exercício e conferência. Essa organização foi preservada,
com uma abertura que relaciona cada conceito ao comportamento da bancada.
Não foram removidos os exercícios nem substituídos os textos por resumos.

Há quatro índices: geral e partes 1–3. A numeração é única, de 01 a 30:

| Parte | Aulas | Eixo |
| --- | --- | --- |
| 1 | 01–10 | Base e Acionamentos |
| 2 | 11–20 | Sensores e Sinais |
| 3 | 21–30 | Controle e Conectividade |

Os seis projetos de cada parte ficam no respectivo índice, totalizando 18 propostas.
Oficinas e bancas são encontros complementares com datas a combinar; os antigos
cronogramas locais de 15 encontros não renumeram as aulas da trilha. A rubrica da
parte 3 e a ficha de banca foram preservadas na página de avaliação.

## Mapeamento da origem

- `1.html`: substituído pela versão completa de aula 1 enviada posteriormente.
- `2.html`–`30.html`: correspondem a `aulas/02.html`–`aulas/30.html`.
- `index1.html`, `index2.html` e `index geral.html`: propostas das partes 1, 2 e 3.
- `index3.html`: a lista local 01–10 tornou-se o índice 21–30; a rubrica foi para avaliação.
- `banca-avaliacao.html.html`: ficha incorporada em `avaliacao.html`, com campos rotulados.
- `pII.html`: duplicava a aula 20 e não cria uma segunda aula.

## Pontos técnicos revisados

| Tema | Ajuste e implicação |
| --- | --- |
| GPIO | Modelo de placa explícito, pino 5 entre os strapping pins, saídas ativas altas iniciadas em zero e PWM inicial zero. |
| ADC | Resolução de 12 bits explícita; diferença entre limite elétrico, faixa de medição, saturação e conversão ideal; read_uv não apresentado como calibração perfeita. |
| Divisor | Exemplo de bateria usa 22 kΩ/3,3 kΩ; 14,7 V corresponde a aproximadamente 1,917 V. Potenciômetro do Wokwi representa Vout, não uma bateria ligada ao ADC. |
| Intertravamento | Desligar o sentido anterior antes de ligar o novo; teste inclui os estados transitórios de cada escrita. |
| Temperatura | Equação Beta e orientação do divisor explicitadas. Diferença relativa usa referência em kelvin, inclusive para referência a 0 °C; não equivale a exatidão. |
| DHT22 | Intervalo mínimo de 2 s também em chamadas por menu; tratamento de OSError. |
| Teclado | Linhas open-drain para evitar ligação entre duas saídas em níveis opostos; limites de ghosting e espera por liberação explicitados. |
| OLED | Conferência do endereço 0x3C; não confundir o primeiro endereço do scan com o OLED. Driver didático incluído. |
| IRQ | Snapshot e reset em seção crítica, RPM com duração real da janela, buffer de exceção e limite do debounce de botão explicitados. |
| Servo/ponte H | Distinguir posição comandada de medida; faixa de pulso do modelo, alimentação própria, desabilitação anterior à inversão e tempo do driver. |
| P/PI/PID | PV manual não simula dinâmica térmica; clamping distingue-se de integração condicional; dt medido no firmware e efeito de mudança de SP na derivada explicados. |
| Persistência | Validar estrutura, tipos e faixas do JSON; fallback para padrões e erro de gravação. A escrita direta permanece simples e não é apresentada como resistente à perda de energia. |
| HTTP | GET para consulta e POST para alteração; leitura fragmentada com limites de tamanho e tempo; Content-Length em bytes, sendall e fechamento em finally. Atendimento síncrono com espera limitada. |
| MQTT | Tópicos por turma/equipe, client_id por placa, validação integral antes de aplicar comandos, intervalo de ping e saída inativa ao abandonar o laço por falha de rede. Conexão e biblioteca ainda podem bloquear. |
| WDT | Alimentação após tarefas, saída inicial inativa e distinção entre progresso do programa e correção/segurança do processo. |

Os exemplos continuam sendo modelos de bancada. O software de emergência não
substitui circuito físico de segurança; LEDs não são drivers de motor ou aquecimento.
O buzzer ativo físico comandado por nível é diferente do piezo passivo do Wokwi;
nas aulas anteriores ao PWM, o LED é a referência visual da simulação.

## Design e prática

O novo material usa os componentes compartilhados do portal: navegação, retorno a
Materiais, ícone de tema, busca, cópia, sumário, conclusão e anterior/próxima.
Não altera os arquivos compartilhados nem estilos de outros cursos.
O progresso usa `pse_v1_progresso`; a busca tem índice local, sem fetch obrigatório.

O ZIP completo inclui as 30 pastas de aula, 18 kits de projeto sem fios e o driver
OLED. Exemplos são blocos independentes; enunciado fica no próprio `.py` e
gabaritos ficam separados. Há também ZIP por aula e por parte.
As dependências e os programas que escrevem na flash são indicados nos READMEs.

## Validação e limites

Execute `python -X utf8 materiais/pse/verificar.py` e `node --check materiais/pse/assets/pse.js`.
O verificador confere 35 páginas, links/âncoras, menus, busca, sintaxe Python e
JSON, identidade entre página/arquivo/ZIP, componentes dos circuitos, conversões,
validação de configuração, HTTP, MQTT e reversão sem sobreposição transitória.

Foi feita inspeção visual no Chrome por `file://`: apresentação do índice e de aula,
temas claro/escuro, persistência de tema ao navegar e busca local com resultado
levando à seção da aula. Não houve teste completo de viewport móvel, impressão,
clipboard ou progresso nesta inspeção. Os componentes correspondentes são os
mesmos já usados pelo portal.

Não houve execução em ESP32 nem ensaio no Wokwi, medição elétrica ou validação
de planta dinâmica. Isso precisa ser feito antes de usar os circuitos em bancada.
As APIs foram confrontadas com a documentação do ESP32 clássico; registrar a
versão real do MicroPython utilizada na turma continua necessário.

## Referências técnicas

- [MicroPython, ESP32 (v1.24.0)](https://docs.micropython.org/en/v1.24.0/esp32/quickref.html)
- [MicroPython: interrupções](https://docs.micropython.org/en/latest/reference/isr_rules.html)
- [Espressif: ADC do ESP32](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/adc/index.html)
- [Wokwi: NTC](https://docs.wokwi.com/parts/wokwi-ntc-temperature-sensor)
- [Wokwi: Wi-Fi e gateway](https://docs.wokwi.com/guides/esp32-wifi)
- [SSD1306, micropython-lib](https://github.com/micropython/micropython-lib/tree/master/micropython/drivers/display/ssd1306)
