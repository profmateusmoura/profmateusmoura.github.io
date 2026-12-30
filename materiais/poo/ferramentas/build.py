"""Gera POO a partir de conteúdo autoral; não altera outros cursos.

Uso: python build.py --repo C:/dev/profmateusmoura.github.io --out pasta_de_saida
O destino contém somente arquivos gerados. A publicação é feita separadamente.
"""
from pathlib import Path
import argparse, html, re, json, zipfile, subprocess, sys, io, tokenize, keyword, builtins
from content import topics, legacy_map
from explanations import notes
from depth_content import guides
from diagrams import svg_diagram, offline_index

parser=argparse.ArgumentParser()
parser.add_argument('--repo',type=Path,required=True)
parser.add_argument('--out',type=Path,required=True)
args=parser.parse_args()
repo=args.repo; root=args.out
for d in ['assets','assets/diagramas','cadernos','pratica','arquivos']: (root/d).mkdir(parents=True,exist_ok=True)
source=Path(__file__).parent
esc=html.escape
template=(repo/'materiais/poo/cadernos/02_classes_e_instancias.html').read_text(encoding='utf-8')
home_template=(repo/'materiais/poo/index.html').read_text(encoding='utf-8')
def syntax(code):
    offsets=[0]
    for line in code.splitlines(keepends=True): offsets.append(offsets[-1]+len(line))
    out=[];end=0
    for t in tokenize.generate_tokens(io.StringIO(code).readline):
        cls='c1' if t.type==tokenize.COMMENT else 's' if t.type==tokenize.STRING else 'mi' if t.type==tokenize.NUMBER else 'k' if t.type==tokenize.NAME and keyword.iskeyword(t.string) else 'nb' if t.type==tokenize.NAME and t.string in dir(builtins) else ''
        if cls:
            a=offsets[t.start[0]-1]+t.start[1];b=offsets[t.end[0]-1]+t.end[1]
            out.extend([esc(code[end:a]),f'<span class="{cls}">{esc(code[a:b])}</span>']);end=b
    return ''.join(out)+esc(code[end:])
def codebox(code):
    return '<div class="code-shell"><div class="code-head"><span class="code-lang">Python</span><button type="button" class="copy-code" aria-label="Copiar código Python">Copiar</button></div><pre class="highlight"><code>'+syntax(code)+'</code></pre></div>'
def paragraphs(text): return ''.join('<p>'+esc(p)+'</p>' for p in text.split('\n\n'))
groups={0:'Fundamentos e estado',5:'Colaboração e contratos',10:'Dependências e padrões',15:'Persistência e integração'}
def shell(title,body,current=None,toc=[]):
    prefix='../' if current is not None else './'
    s=template if current is not None else home_template
    s=re.sub(r'<title>.*?</title>',f'<title>{esc(title)} · POO</title>',s)
    s=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{esc(title)} — explicações progressivas, laboratórios visuais e prática Python.">',s)
    nav=''
    for i,t in enumerate(topics):
        if i in groups:nav+=f'<div class="poo-nav-group">{groups[i]}</div>'
        nav+=f'<a href="{prefix}cadernos/{t["slug"]}.html" class="nav-module {"active" if current==i else ""}"><span class="nav-index">{i+1:02}</span><span class="nav-label">{esc(t["title"])}</span><span class="visit-dot" data-visited="{t["slug"]}" title="Caderno concluído"></span></a>'
    s=re.sub(r'<nav class="site-nav".*?</nav>','<nav class="site-nav" aria-label="Cadernos de POO">'+nav+'</nav>',s,flags=re.S)
    s=s.replace('12 CADERNOS','17 CADERNOS').replace('0/12','0/17')
    s=re.sub(r'<span class="top-current">.*?</span>',f'<span class="top-current">{esc(title)}</span>',s)
    s=re.sub(r'<h1>.*?</h1>',f'<h1>{esc(title)}</h1>',s,count=1)
    a=s.index('<div class="article-content">');b=s.index('</article>',a)
    s=s[:a]+'<div class="article-content">'+body+'</div>'+s[b:]
    s=re.sub(r'<aside class="page-toc".*?</aside>', '<aside class="page-toc" aria-label="Nesta página"><div class="toc-title">NESTE CADERNO</div>'+''.join(f'<a class="toc-link" href="#{key}">{esc(label)}</a>' for key,label in toc)+'</aside>',s,flags=re.S)
    s=re.sub(r'<script src="[^"]*assets/(?:states|poo|poo-labs-model|search-index|object-trace-model|object-trace-ui)\.js" defer></script>','',s)
    # A migração não presume leitura de capítulos ampliados; marcações antigas não são copiadas.
    s=s.replace('</body>',f'<script src="{prefix}assets/object-trace-model.js" defer></script><script src="{prefix}assets/poo-labs-model.js" defer></script><script src="{prefix}assets/object-trace-ui.js" defer></script><script src="{prefix}assets/poo.js" defer></script></body>')
    s=re.sub(r'(<script src="[^"]*shared/site\.js" defer></script>)',lambda m:f'<script src="{prefix}assets/search-index.js" defer></script>'+m[1],s,count=1)
    return s
