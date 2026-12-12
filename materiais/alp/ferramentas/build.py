"""Gera a nova edição de ALP na pasta generated; não publica nem altera o Git."""
from pathlib import Path
import html,json,re,ast,io,tokenize,keyword,builtins,zipfile,shutil
from chapters import chapters,legacy_map
from legacy import sections,copy_practice
from problems import problems
from engine import python_code
from complementos import sections as extra_sections, BADGES
HERE=Path(__file__).parent;root=HERE/'generated';original=HERE/'original'
esc=html.escape
for d in ['cadernos','assets','arquivos','pratica','fluxogramas','ferramentas','tests']:(root/d).mkdir(parents=True,exist_ok=True)
graphs=json.loads((root/'data.json').read_text(encoding='utf-8'));byid={g['id']:g for g in graphs}
mapping=copy_practice(original,root,chapters,legacy_map)

def comments(text):return '\n'.join('# '+line.rstrip() if line.strip() else '#' for line in text.splitlines())+'\n'
def syntax(code):
    offsets=[0]
    for line in code.splitlines(keepends=True):offsets.append(offsets[-1]+len(line))
    out=[];end=0
    for t in tokenize.generate_tokens(io.StringIO(code).readline):
        cls='c1' if t.type==tokenize.COMMENT else 's' if t.type==tokenize.STRING else 'mi' if t.type==tokenize.NUMBER else 'k' if t.type==tokenize.NAME and keyword.iskeyword(t.string) else 'nb' if t.type==tokenize.NAME and t.string in dir(builtins) else ''
        if cls:
            a=offsets[t.start[0]-1]+t.start[1];b=offsets[t.end[0]-1]+t.end[1];out.extend([esc(code[end:a]),f'<span class="{cls}">{esc(code[a:b])}</span>']);end=b
    return ''.join(out)+esc(code[end:])
