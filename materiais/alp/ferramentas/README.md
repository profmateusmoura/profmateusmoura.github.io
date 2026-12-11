# Reconstruir ALP

As páginas prontas estão um nível acima. Estes arquivos destinam-se à manutenção do material.

Requisitos: Python 3.10+, Node.js, pacote Node `@viz-js/viz`, Python `reportlab` e fontes Arial (Windows) ou Liberation Sans (Linux).

Instale as dependências num ambiente de desenvolvimento: `python -m pip install reportlab` e `npm install --no-save @viz-js/viz`.

Execute `python construir.py`. Se necessário, informe `--viz CAMINHO_ABSOLUTO_DO_PACOTE`, `--python-pdf PYTHON_COM_REPORTLAB` e `--portal-root PASTA_DO_REPOSITORIO`.

O comando gera uma nova pasta `generated/`, executa os exemplos guiados, compara os percursos JavaScript/Python e confere eventos em DOM mínimo, links e ZIPs. Ele não sobrescreve as páginas publicadas. Compare a saída antes de aplicá-la. A inspeção real no navegador (inclusive móvel e temas) e a revisão visual de todas as páginas do PDF são verificações separadas.

`fontes_legadas.zip` guarda a base de explicações e os 117 exemplos/301 exercícios preservados. `problems.py` define os 32 problemas novos; `chapters.py` define a progressão. Códigos, grafos e casos derivam dessa mesma fonte. O modelo do navegador é limitado aos roteiros do curso: não executa código Python arbitrário.

O PDF do estudante não possui soluções. O guia docente e as saídas dos exemplos ficam no pacote de prática.