def comments(text):return '\n'.join('# '+l if l else '#' for l in text.splitlines())+'\n'
def zip_tree(destination,folder,prefix):
    with zipfile.ZipFile(destination,'w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(folder.rglob('*')):
            if p.is_file() and '__pycache__' not in p.parts:
                info=zipfile.ZipInfo(prefix+'/'+p.relative_to(folder).as_posix(),(2026,12,11,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED
                z.writestr(info,p.read_bytes())

manifest=[];search=[];order=['# Ordem de estudo — POO\n\n17 cadernos. Comece pelos fundamentos de ALP e pelas coleções, funções e JSON de PED. Testes acompanham todos os assuntos.\n'];teacher=['# Guia docente — POO\n\nCiclo sugerido: situação → previsão individual → desenho com cartões → código → experimento → teste → prática.\n\nUse números de instância (#1, #2) no lugar de endereços de memória. Dados sintéticos das Lojas Blue; preços em centavos.\n']
diagrams=[
 [('Pergunta','É possível retirar?'),('Estado necessário','saldo e quantidade'),('Responsabilidade','validar antes de alterar')],
 [('Classe Produto','define atributos e métodos'),('Instância #1','Shampoo · estoque 8'),('Instância #2','Batom · estoque 3')],
 [('Chamada','e.repor(3)'),('Instância recebida','self → e'),('Dois resultados','efeito no saldo; retorno None')],
 [('Construção','__new__ → __init__'),('Referências','a → objeto ← b'),('Recurso','with → saída → close')],
 [('Cliente','p.preco_centavos = valor'),('Interface','setter valida'),('Estado','_preco_centavos só muda se válido')],
 [('Pedido','soma subtotais'),('LinhaPedido','quantidade e preço capturado'),('Produto','catálogo pode mudar')],
 [('a → #1','Etiqueta(1, Creme)'),('b → #2','Etiqueta(1, Creme)'),('Comparações','== True; is False')],
 [('Contrato Entrega','prazo_dias → int positivo'),('Entrega','5 dias'),('EntregaExpressa','sobrescreve: 2 dias')],
 [('Cliente','mesma chamada'),('Capacidade','calcular_centavos()'),('Variantes','fixo · retirada · promocional')],
 [('ABC','declara operação abstrata'),('Concreta','implementa a operação'),('Teste de contrato','confere valores e significado')],
 [('Regra','Orcamento → contrato'),('Abstração','CalculadoraFrete'),('Detalhe','implementação → contrato')],
 [('Contexto','Orcamento'),('Encaixe','estratégia recebida'),('Peças','FreteFixo(500) ou Retirada')],
 [('Fábrica simples','opção → função → frete'),('Factory Method','criador → método especializado'),('Cliente','usa o frete produzido')],
 [('Publicador','valida → muda → evento'),('Tela inscrita','recebe fotografia do evento'),('Histórico inscrito','recebe fotografia do evento')],
 [('Chamada A','Configuração → #1'),('Chamada B','Configuração → #1'),('Consequência','estado compartilhado neste processo')],
 [('Domínio','Produto válido'),('Adaptador','registro ↔ texto JSON'),('Reconstrução','outro objeto; mesmas regras')],
 [('Posições','origem 8 · destino 2'),('Serviço','valida → transfere 3'),('Depois','origem 5 · destino 5; soma 10')],
]

for i,t in enumerate(topics):
    folder=root/'pratica'/t['slug'];(folder/'exemplos').mkdir(parents=True,exist_ok=True);(folder/'exercicios').mkdir(exist_ok=True)
    for j,(name,run,want) in enumerate(t['runs'],1):
        code=t['definition'].rstrip()+'\n\n'+run+'\n'
        header=comments(f'{t["title"]} — {name.replace("_"," ")}\nObjetivo: {t["goal"]}\nDomínio: valores e limites declarados no código; preços em centavos quando presentes.\nExecução: Python 3.10+, biblioteca padrão, sem input e sem rede.\nDados sintéticos das Lojas Blue. Não altera bases de ALP ou PED.\nO exemplo de arquivo usa diretório temporário isolado.\nAntes de executar, desenhe os objetos e preveja a saída.\nSaída esperada:\n{want}')
        path=folder/'exemplos'/f'{j:02}_{name}.py';path.write_text(header+'\n'+code,encoding='utf-8')
        manifest.append({'path':path.relative_to(root/'pratica').as_posix(),'expected':want})
    if i==16:
        p=folder/'exemplos/07_projeto_com_colaboradores.py';p.write_bytes((source/'projeto_com_colaboradores.py').read_bytes())
        manifest.append({'path':p.relative_to(root/'pratica').as_posix(),'expected':'5 5\n1 evento(s); 0 falha(s)\nRecusada: Limite da política\n5 5\nJSON recuperado: Centro 5'})
    for j,(title,task,cases) in enumerate(t['tasks'],1):
        text=f'{j:02} — {title}\n\nObjetivo: {t["goal"]}\nEnunciado\n{task}\n\nEntradas e restrições\nUse dados sintéticos; inteiros em centavos para preços. Declare condições adicionais da sua solução.\n\nCasos e critérios de conferência\n{cases}\n\nEntrega\nImplemente abaixo. Inclua docstrings e testes que verifiquem o contrato observável.\nExplique uma execução válida e um limite. Consulte os exemplos desta pasta se precisar.\nNão há solução pronta neste arquivo.'
        (folder/'exercicios'/f'{j:02}_implementar.py').write_text(comments(text),encoding='utf-8')
    trace=t['definition']+'\n'+t['runs'][0][1]
    (folder/'exercicios/08_teste_de_mesa.py').write_text(comments(f'Teste de mesa — {t["title"]}\n\nEnunciado\nSem executar, percorra o programa e registre: nomes, objetos, campos, chamadas, valores retornados e saída.\nUse setas para referências; marque cada alteração. Depois execute e compare com o exemplo 01.\n\nPrograma para analisar\n{trace}\n\nCritérios\nMostre estados intermediários, não apenas a saída final.\nJustifique quais instruções alteram estado e quais apenas consultam.'),encoding='utf-8')
    (folder/'exercicios/09_comparar_cenarios.py').write_text(comments(f'Comparar cenários — {t["title"]}\n\nEnunciado\nUse as definições dos exemplos desta pasta. Analise os trechos abaixo em execuções independentes.\nPreveja as saídas e desenhe os objetos em cada caso. Depois execute e explique a diferença.\n\nCenário A\n{t["runs"][1][1]}\n\nCenário B\n{t["runs"][2][1]}\n\nCritérios\nCompare com os cabeçalhos dos exemplos 02 e 03. A entrega deve explicar a causa da diferença, com referência ao contrato e ao estado.'),encoding='utf-8')
    (folder/'exercicios/10_investigar_contrato.py').write_text(comments(f'Investigar o contrato — {t["title"]}\n\nEnunciado\n{t["question"]}\n\nProduza uma resposta fundamentada e um programa pequeno que permita observar sua justificativa.\nDeclare entradas, estado inicial, comportamento esperado e limites da conclusão.\n\nCritérios\nDiferencie regras da linguagem, escolhas do domínio e limitações do exemplo.\nInclua uma variação do cenário e explique se a conclusão permanece válida.\nA demonstração deve ser executável isoladamente; não altere exemplos de outros capítulos.'),encoding='utf-8')
    (folder/'README.md').write_text(f'# {i+1:02} — {t["title"]}\n\n{t["goal"]}\n\nLeia o caderno, execute exemplos em ordem e resolva os dez exercícios. Os exemplos são independentes.\n\n## Exemplos\n'+ '\n'.join(f'- [{p.name}](exemplos/{p.name})' for p in sorted((folder/'exemplos').glob('*.py')))+'\n\n## Exercícios\n'+ '\n'.join(f'- [{p.name}](exercicios/{p.name})' for p in sorted((folder/'exercicios').glob('*.py')))+'\n',encoding='utf-8')
    order.append(f'## {i+1:02} — {t["title"]}\n\n{t["goal"]}\n\n[Pasta e arquivos]({t["slug"]}/README.md). Explique os cenários e o contrato antes de avançar.\n')
    teacher.append(f'## {i+1:02} — {t["title"]}\n\nAbertura: {t["sections"][0][0]}. Use o diagrama e o laboratório para comparar cenários.\n\nPergunta de fechamento: {t["question"]}\n\nReferência: {t["answer"]}\n\nPrática: dez exercícios; conferir justificativa e limites, além do resultado.\n')
    if i+1 in guides:
        (folder/'ROTEIRO_VISUAL.md').write_text(guides[i+1],encoding='utf-8')
        with (folder/'README.md').open('a',encoding='utf-8') as readme:
            readme.write('\n## Percurso visual e dinâmica no papel\n\n[ROTEIRO_VISUAL.md](ROTEIRO_VISUAL.md): previsões, tabela de estados e experiência com cartões.\n')
    anchors=[]
    body=f'<p class="article-subtitle">{esc(t["goal"])}</p><aside class="callout"><div class="callout-label">UMA IDEIA DE CADA VEZ</div><p>Leia a situação, desenhe os objetos e preveja o resultado. Experimente o laboratório e depois execute os arquivos Python. Os dados são sintéticos; preços usam centavos inteiros.</p></aside>'
    body+='<div class="poo-lesson-map"><strong>Neste percurso</strong><ol>'+''.join('<li>'+esc(title)+'</li>' for title,_ in t['sections'])+'</ol></div>'
    for j,(title,text) in enumerate(t['sections'],1):
        key=f'parte-{j}';anchors.append((key,title))
        body+=f'<h2 id="{key}">{j}. {esc(title)} <a class="anchor" href="#{key}" aria-label="Link para esta seção">#</a></h2>'+paragraphs(text)
        if j==2:
            (root/'assets/diagramas'/f'{i+1:02}.svg').write_text(svg_diagram(i+1,t['title'],diagrams[i]),encoding='utf-8')
            body+=f'<figure class="poo-diagram-scroll" tabindex="0" role="group" aria-label="Mapa visual; em tela pequena, role horizontalmente"><img src="../assets/diagramas/{i+1:02}.svg" alt="{esc(t["title"])}: {esc("; ".join(a+": "+b for a,b in diagrams[i]))}" width="900" height="365"></figure><p><small>Leia cada caixa como um papel ou um objeto e siga os rótulos das setas. <a href="../assets/diagramas/{i+1:02}.svg">Abrir o diagrama ampliado</a>.</small></p>'
        search.append(dict(module='POO',num=f'{i+1:02}',title=title,url=f'cadernos/{t["slug"]}.html#{key}',text=text))
    timeline = '<div class="trace-timeline"><label>Percorrer as etapas<input type="range" min="1" value="1" data-trace-progress aria-label="Etapa da demonstração"></label><button type="button" data-trace-finish>Ver resultado</button></div>' if i in (1,2) else ''
    anchors.append(('laboratorio','Laboratório visual'))
    body+=f'''<h2 id="laboratorio">Laboratório visual · experimente antes de executar</h2><section class="poo-lab" data-poo-lab="{i+1}" aria-label="Laboratório de {esc(t['title'])}"><div class="poo-lab-heading"><h3>{esc(t['title'])} em movimento</h3><button type="button" data-expand>Ampliar atividade</button></div><p>Escolha um cenário, altere os dados e registre sua previsão. As caixas mostram papéis, referências e valores. A borda e o rótulo “Em foco nesta etapa” destacam o que observar. Para identificar uma alteração de estado, compare os valores antes e depois; selecionar um método ou consultar um dado não implica modificar o objeto. Esta é uma simulação conceitual; os programas Python completos estão no pacote.</p><div class="poo-controls" data-controls></div><div class="poo-prediction"><label class="poo-field"><span data-prompt>Preveja o resultado</span><input type="number" step="1" data-prediction></label><div class="poo-actions"><button type="button" data-check>Conferir previsão</button></div><p class="poo-feedback" data-feedback role="status" aria-live="polite"></p></div><p class="poo-status" data-status role="status" aria-live="polite"></p><code class="poo-operation" data-operation></code><div class="poo-cards" data-cards></div>{timeline}<div class="poo-actions"><button type="button" data-back>Etapa anterior</button><span class="poo-count" data-step-count></span><button type="button" data-next>Próxima etapa</button><button type="button" data-reset>Restaurar cenário inicial</button></div><details><summary>{esc(t['question'])}</summary><p>{esc(t['answer'])}</p></details></section>'''
    if i in (1,2):
        start=body.index('<section class="poo-lab" data-poo-lab=')
        panel=body[start:]
        panel=panel.replace('data-poo-lab=', 'data-rich-trace data-poo-lab=',1)
        setup_start=panel.index('<p>Escolha um cenário')
        setup_end=panel.index('<p class="poo-status"')
        setup=panel[setup_start:setup_end]
        setup=setup.replace(setup[:setup.index('<div class="poo-controls"')],'<p>Preveja antes de avançar. Siga as setas, observe os atributos e compare a linha destacada com o estado. A faixa de etapas permite voltar a qualquer fotografia da execução.</p>')
        panel=panel[:setup_start]+'<details class="trace-setup" data-trace-setup open><summary>Configurar cenário e registrar previsão</summary>'+setup+'</details>'+panel[setup_end:]
        status_start=panel.index('<p class="poo-status"')
        status_end=panel.index('</p>',status_start)+4
        status=panel[status_start:status_end]
        navigation_start=panel.index('<div class="trace-timeline"')
        navigation_end=panel.index('<details>',navigation_start)
        navigation=panel[navigation_start:navigation_end]
        panel=panel[:navigation_start]+panel[navigation_end:]
        panel=panel[:status_start]+'<div class="trace-toolbar">'+navigation+status+'</div>'+panel[status_end:]
        body=body[:start]+panel
    anchors.append(('exemplos','Exemplos acompanhados'))
    body+='<h2 id="exemplos">Exemplos acompanhados · leia, preveja e compare</h2><p>O primeiro programa é completo. Nos seguintes, mantenha as definições do primeiro e substitua apenas o trecho de execução. No ZIP, cada arquivo já inclui tudo de que precisa e roda isoladamente.</p>'
    for j,(name,run,want) in enumerate(t['runs'],1):
        body+=f'<h3 id="exemplo-{j}">{j}. {esc(name.replace("_"," ").capitalize())}</h3>'
        body+=codebox(t['definition'].rstrip()+'\n\n'+run if j==1 else run)
        body+='<div class="poo-output"><strong>Saída esperada</strong><pre>'+esc(want)+'</pre></div>'
        body+='<p><strong>Leia o resultado:</strong> '+esc(notes[i][j-1])+'</p>'
    if i==16:
        body+='<h3 id="integracao">7. Um projeto completo com colaboradores</h3><p>Este programa reúne posições encapsuladas, política recebida por contrato, fábrica simples, evento imutável, observadores e adaptação JSON. Cada papel tem um motivo para existir. Erros de observadores são devolvidos depois da transferência; não desfazem uma operação já concluída.</p>'+codebox((source/'projeto_com_colaboradores.py').read_text(encoding='utf-8'))
    anchors.append(('desafios','Preveja o código'))
    body+='<h2 id="desafios">Atividade · preveja a saída e justifique</h2><p>Sem executar, escreva a saída de cada trecho. Eles usam as definições deste caderno. Considere execuções independentes, sem carregar alterações de um cenário para outro.</p>'
    for j,(name,run,want) in enumerate(t['runs'][3:],1):
        body+=f'<section class="poo-lab" data-code-challenge data-expected="{esc(want,quote=True)}"><h3>Desafio {j} · {esc(name.replace("_"," "))}</h3>'+codebox(run)+f'<label class="poo-field">Sua previsão, uma linha por vez<textarea spellcheck="false" aria-label="Previsão do desafio {j}"></textarea></label><div class="poo-actions"><button type="button" data-check>Conferir saída</button><button type="button" data-reset>Limpar previsão</button></div><p class="poo-feedback" role="status" data-feedback></p><details><summary>Ver saída e orientação</summary><pre>{esc(want)}</pre><p>{esc(t["answer"])} Compare retorno, efeito e ordem das chamadas; explique por que a saída corresponde ao contrato.</p></details></section>'
    anchors.append(('dinamica','Dinâmica sem computador'))
    body+='<h2 id="dinamica">Dinâmica com fichas · tornar o estado visível</h2><p>Forme grupos com uma pessoa como cliente, outras como objetos e uma como conferente do contrato. Escreva os nomes nas fichas e use tiras de papel como setas de referência. Valores ficam dentro das caixas de objeto; referências ficam fora. Uma mudança de valor substitui o cartão do atributo, sem criar automaticamente outro objeto.</p><ol><li>Monte o cenário inicial do laboratório e leia a chamada em voz alta.</li><li>Antes de mover cartões, cada participante registra sua previsão individual.</li><li>O responsável pelo contrato confere as entradas. Se houver recusa, os valores permanecem.</li><li>Marque com um cartão “alterado” somente as caixas que mudaram; mostre o valor retornado separadamente.</li><li>Troque o cenário e peça a outro grupo que explique o efeito sem executar Python.</li></ol><p><strong>Pergunta de discussão:</strong> '+esc(t['question'])+'</p>'
    anchors.append(('testar','Teste e revisão'))
    body+='<h2 id="testar">Teste o comportamento e revise o desenho</h2><p>Um teste prepara seu próprio cenário, executa uma operação e compara o resultado com o contrato. Nos exemplos com recusa, confira também o estado preservado. Nos exemplos de colaboração, confira qual objeto fornece a resposta. Use asserções durante o estudo e organize testes de comportamento em <code>unittest</code>; não execute Python com <code>-O</code> para estudar verificações feitas com <code>assert</code>.</p><aside class="callout"><div class="callout-label">EXPLIQUE ANTES DE AVANÇAR</div><p>'+esc(t['answer'])+'</p></aside>'
    anchors.append(('pratica','Prática no pacote completo'))
    body+=f'<h2 id="pratica">Prática em Python · exemplos e dez exercícios</h2><p>O pacote único contém os 17 assuntos em ordem. Abra <code>{t["slug"]}/README.md</code>, execute os exemplos e resolva os enunciados dos arquivos <code>exercicios/</code>. Há implementação, teste de mesa, comparação e investigação de contrato. Os exercícios não trazem solução pronta.</p><div class="poo-table-wrap"><table><thead><tr><th>Exercício</th><th>O que produzir</th></tr></thead><tbody>'+''.join(f'<tr><td>{j:02} · {esc(title)}</td><td>{esc(task)}</td></tr>' for j,(title,task,_) in enumerate(t['tasks'],1))+'<tr><td>08 · Teste de mesa</td><td>Estados e saídas de uma execução.</td></tr><tr><td>09 · Comparação</td><td>Explicação de dois cenários diferentes.</td></tr><tr><td>10 · Contrato</td><td>Justificativa apoiada por um programa próprio.</td></tr></tbody></table></div><p><a class="download-link" href="../arquivos/POO_Lojas_Blue.zip" download>Baixar pacote completo de POO · exemplos e exercícios</a></p>'
    if i in [3,9,15]:
        sources={3:[('Modelo de dados: criação e finalização','https://docs.python.org/3.12/reference/datamodel.html#basic-customization'),('Contextos e fechamento','https://docs.python.org/3.12/library/contextlib.html')],9:[('ABC e métodos abstratos','https://docs.python.org/3.12/library/abc.html'),('Protocol e tipagem','https://docs.python.org/3.12/library/typing.html#typing.Protocol')],15:[('Conversão JSON','https://docs.python.org/3.12/library/json.html')]}
        body+='<h2 id="referencias">Para consultar na documentação</h2><p>'+ ' · '.join(f'<a href="{url}">{label}</a>' for label,url in sources[i])+'</p>'
    body+=f'<div class="article-finish"><h2>Concluiu a leitura?</h2><p>Explique uma execução válida, um limite e a responsabilidade de cada objeto.</p><button class="complete-btn" type="button" data-complete="{t["slug"]}"><span>Marcar como lido</span></button></div><nav class="pager" aria-label="Próximo e anterior">'
    body+=f'<a class="pager-link" href="{topics[i-1]["slug"]}.html">← {esc(topics[i-1]["title"])}</a>' if i else '<span></span>'
    if i<len(topics)-1:body+=f'<a class="pager-link pager-next" href="{topics[i+1]["slug"]}.html">{esc(topics[i+1]["title"])} →</a>'
    body+='</nav>'
    (root/'cadernos'/f'{t["slug"]}.html').write_text(shell(t['title'],body,i,anchors),encoding='utf-8')

count=len(manifest);exercises=sum(1 for _ in (root/'pratica').glob('*/exercicios/*.py'))
(root/'pratica/README.md').write_text(f'# POO — Lojas Blue\n\n17 assuntos, {count} exemplos independentes e {exercises} exercícios com enunciado no próprio .py.\n\nPython 3.10+, biblioteca padrão, UTF-8. Sem pacotes externos, rede ou entrada interativa. Exemplos de arquivo usam diretório temporário; exercícios que pedem gravação devem usar saidas/.\n\nComece por ORDEM_DE_ESTUDO.md. Rode um arquivo por vez, por exemplo:\n\n`python 01_do_registro_ao_objeto/exemplos/01_retirada_valida.py`\n\nCada assunto tem exemplos/ e exercicios/. Os exemplos contêm saída prevista; exercícios contêm casos e critérios, sem solução pronta. Testes aparecem ao longo da trilha e unittest no projeto.\n\nGUIA_DOCENTE.md traz orientações de uso; não integra uma área autenticada. Os laboratórios estão nas páginas do curso.\n',encoding='utf-8')
(root/'pratica/ORDEM_DE_ESTUDO.md').write_text('\n'.join(order),encoding='utf-8')
(root/'pratica/GUIA_DOCENTE.md').write_text('\n'.join(teacher),encoding='utf-8')
(root/'pratica/INDICE_OFFLINE.html').write_text(offline_index(root/'pratica','POO'),encoding='utf-8')
with (root/'pratica/README.md').open('a',encoding='utf-8') as f:f.write('\nPara navegar pelos arquivos sem servidor, abra INDICE_OFFLINE.html após extrair o ZIP.\n')
(root/'assets/search-index.json').write_text(json.dumps(search,ensure_ascii=False),encoding='utf-8')
(root/'assets/search-index.js').write_text('window.COURSE_SEARCH_INDEX='+json.dumps(search,ensure_ascii=False)+';\n',encoding='utf-8')
(root/'assets/poo.js').write_bytes((source/'labs-ui.js').read_bytes())
(root/'assets/poo-labs-model.js').write_bytes((source/'labs-model.js').read_bytes())
(root/'assets/poo.css').write_bytes((source/'labs.css').read_bytes()+b'\n'+(source/'object-trace.css').read_bytes())
for name in ['object-trace-model.js','object-trace-ui.js']:
    (root/'assets'/name).write_bytes((source/name).read_bytes())
(root/'assets/exemplos-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
body=f'<p class="article-subtitle">Da primeira ficha de estoque a um projeto com contratos, colaboradores e padrões de projeto.</p><aside class="callout"><div class="callout-label">COMECE AQUI</div><p>17 cadernos · {count} exemplos · {exercises} exercícios. Cada assunto tem um laboratório visual com cenários e três desafios de previsão. Os cadernos 02 e 03 incluem percursos detalhados de objetos, referências e self, com diagramas, linhas de Python destacadas e roteiros no pacote. Requer funções e coleções de ALP/PED; classes são ensinadas desde o início.</p></aside><h2 id="percurso">Uma trilha para construir entendimento</h2><p>Identifique estado e responsabilidade; crie objetos e proteja suas regras. Faça-os colaborar antes de estudar herança. Formalize contratos e dependências e depois use Strategy, Factory, Observer e Singleton com problemas concretos. JSON e um projeto integrado conectam os assuntos. Testes acompanham o percurso desde o começo.</p><p><a class="download-link" href="arquivos/POO_Lojas_Blue.zip" download>Baixar pacote único completo · {count} exemplos e {exercises} exercícios</a></p><div class="module-grid">'
for i,t in enumerate(topics):
    body+=f'<a class="module-card" href="cadernos/{t["slug"]}.html"><span class="nav-index">{i+1:02}</span><h3>{esc(t["title"])}</h3><p>{esc(t["goal"])}</p><small>{7 if i==16 else 6} exemplos · 10 exercícios · laboratório visual</small></a>'
body+='</div><h2 id="estudar">Como estudar</h2><p>Primeiro leia e desenhe; depois registre uma previsão e percorra as etapas. Altere os cenários para investigar os limites. Execute os exemplos Python isoladamente e resolva os exercícios do mesmo assunto. Use a marcação de leitura para acompanhar os cadernos; ela não substitui a conferência da prática.</p><p><a href="../alp/index.html">Rever ALP e seu pacote completo</a> · <a href="../ped/index.html">Rever PED e seu pacote completo</a></p>'
(root/'index.html').write_text(shell('Programação Orientada a Objetos',body,None,[('percurso','Percurso'),('estudar','Como estudar')]),encoding='utf-8')
for legacy,target in legacy_map.items():
    if legacy==target:continue
    title=next(t['title'] for t in topics if t['slug']==target)
    url=target+'.html'+('#parte-7' if legacy=='11_testes_de_objetos' else '')
    (root/'cadernos'/f'{legacy}.html').write_text(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="refresh" content="0;url={url}"><link rel="canonical" href="{url}"><title>{esc(title)} · POO</title></head><body><p>Este assunto faz parte da trilha reorganizada de POO.</p><p><a href="{url}">Abrir {esc(title)}</a></p></body></html>',encoding='utf-8')
zip_tree(root/'arquivos/POO_Lojas_Blue.zip',root/'pratica','POO')
# Links antigos de pacotes por assunto continuam levando ao assunto correspondente.
for legacy,target in legacy_map.items():zip_tree(root/'arquivos'/f'POO_{legacy}.zip',root/'pratica'/target,'POO/'+target)
(root/'README.md').write_text(f'# POO\n\n17 cadernos, {count} exemplos executáveis e {exercises} exercícios. Um laboratório conceitual por caderno, com cenários modificáveis e três desafios de previsão. Nos cadernos 02 e 03, oito percursos detalham objetos, referências, self e retorno, com roteiros visuais no pacote. Componentes de navegação, tema, busca, cópia e progresso em ../shared/.\n\nPacote completo: arquivos/POO_Lojas_Blue.zip. As rotas antigas de cadernos são preservadas como redirecionamentos; os antigos ZIPs por assunto são atualizados por compatibilidade.\n\nGerador e conteúdo em ferramentas/. Validação: python ferramentas/verify.py --repo ../.. (a partir de materiais/poo, prefira passar o caminho absoluto da raiz). O comando padrão valida POO; --all-packages também confere os pacotes de ALP/PED. Testes em navegador real: tests/browser.test.cjs (Playwright apenas no ambiente de testes).\n',encoding='utf-8')
print(f'Gerado: 17 cadernos; {count} exemplos; {exercises} exercícios; pacote completo e rotas compatíveis.')