def codebox(code):return '<div class="code-shell"><div class="code-head"><span class="code-lang">Python</span><button type="button" class="copy-code" aria-label="Copiar código Python">Copiar</button></div><pre class="highlight"><code>'+syntax(code)+'</code></pre></div>'
def paras(text):return ''.join('<p>'+esc(p)+'</p>' for p in text.split('\n\n'))
def pack(path,folder,prefix):
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(folder.rglob('*')):
            if p.is_file() and '__pycache__' not in p.parts:
                info=zipfile.ZipInfo(prefix+'/'+p.relative_to(folder).as_posix(),(2026,12,11,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;z.writestr(info,p.read_bytes())

manifest=[]
for p in problems:
    folder=root/'pratica'/chapters[p['python_chapter']-1]['slug'];(folder/'exemplos').mkdir(parents=True,exist_ok=True);(folder/'exercicios').mkdir(exist_ok=True)
    g=byid[p['id']];code=python_code(p)
    for i,case in enumerate(g['cases'],1):
        expected='\n'.join(case['output']);answers=[value for _,value in case['frames'][-1]['consumed']]
        filename=f'00_{p["id"]}_{i:02}_cenario.py';f=folder/'exemplos'/filename
        text=comments(f'{p["id"]} — {p["title"]} · {case["title"]}\nObjetivo: comparar um mesmo algoritmo em fluxograma, teste de mesa e Python.\nDomínio: {p["domain"]}\nDados sintéticos das Lojas Blue. Python 3.10+, biblioteca padrão, sem rede e sem gravação de arquivos.\nExecução guiada: responda a cada input, nesta ordem.\nAs aspas delimitam as respostas e não devem ser digitadas; preserve os espaços internos.\n'+('\n'.join(json.dumps(a,ensure_ascii=False) for a in answers) if answers else '(não há leitura)')+'\nSaída esperada dos prints (sem as perguntas de input):\n'+expected+'\nAntes de executar, faça o percurso no fluxograma e registre sua previsão.')
        f.write_text(text+'\n'+code,encoding='utf-8');manifest.append(dict(path=f.relative_to(root/'pratica').as_posix(),inputs=answers,expected=expected,problem=p['id']))
    f=folder/'exercicios'/f'00_{p["id"]}_implementar_fluxograma.py'
    text=f'{p["id"]} — {p["title"]}\n\nEnunciado\n{p["statement"]}\n\nDomínio e regras\n{p["domain"]}\n\nAntes do Python\nResolva a ficha {p["id"]} do Caderno de Fluxogramas: identifique entradas, saídas, regras e desenhe a solução.\nFaça o teste de mesa de dois cenários; depois implemente abaixo.\n\nCasos de conferência\n'
    for case in g['cases']:text+=case['title']+': entradas '+json.dumps(case['inputs'],ensure_ascii=False)+'; saídas '+' / '.join(case['output'])+'\n'
    text+='\nPensamento computacional\n'+p['computational']+'\n\nEntrega\nPrograma independente, fluxograma revisado e justificativa da primeira divergência encontrada.\nOs exemplos deste assunto oferecem apoio; este arquivo não contém solução.'
    f.write_text(comments(text),encoding='utf-8');p['exercise']=f.relative_to(root/'pratica').as_posix()
    ext=folder/'exercicios'/f'00_{p["id"]}_investigar_e_revisar.py'
    ext.write_text(comments(f'{p["id"]} — Investigar e revisar a solução\n\nEnunciado\nRetome sua implementação de {p["title"]}.\n{p["computational"]}\n\nProduza um cenário adicional dentro do domínio e registre entrada, percurso, saída prevista e saída observada.\nDepois escolha uma regra do enunciado e proponha uma alteração. Atualize fluxograma e programa de forma coerente.\n\nCritérios\nDeclare qual regra mudou e quais casos da versão anterior continuam válidos.\nMostre a primeira etapa em que o novo percurso se diferencia.\nNão use recursos de capítulos posteriores.\n\nDomínio original\n{p["domain"]}'),encoding='utf-8')

for i,c in enumerate(chapters,1):
    folder=root/'pratica'/c['slug'];folder.mkdir(parents=True,exist_ok=True)
    for sub in ['exemplos','exercicios']:(folder/sub).mkdir(exist_ok=True)
    if i<3:
        for p in [p for p in problems if p['chapter']==i]:
            (folder/'exercicios'/f'{p["id"]}_planejar_no_papel.py').write_text(comments(f'{p["id"]} — Planejar no papel\n\n{p["statement"]}\n\nDomínio: {p["domain"]}\n\nNesta etapa, resolva no caderno sem escrever código.\nIdentifique dados, resultado esperado, regras e ordem das ações.\nRegistre um teste de mesa e revise a sequência após uma colega executá-la literalmente.\nA implementação Python reaparece em {chapters[p["python_chapter"]-1]["title"]}.\nEste arquivo contém apenas o enunciado, não é um programa pronto.'),encoding='utf-8')
    count_ex=len(list((folder/'exemplos').glob('*.py')));count_tasks=len(list((folder/'exercicios').glob('*.py')))
    c.update(examples=count_ex,exercises=count_tasks)
    (folder/'README.md').write_text(f'# {i:02} — {c["title"]}\n\n{c["goal"]}\n\nComece pelos arquivos 00_F..., ligados às fichas do caderno de fluxogramas. Depois explore os arquivos 10_..., preservados e reorganizados da edição anterior. Os exemplos são independentes; os enunciados dos exercícios estão nos próprios .py.\n\n'+('Esta abertura usa atividades no papel. As implementações dos problemas aparecem nos capítulos informados nas fichas.\n' if i<3 else '')+f'\n{count_ex} exemplos e {count_tasks} exercícios.\n\n## Exemplos\n'+'\n'.join(f'- [{p.name}](exemplos/{p.name})' for p in sorted((folder/'exemplos').glob('*.py')))+'\n\n## Exercícios\n'+'\n'.join(f'- [{p.name}](exercicios/{p.name})' for p in sorted((folder/'exercicios').glob('*.py')))+'\n',encoding='utf-8')

counts=dict(examples=sum(c['examples'] for c in chapters),exercises=sum(c['exercises'] for c in chapters))
(root/'assets/exemplos-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
(root/'assets/legacy-map.json').write_text(json.dumps(mapping,ensure_ascii=False,indent=2),encoding='utf-8')
# Os dados publicados não incluem soluções prontas de exercícios no caderno imprimível.
public={g['id']:{k:g[k] for k in ['id','title','nodes','start','end','functions','scenarios']} for g in graphs}
(root/'assets/flow-data.js').write_text('window.ALP_FLOW_DATA = '+json.dumps(public,ensure_ascii=False).replace('</',r'<\/')+';\n',encoding='utf-8')
for a,b in [('flow-model.js','flow-model.js'),('flow-ui.js','flow-ui.js'),('flow.css','flow.css'),('extras-model.js','extras-model.js'),('extras-ui.js','extras-ui.js'),('extras.css','extras.css')]:shutil.copyfile(HERE/a,root/'assets'/b)
shutil.copyfile(original/'assets/favicon.svg',root/'assets/favicon.svg')

template=(original/'cadernos/01_output.html').read_text(encoding='utf-8')
groups={0:'Pensar e representar',2:'Dados e expressões',6:'Decisões e repetições',12:'Funções e integração'}
def shell(title,body,current=None,toc=()):
    prefix='../' if current is not None else './';s=template
    s=re.sub(r'<title>.*?</title>',f'<title>{esc(title)} · ALP</title>',s)
    s=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{esc(title)} — pensamento computacional, fluxogramas, teste de mesa e Python.">',s)
    nav=''
    for i,c in enumerate(chapters):
        if i in groups:nav+='<div class="alp-nav-group">'+groups[i]+'</div>'
        nav+=f'<a class="nav-module {"active" if i==current else ""}" href="{prefix}cadernos/{c["slug"]}.html"><span class="nav-index">{i+1:02}</span><span class="nav-label">{esc(c["title"])}</span><span class="visit-dot" data-visited="{c["slug"]}" title="Caderno concluído"></span></a>'
    s=re.sub(r'<nav class="site-nav".*?</nav>','<nav class="site-nav" aria-label="Cadernos de ALP">'+nav+'</nav>',s,flags=re.S).replace('13 CADERNOS','16 CADERNOS').replace('0/13','0/16')
    s=re.sub(r'<span class="top-current">.*?</span>',f'<span class="top-current">{esc(title)}</span>',s)
    a=s.index('<div class="article-header">');b=s.index('<div class="article-content">',a)+len('<div class="article-content">');end=s.index('</article>',b)
    header=f'<div class="article-header"><div class="article-path">ALP · LOJAS BLUE · {"PERCURSO" if current is None else "CADERNO "+str(current+1).zfill(2)}</div><h1>{esc(title)}</h1></div><div class="article-content">'
    s=s[:a]+header+body+'</div>'+s[end:]
    s=re.sub(r'<aside class="page-toc".*?</aside>','<aside class="page-toc" aria-label="Nesta página"><div class="toc-title">NESTE CADERNO</div>'+''.join(f'<a class="toc-link" href="#{key}">{esc(label)}</a>' for key,label in toc)+'</aside>',s,flags=re.S)
    s=re.sub(r'<script src="[^"]*assets/(?:pratica-data|pratica|alp-labs)\.js" defer></script>','',s)
    s=re.sub(r'<link rel="stylesheet" href="[^"]*assets/pratica\.css">','',s)
    s=s.replace('</head>','<link rel="stylesheet" href="../assets/flow.css"><link rel="stylesheet" href="../assets/extras.css"></head>')
    s=s.replace('</body>','<script src="../assets/flow-data.js" defer></script><script src="../assets/flow-model.js" defer></script><script src="../assets/flow-ui.js" defer></script><script src="../assets/extras-model.js" defer></script><script src="../assets/extras-ui.js" defer></script></body>')
    if current is None:
        s=s.replace('../../../index.html','../../index.html').replace('../../shared/','../shared/').replace('../assets/','./assets/').replace('href="../index.html"','href="./index.html"').replace('data-root="../"','data-root="./"')
    return s

def lab(g,conceptual=False):
    svg=(root/'assets/fluxos'/f'{g["id"]}.svg').read_text(encoding='utf-8')
    return f'''<section class="alp-flow-lab" data-flow-lab="{g['id']}" data-representation="{"plan" if conceptual else "python"}" aria-label="Laboratório {g['id']}"><div class="alp-lab-heading"><h3>{g['id']} · percorra e preveja</h3><button type="button" data-expand>Ampliar atividade</button></div><p>O bloco destacado já executou: observe a instrução, os valores e a saída. Preveja o próximo bloco antes de avançar. A conexão destacada indica o destino escolhido. Ajuste o tamanho ou role o desenho; use Localizar bloco atual para reencontrar a etapa. Voltar restaura um estado anterior, sem executar Python ao contrário.</p><div class="alp-controls"><label class="alp-field">Cenário<select data-scenario></select></label><label class="alp-field">Tamanho do fluxograma · <output data-zoom-label>90%</output><input type="range" data-zoom min="60" max="140" step="10" value="90"></label><label class="alp-check"><input type="checkbox" data-require-prediction checked> Exigir previsão para avançar</label></div><details><summary>Editar respostas do teclado</summary><p>Uma resposta por linha, na ordem das leituras daquele dado. Escreva <code>[vazio]</code> para representar Enter sem texto. Respeite o domínio do problema; a simulação usa inteiros decimais simples e tem limite de etapas.</p><div class="alp-inputs" data-inputs></div><div class="alp-actions"><button type="button" data-apply>Aplicar entradas</button><button type="button" data-default>Restaurar cenário</button></div></details><p class="alp-status" data-status role="status" aria-live="polite"></p><code class="alp-current-code" data-code></code><div class="alp-predict"><strong>Qual será o próximo bloco?</strong><div class="alp-actions" data-options></div><p data-feedback role="status" class="alp-feedback"></p></div><div class="alp-workbench"><div class="alp-flow-viewport" data-viewport tabindex="0" aria-label="Fluxograma; role para acompanhar os blocos">{svg}</div><div class="alp-inspect"><h4>Estado após o bloco</h4><div class="table-scroll" tabindex="0"><table><thead><tr><th>Variável</th><th>Valor</th><th>Tipo</th><th>Alteração</th></tr></thead><tbody data-vars></tbody></table></div><h4>Saída acumulada</h4><pre class="alp-output" data-output></pre><p class="alp-call" data-call></p></div></div><div class="alp-actions"><button type="button" data-back>Bloco anterior</button><button type="button" data-next>Próximo bloco</button><button type="button" data-reset>Reiniciar percurso</button><button type="button" data-focus>Localizar bloco atual</button></div><p class="alp-small">Simulação conceitual dos roteiros deste curso, não um executor geral de Python. No for, o desenho explicita obtenção dos valores de range. As chamadas de função são mostradas como uma operação com argumentos e retorno.</p></section>'''

search=[]
for i,c in enumerate(chapters):
    toc=[];body='<p class="article-subtitle">'+esc(c['goal'])+'</p>'
    body+='<aside class="callout"><div class="callout-label">UM PROBLEMA, VÁRIAS REPRESENTAÇÕES</div><p>Situação → dados e regras → algoritmo → fluxograma → teste de mesa → Python → revisão. O pensamento computacional participa de cada passagem; registre as escolhas no caderno.</p></aside>'
    for j,(title,text) in enumerate(c['sections'],1):
        key=f'ideia-{j}';toc.append((key,title));body+=f'<h2 id="{key}">{j}. {esc(title)}</h2>'+paras(text)
        search.append(dict(module='ALP',num=f'{i+1:02}',title=title,url=f'cadernos/{c["slug"]}.html#{key}',text=text))
    for key,title,content in extra_sections(i+1,codebox):
        body+=f'<h2 id="{key}">{esc(title)}</h2>'+content;toc.append((key,title))
        search.append(dict(module='ALP',num=f'{i+1:02}',title=title,url=f'cadernos/{c["slug"]}.html#{key}',text=re.sub('<[^>]+>',' ',content)))
    if i==0:
        body+='<h2 id="legenda">Leia os símbolos antes de percorrer</h2><figure class="alp-legend"><img src="../assets/fluxos/legenda.svg" width="900" height="420" alt="Terminal; entrada manual com topo inclinado; saída na tela com lateral curva; processamento; decisão; subprograma."></figure><p>Use o formato e o rótulo, além da cor. Setas indicam percurso e os ramos de decisão são identificados. Leitura, conversão e exibição têm símbolos próprios.</p>'
        toc.append(('legenda','Símbolos do fluxograma'))
    if i==1:
        body+='<h2 id="simbolos-em-acao">Escolha a forma pela ação</h2><p>Leia a ação e selecione o símbolo. Explique por que escolheu essa forma antes de conferir.</p>'
        toc.append(('simbolos-em-acao','Escolher símbolos'))
        for expected,question in [('manual','O cliente digita a quantidade no teclado.'),('process','O texto digitado é convertido em um número inteiro.'),('display','A mensagem de saldo é apresentada na tela.'),('decision','A quantidade solicitada cabe no saldo?'),('subprogram','O programa chama a função que calcula o subtotal.'),('terminal','O percurso do atendimento termina.')]:
            body+=f'<section class="callout alp-symbol-quiz" data-symbol-question="{expected}"><h3>{esc(question)}</h3><div class="alp-actions">'
            for key,label in [('manual','Entrada manual'),('process','Processamento'),('display','Exibição na tela'),('decision','Decisão'),('subprogram','Subprograma'),('terminal','Início / Fim')]:body+=f'<button type="button" data-answer="{key}">{label}</button>'
            body+='</div><p data-feedback role="status" aria-live="polite"></p></section>'
    if c['legacy']:
        body+='<h2 id="explicacoes">Aprofunde os conceitos e acompanhe os códigos</h2><p>Leia as explicações em ordem. Preveja a saída dos trechos antes de executar os arquivos completos do pacote.</p>';toc.append(('explicacoes','Explicações e códigos'))
        for topic,numbers in c['legacy']:
            for sec in sections(original/'cadernos'/f'{topic}.html'):
                if numbers is not None and sec['number'] not in numbers:continue
                # IDs das seções antigas são mantidos para links já compartilhados.
                body+=f'<h3 id="{sec["old_id"]}">{esc(sec["title"])}</h3>'+sec['html']
                search.append(dict(module='ALP',num=f'{i+1:02}',title=sec['title'],url=f'cadernos/{c["slug"]}.html#{sec["old_id"]}',text=re.sub('<[^>]+>',' ',sec['html'])))
    for p in [p for p in problems if p['chapter']==i+1]:
        g=byid[p['id']];key='problema-'+p['id'];toc.append((key,p['id']+' · '+p['title']))
        body+=f'<h2 id="{key}">{p["id"]} · {esc(p["title"])}</h2>'+paras(p['statement'])+'<p><strong>Domínio e regras:</strong> '+esc(p['domain'])+'</p>'
        if p['retoma']:body+='<p><strong>Retoma:</strong> '+' · '.join(f'<a href="{chapters[next(x["chapter"] for x in problems if x["id"]==old)-1]["slug"]}.html#problema-{old}">{old}</a>' for old in p['retoma'])+'. Compare seu plano anterior antes de acrescentar a regra nova.</p>'
        body+='<aside class="callout"><div class="callout-label">NO CADERNO, ANTES DA TELA</div><p>Resolva a ficha '+p['id']+': escreva entradas, saídas e regras, desenhe seu fluxograma e registre dois testes. Cubra a solução durante essa primeira tentativa; depois use o laboratório para comparar.</p></aside>'+lab(g,p['chapter']<3)
        if p['chapter']>=3:
            body+='<h3>Do fluxograma ao Python</h3><p>As leituras numéricas foram separadas em receber texto e convertê-lo. Compare cada bloco com a instrução correspondente e acompanhe os valores depois de cada etapa.</p>'+codebox(g['python'])
            body+='<details class="alp-solution"><summary>Conferir as saídas dos cenários</summary>'
            for case in g['cases']:body+='<h4>'+esc(case['title'])+'</h4><p>Respostas: '+esc(json.dumps(case['inputs'],ensure_ascii=False))+'</p><pre>'+esc('\n'.join(case['output']) or '(nenhuma saída)')+'</pre>'
            body+='</details>'
        else:body+='<p>A implementação Python deste plano reaparece em <a href="'+chapters[p['python_chapter']-1]['slug']+'.html#reencontros">'+esc(chapters[p['python_chapter']-1]['title'])+'</a>. Nesta abertura, concentre-se na interpretação e no desenho.</p>'
        if p['functions']:
            body+='<h3>O que acontece dentro do subprograma?</h3>'
            for name,f in p['functions'].items():body+='<p><strong>'+esc(name)+'</strong> recebe '+esc(', '.join(f['params']))+' e devolve o resultado. Retornar não é imprimir: a seta volta ao chamador.</p><figure class="alp-function"><img src="../assets/fluxos/'+p['id']+'_'+name+'.svg" alt="Fluxo interno de '+name+'" width="620" height="360"></figure>'
        body+='<h3>Olhar de pensamento computacional</h3>'+paras(p['computational'])+'<p><strong>Conferência:</strong> explique o caminho de um cenário e a primeira mudança observada ao selecionar outro. Se o programa e o desenho divergirem, localize o primeiro bloco ou instrução em que isso acontece.</p><p><a href="../assets/fluxos/'+p['id']+'.svg">Abrir fluxograma vetorial</a> · <a href="../pratica/'+p['exercise']+'" download>Baixar exercício '+p['id']+' em Python</a></p>'
        search.append(dict(module='ALP',num=f'{i+1:02}',title=p['id']+' '+p['title'],url=f'cadernos/{c["slug"]}.html#{key}',text=p['statement']+' '+p['computational']))
    early=[p for p in problems if p['python_chapter']==i+1 and p['chapter']!=i+1]
    if early:
        body+='<h2 id="reencontros">Reencontro com os planos iniciais</h2>';toc.append(('reencontros','Implementar planos anteriores'))
        for p in early:
            body+='<h3>'+p['id']+' · '+esc(p['title'])+'</h3><p>Retome sua ficha original e compare com esta implementação. Execute os cenários e registre as alterações que seu desenho precisa receber.</p>'+codebox(byid[p['id']]['python'])+'<p><a href="../pratica/'+p['exercise']+'" download>Exercício '+p['id']+'</a></p>'
    body+='<h2 id="pratica">Prática em Python e no caderno</h2>';toc.append(('pratica','Prática completa'))
    body+=f'<p>Este assunto reúne {c["examples"]} exemplos e {c["exercises"]} exercícios. '+('A abertura é feita no papel; a implementação chega nos capítulos indicados.' if i<2 else 'Comece pelos arquivos 00_F..., ligados aos problemas do caderno, e depois pratique as variações 10_... da edição anterior.')+'</p><p><a class="download-link" href="../arquivos/ALP_Lojas_Blue.zip" download>Baixar pacote completo de exemplos e exercícios</a> <a class="download-link" href="../arquivos/ALP_Caderno_Fluxogramas.pdf" download>Baixar caderno imprimível</a> <a class="download-link" href="../arquivos/ALP_Exercicios_Fluxogramas.zip" download>Baixar pacote de fluxogramas</a></p>'
    body+='<h3>Sem computador · executar o plano de outra pessoa</h3><p>Troque o desenho com uma colega. Ela deve seguir somente as setas e os rótulos, registrando condição, valores e saída. Você observa sem completar instruções oralmente. Depois compare o resultado com as regras e revisem o primeiro ponto ambíguo.</p>'
    body+='<h3>Critério para avançar</h3><p>'+esc(c['thinking'])+'</p><p>Explique um cenário comum e um limite, sem apenas ler o código. Anexe ao caderno uma correção justificada, quando houver.</p>'
    body+=f'<div class="article-finish"><h2>Concluiu esta etapa?</h2><p>Compare o plano, o percurso e o resultado antes de avançar.</p><button type="button" class="complete-btn" data-complete="{c["slug"]}"><span>Marcar como lido</span></button></div><nav class="pager" aria-label="Próximo e anterior">'
    body+=f'<a class="pager-link" href="{chapters[i-1]["slug"]}.html">← {esc(chapters[i-1]["title"])}</a>' if i else '<span></span>'
    if i+1<len(chapters):body+=f'<a class="pager-link pager-next" href="{chapters[i+1]["slug"]}.html">{esc(chapters[i+1]["title"])} →</a>'
    body+='</nav>'
    (root/'cadernos'/f'{c["slug"]}.html').write_text(shell(c['title'],body,i,toc),encoding='utf-8')

body=f'<p class="article-subtitle">Compreenda o problema, represente a solução e só então implemente. Pensamento computacional acompanha o percurso inteiro.</p><aside class="callout"><div class="callout-label">COMECE AQUI</div><p>16 cadernos · 32 problemas conectados · {counts["examples"]} exemplos Python · {counts["exercises"]} exercícios. Os dois primeiros cadernos começam pela interpretação e pelo planejamento no papel.</p></aside><h2 id="percurso">Um problema, várias formas de compreender</h2><p>Os mesmos problemas F01 a F32 aparecem no caderno imprimível, nas explicações, nos fluxogramas interativos e nos exercícios Python. Guarde seus primeiros desenhos e retome-os ao estudar novos recursos. Teste de mesa e revisão começam na primeira aula.</p><p><a class="download-link" href="arquivos/ALP_Lojas_Blue.zip" download>Baixar pacote completo · {counts["examples"]} exemplos e {counts["exercises"]} exercícios</a> <a class="download-link" href="arquivos/ALP_Caderno_Fluxogramas.pdf" download>Baixar caderno de fluxogramas</a> <a class="download-link" href="arquivos/ALP_Exercicios_Fluxogramas.zip" download>Baixar pacote de exercícios de fluxogramas</a></p><div class="module-grid">'
for i,c in enumerate(chapters):body+=f'<a class="module-card" href="cadernos/{c["slug"]}.html"><span class="nav-index">{i+1:02}</span><h3>{esc(c["title"])}</h3><span class="x-ementa" data-ementa>{esc(BADGES[i])}</span><p>{esc(c["goal"])}</p><small>{"Planejamento no papel" if i<2 else str(c["examples"])+" exemplos · "+str(c["exercises"])+" exercícios"}</small></a>'
body+='</div><h2 id="caderno">Como usar o caderno de problemas</h2><ol><li>Leia a situação e declare dados, saída e regras.</li><li>Desenhe sua primeira solução sem consultar o fluxo pronto.</li><li>Execute no papel dois cenários e explique o percurso.</li><li>Compare com o laboratório e implemente o exercício de mesmo identificador.</li><li>Revise desenho, teste de mesa e programa com a mesma regra.</li></ol><p><a href="fluxogramas/index.html">Consultar todas as fichas F01–F32</a> · <a href="pratica/INDICE_OFFLINE.html">Catálogo completo de exemplos e exercícios</a> · <a href="../ped/index.html">Continuar depois em PED</a></p>'
(root/'index.html').write_text(shell('Algoritmos e Lógica de Programação',body,None,[('percurso','Percurso'),('caderno','Caderno de problemas')]),encoding='utf-8')

# Manter os antigos endereços públicos. Links de seção apontam ao caderno que a recebeu.
for old,number in legacy_map.items():
    target=chapters[number-1]['slug']+'.html'
    anchors={}
    for c in chapters:
        for topic,numbers in c['legacy']:
            if topic==old:
                for sec in sections(original/'cadernos'/f'{old}.html'):
                    if numbers is None or sec['number'] in numbers:anchors[sec['old_id']]=c['slug']+'.html'
    redirect='const routes='+json.dumps(anchors)+';location.replace((routes[decodeURIComponent(location.hash.slice(1))]||'+json.dumps(target)+')+location.hash);'
    (root/'cadernos'/f'{old}.html').write_text(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ALP · assunto reorganizado</title><link rel="canonical" href="{target}"><script>{redirect}</script></head><body><p>Este assunto integra a trilha reorganizada.</p><a href="{target}">Abrir {esc(chapters[number-1]["title"])}</a></body></html>',encoding='utf-8')

(root/'assets/search-index.json').write_text(json.dumps(search,ensure_ascii=False),encoding='utf-8')
(root/'summary.json').write_text(json.dumps(dict(counts=counts,chapters=chapters,problems=problems),ensure_ascii=False,indent=2),encoding='utf-8')
print('ALP gerado:',counts,'; 16 cadernos; 32 problemas; prática anterior preservada.')
