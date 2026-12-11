"""Diagramas vetoriais autorais, com relações identificadas."""
import html, textwrap
def svg_diagram(number,title,items):
    esc=html.escape
    fork=number in [2,8,9,10,14]
    merge=number in [7,13,15]
    pos=[(320,35),(70,220),(570,220)] if fork else [(70,35),(570,35),(320,220)] if merge else [(25,105),(325,105),(625,105)]
    edges=[(450,135,200,220),(450,135,700,220)] if fork else [(200,135,450,220),(700,135,450,220)] if merge else [(285,155,325,155),(585,155,625,155)]
    if number==11:edges[1]=(625,155,585,155)
    labels={1:['fornece dados','coordena'],2:['instanciar','instanciar'],3:['fornece instância','produz'],4:['cria e inicializa','separar de'],5:['solicita escrita','autoriza se válido'],6:['contém linha','referencia produto'],7:['comparar valores','comparar identidade'],8:['implementação base','especialização'],9:['mesma operação','outra implementação'],10:['exigir operação','testar semântica'],11:['usa contrato','detalhe implementa'],12:['recebe capacidade','escolhe implementação'],13:['produz frete','produz frete'],14:['notifica','notifica'],15:['devolve #1','devolve #1'],16:['converter','validar ao reconstruir'],17:['validar e coordenar','conservar total']}[number]
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="365" viewBox="0 0 900 365" role="img" aria-labelledby="title desc"><title id="title">{esc(title)}</title><desc id="desc">'+esc('; '.join(a+': '+b for a,b in items))+'. Relações: '+esc('; '.join(labels))+'</desc><defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="9" refY="4" orient="auto"><path d="M0,0 L9,4 L0,8" fill="#245e52"/></marker></defs><rect width="900" height="365" rx="16" fill="#f3f8f5"/>'
    for j,(x1,y1,x2,y2) in enumerate(edges):
        s+=f'<path d="M{x1},{y1} L{x2},{y2}" stroke="#245e52" stroke-width="3" fill="none" marker-end="url(#arrow)"/>'
        if fork or merge:
            x=(x1+x2)/2;y=(y1+y2)/2
            s+=f'<rect x="{x-100}" y="{y-16}" width="200" height="25" rx="8" fill="#f3f8f5"/><text x="{x}" y="{y+2}" text-anchor="middle" font-size="14" font-family="sans-serif" fill="#183128">{esc(labels[j])}</text>'
        else:
            x=(x1+x2)/2;s+=f'<text x="{x}" y="75" text-anchor="middle" font-size="14" font-family="sans-serif" fill="#183128">'
            for k,line in enumerate(textwrap.wrap(labels[j],17)):s+=f'<tspan x="{x}" dy="{0 if k==0 else 18}">{esc(line)}</tspan>'
            s+='</text>'
    colors=['#dceef9','#e6e0f7','#e1f0d9']
    for j,((x,y),(a,b)) in enumerate(zip(pos,items)):
        s+=f'<rect x="{x}" y="{y}" width="260" height="105" rx="13" fill="{colors[j]}" stroke="#56756b" stroke-width="2"/><text x="{x+130}" y="{y+27}" text-anchor="middle" font-size="19" font-weight="bold" font-family="sans-serif" fill="#183128">{esc(a)}</text>'
        for k,line in enumerate(textwrap.wrap(b,28)):s+=f'<text x="{x+130}" y="{y+54+k*20}" text-anchor="middle" font-size="16" font-family="sans-serif" fill="#183128">{esc(line)}</text>'
    s+='<text x="450" y="351" text-anchor="middle" font-family="sans-serif" font-size="13" fill="#435b52">Lojas Blue · caixas representam papéis ou objetos; leia o significado de cada seta.</text></svg>'
    return s

def offline_index(practice,course):
    from pathlib import Path
    groups=sorted(p for p in practice.iterdir() if p.is_dir() and (p/'exemplos').is_dir())
    esc=html.escape
    s=f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Prática offline · {course}</title><style>body{{font:1rem/1.65 system-ui,sans-serif;max-width:1000px;margin:auto;padding:1.5rem;background:#f7f8f5;color:#183128}}a{{color:#175c49;overflow-wrap:anywhere}}section{{background:white;border:1px solid #bdcdc4;border-radius:1rem;padding:1rem;margin:1rem 0}}summary{{font-weight:700;cursor:pointer;padding:.5rem}}li{{margin:.5rem 0}}:focus-visible{{outline:3px solid #175c49;outline-offset:3px}}</style></head><body><h1>{course} · exemplos e exercícios</h1><p>Índice local do pacote completo. Extraia todos os arquivos antes de usar. Os enunciados estão nos próprios arquivos Python. Abra cada .py no editor e execute pelo terminal; clicar no link não executa Python no navegador.</p><p><a href="README.md">Orientações iniciais</a> · <a href="ORDEM_DE_ESTUDO.md">Ordem de estudo</a></p>'
    for group in groups:
        s+='<section><h2>'+esc(group.name.replace('_',' '))+'</h2>'
        for sub,label in [('exemplos','Exemplos completos'),('exercicios','Exercícios para resolver')]:
            s+='<details><summary>'+label+'</summary><ol>'
            for p in sorted((group/sub).glob('*.py')):
                href=p.relative_to(practice).as_posix();s+=f'<li><a href="{href}">{esc(p.name.replace("_"," "))}</a></li>'
            s+='</ol></details>'
        s+='</section>'
    return s+'</body></html>'
