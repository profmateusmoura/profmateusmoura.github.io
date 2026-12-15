# Construtor de fluxogramas

Página: `materiais/pse/construtor-fluxogramas.html`. Ferramenta compartilhada por PSE e ALP,
sem bibliotecas externas em execução e utilizável por `file://` ou GitHub Pages.

## Uso didático

1. Abra uma questão pelos atalhos dos cadernos ou pelo seletor do construtor.
2. Selecione uma ideia no enunciado e clique em **Usar trecho selecionado**.
3. Reescreva o trecho em texto curto, preservando dados, limites e condições.
   Não há serviço de IA ou resumo automático: essa transformação é parte da atividade.
4. Escolha um símbolo e adicione o bloco. O trecho original fica associado a ele.
5. Conecte origem e destino; identifique Sim/Não nas decisões. Retornos são conexões normais.
6. Organize arrastando, usando setas com o bloco focado ou editando coordenadas.
7. Execute um teste de mesa no papel. A conferência oferecida é estrutural, não avalia a lógica.

Os 11 tipos distinguem terminal, leitura geral, entrada manual, visor, processamento,
decisão, preparação, espera, armazenamento, conector e sub-rotina. Linhas de fluxo
são setas entre blocos. Funções podem ter desenhos independentes na mesma área,
com seus próprios terminais; o construtor não cria ligações automáticas com o chamador.
Acionar um motor/LED é uma ação, não uma apresentação de dados em visor.

Blocos longos têm exibição limitada a quatro linhas. O texto integral permanece
no editor, no tooltip e no JSON. Resumir antes de desenhar melhora a legibilidade.
Em diagramas densos, reorganize os blocos para evitar cruzamentos das conexões.

## Salvamento e privacidade

Cada questão tem chave própria no localStorage. Esse rascunho não é enviado a um
servidor e pode se perder ao limpar dados do navegador. O JSON é o backup editável;
o SVG é uma cópia visual para compartilhar/imprimir, sem reimportação de edição.
Ao importar JSON, o desenho substitui o rascunho da questão aberta; Desfazer restaura
a versão anterior nesta sessão. Texto livre aceita enunciados próprios.
Exportações não contêm o texto de outras questões ou rascunhos.

## Banco e manutenção

São 32 problemas ALP, 54 exercícios PSE e uma opção livre. A fonte é o enunciado,
nunca os gabaritos. Regere após alterar fichas ou exercícios:

`python -X utf8 materiais/shared/atualizar-banco-fluxogramas.py`

## Verificações

- `node materiais/shared/flow-builder.test.cjs`: modelo, validação e limites de importação.
- `python -X utf8 materiais/pse/verificar.py`: páginas, links/âncoras, códigos e pacotes PSE.
- `node materiais/shared/flow-builder.browser.test.cjs`: integração com Playwright instalado no ambiente de teste. O portal não depende de Playwright.

O teste de navegador usa Chrome no Windows; `FLOW_BROWSER_PATH` permite escolher
outro executável. Em outros sistemas, usa o Chromium configurado no Playwright.
Artefatos são escritos em uma pasta temporária ou em `FLOW_TEST_ARTIFACTS`.

Conferidos no Chrome headless por arquivo local: seleção/resumo, tipos, conexão,
edição, teclado, arraste, exclusão/desfazer, persistência, isolamento, JSON/SVG,
importação, expansão/Escape e largura de 390 px. Capturas claro/escuro inspecionadas.
Não foi feita impressão física nem avaliação automática da correção dos algoritmos.
