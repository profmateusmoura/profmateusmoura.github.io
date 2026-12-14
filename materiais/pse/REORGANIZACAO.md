# PSE para iniciantes

38 aulas: oito fundamentos novos antes das 30 aulas anteriores, preservadas e renumeradas em +8. Parte 1: 01–18; parte 2: 19–28; parte 3: 29–38.

Guias curtos no topo: código e bancada, incluindo cartão de pinos com impressão própria. Fluxograma SVG e atividade EPS com rastreamento passo a passo nas aulas 1, 2, 6 e 7. São modelos de lógica, não simulação elétrica.

24 exercícios novos em arquivos Python com enunciados, 24 critérios separados e exemplos executáveis (exceto pseudocódigo identificado como texto). ZIP completo, três partes e 38 ZIPs de aula.

Os mapas do ESP32 clássico são conservadores, não universais: não há GPIO sem restrições. Operação autônoma requer energia e main.py salvo na placa. O laço contínuo é um modelo de organização, não uma exigência de todo script.

Validar com verificar.py. Não houve gravação de firmware nem ensaio físico durante esta revisão.

Progresso usa pse_v2_progresso para não confundir conclusões da numeração anterior.

## Verificações

- python -X utf8 materiais/pse/verificar.py
- python -X utf8 materiais/pse/testes-iniciantes.py materiais/pse
- node materiais/pse/testes-fundamentos.cjs materiais/pse/assets/pse.js

Conferidos links/âncoras, sintaxe, pacotes, 11 exemplos finitos e estados das quatro atividades EPS em DOM de teste. Não houve inspeção visual desta revisão, impressão física, gravação de firmware ou ensaio elétrico.
