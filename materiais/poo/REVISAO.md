# Revisão de POO — sequência, contratos e uso do material

## Resultado desta rodada

A sequência atual reúne 17 cadernos, 103 exemplos executáveis e 170 exercícios. A progressão é coerente: começa pelo problema conhecido de registros e funções, distingue classe/instância, protege o estado, apresenta colaboração e só depois formaliza herança, contratos e padrões. A ordem foi mantida.

Os exemplos foram executados individualmente e suas saídas comparadas com o manifesto. Os modelos dos 17 laboratórios passaram em 2.353 cenários. A revisão em navegador real verificou navegação das etapas, previsão, tratamento de entrada inválida, restauração, ampliação, foco, busca entre cadernos por file://, viewport de 390 px e temas.

## Cobertura da ementa

| Conteúdo | Cadernos | Observação didática |
|---|---|---|
| Estado, comportamento, responsabilidade e abstração | 01 | Parte de um registro conhecido; abstração não é confundida com classe abstrata. |
| Classes, instâncias e atributos | 02 | Distingue atributo de classe, atributo de instância e referência compartilhada. |
| Métodos, self, retorno e efeito | 03 | Separa consulta, comando e valor retornado; inclui classmethod e staticmethod. |
| Construção, inicialização e ciclo de vida | 04 | Distingue __new__, __init__, del e __del__; recursos têm fechamento explícito/with. |
| Encapsulamento e invariantes | 05 | Inclui property, atualização recusada, convenção de uso interno e coleções mutáveis. |
| Composição | 06 | Distingue preço capturado de consulta viva ao catálogo. |
| Identidade e representação | 07 | is/==, dataclass, representação e limites de frozen=True. |
| Herança e polimorfismo | 08–09 | Substituição pelo contrato; comportamento por herança e por capacidade. |
| ABC, interfaces e Protocol | 10 | Separa forma, verificação estática e significado do retorno. |
| Acoplamento e inversão de dependência | 11 | Distingue mecanismo de injeção e direção das dependências. |
| Strategy, Factory, Observer e Singleton | 12–15 | Explica problemas, alternativas, limites e testes dos padrões. |
| Objetos e JSON | 16 | Separa sintaxe JSON, estrutura do registro e validação do domínio. |
| Integração e testes | 17 e transversalmente | Transfere entre posições, conserva saldos e explicita o limite do modelo em memória. |

## Correções aplicadas

### Destaque visual não significa alteração de estado

Os cartões exibiam “Mudou nesta etapa” também ao selecionar um método, validar uma condição ou consultar um valor. Isso confundia observação e mutação. O rótulo passou a ser **“Em foco nesta etapa”**, e a orientação pede comparar os valores antes/depois para identificar uma alteração real. A mudança foi feita no gerador e na interface publicada.

### Feedback sempre corresponde à previsão e ao cenário atuais

Foi reproduzido no caderno de polimorfismo: acertar 2500 e depois apagar o subtotal deixava “Correto” visível junto do erro de entrada. Agora a mudança de cenário ou de palpite limpa o feedback e o marcador de acerto. Uma entrada inválida também limpa o contador da etapa, bloqueia o avanço e exige correção. Previsões fracionárias recebem orientação para usar um inteiro.

O mesmo cuidado vale para os desafios de saída: editar ou restaurar a previsão limpa o resultado anterior, sem apresentar um acerto antigo como resposta ao texto novo.

### Busca disponível na leitura offline

As páginas dependiam de fetch de search-index.json, que falha por file://. O gerador agora produz também search-index.js e o carrega antes do componente compartilhado. A busca entre os 17 cadernos funciona ao abrir os arquivos localmente; o JSON continua disponível para compatibilidade. O componente compartilhado não precisou ser alterado.

### Transições corrigidas após a reorganização

- O caderno 03 identifica a validação inicial no 04 e a preservação das regras no 05.
- O caderno 07 aponta a persistência para o caderno 16, em vez de anunciá-la como o próximo assunto.
- O caderno 16 descreve corretamente os exemplos em memória e o exemplo que usa arquivo temporário.

### Validação de POO com escopo próprio

O comando padrão valida POO: exemplos, sintaxe, páginas, links, índice de busca, pacote completo e os 12 ZIPs compatíveis. A opção **--all-packages** mantém a conferência conjunta de ALP/PED e informa arquivos ausentes, extras e de conteúdo diferente.

Na fotografia examinada, POO está sincronizado byte a byte. O diagnóstico conjunto encontrou, fora do escopo destas alterações, um HTML diferente no pacote de ALP e 12 arquivos Python ausentes mais quatro documentos diferentes no pacote de PED. Esses materiais não foram alterados por esta revisão.

## Prioridades para a próxima ampliação didática

1. **Cadernos 02–03 — entregue:** oito cenários com fotografias de construção, alias, cópia rasa, religação, receptor/self, consulta e retorno. SVG, código Python com linha ativa, controles por etapa, configuração recolhida na ampliação, consulta textual e roteiros de cartões no pacote. Foram acrescentadas três seções detalhadas em cada caderno. Os testes comparam as saídas com execução real em Python.
2. **Caderno 06:** mostrar o grafo Pedido → LinhaPedido → Produto e, em separado, o preço copiado para a linha. Alterar o catálogo deve evidenciar por que uma referência viva e um valor capturado produzem resultados diferentes.
3. **Cadernos 09–13:** comparar o mesmo caso em três desenhos: cliente usando uma capacidade, regra dependendo de abstração e escolha da implementação. Isso ajuda a distinguir polimorfismo, inversão/injeção, Strategy e Factory.
4. **Caderno 03 — entregue:** método de instância e self formam o percurso essencial; classmethod/staticmethod encerram a explicação como segunda leitura.
5. **Projeto 17:** aproveitar as cinco entregas já propostas como marcos: posições válidas, transferência e conservação, colaboradores, eventos e JSON, testes de integração. Cada entrega deve ter uma demonstração observável e um critério explícito de conclusão.

Os demais itens são propostas de aprofundamento; as correções de funcionamento e de transições descritas acima já estão aplicadas. A quantidade de cadernos e os programas de prática foram preservados; os cadernos 02 e 03 receberam roteiros adicionais de acompanhamento.

## Comandos de conferência

Na raiz do repositório:

```
python materiais/poo/ferramentas/verify.py --repo CAMINHO_DO_REPOSITORIO
node materiais/poo/tests/labs.test.cjs
node materiais/poo/tests/ui.test.cjs
node materiais/poo/tests/object-trace.test.cjs
python materiais/poo/ferramentas/verify_trace_python.py
node materiais/poo/tests/object-trace.browser.test.cjs
node materiais/poo/tests/browser.test.cjs
```

O teste de navegador usa Playwright apenas no ambiente de testes. O site continua com HTML, CSS e JavaScript, sem dependências externas. POO_ROOT, POO_BROWSER_PATH e POO_TEST_ARTIFACTS permitem selecionar a cópia, o navegador e a pasta de capturas.

Para a conferência conjunta, acrescente --all-packages ao primeiro comando. Divergências de outros cursos são reportadas como tais, sem reempacotá-los automaticamente.
