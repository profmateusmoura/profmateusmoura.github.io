"""Prepara dados, Python, traços e DOT, sem alterar o repositório de origem."""
from pathlib import Path
import json, textwrap, sys
from problems import problems
from engine import compile_graph, python_code, trace, graph_edges
root=Path(__file__).parent/'generated';(root/'assets/fluxos').mkdir(parents=True,exist_ok=True)
data=[]
for p in problems:
    g=compile_graph(p);g['scenarios']=p['scenarios'];g['problem']=p
    cases=[]
    for c in p['scenarios']:
        frames=trace(g,c['inputs']);cases.append(dict(title=c['title'],inputs=c['inputs'],frames=frames,output=frames[-1]['output']))
    g['cases']=cases;g['python']=python_code(p);data.append(g)
    lines=['digraph G {','graph [rankdir=TB, bgcolor="#f7faf8", pad="0.25", nodesep="0.6", ranksep="0.55", splines=polyline];','node [fontname="Arial", fontsize=17, color="#315c4e", penwidth=2, margin="0.18,0.15", width=2.5, height=0.7];','edge [fontname="Arial", fontsize=14, color="#315c4e", fontcolor="#315c4e", penwidth=2, arrowsize=0.8];']
    for key,n in g['nodes'].items():
        shape='diamond' if n['shape']=='decision' else 'ellipse' if n['shape']=='terminal' else 'box'
        label='\n'.join(textwrap.wrap(n['label'],28,break_long_words=False))
        lines.append(key+' [shape='+shape+', label='+json.dumps(label,ensure_ascii=False)+'];')
    for a,b,label in graph_edges(g):lines.append(a+' -> '+b+' [label='+json.dumps(label,ensure_ascii=False)+'];')
    lines.append('}');(root/'assets/fluxos'/f'{p["id"]}.dot').write_text('\n'.join(lines),encoding='utf-8')
(root/'data.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
print('32 problemas preparados; cenários, código e grafo produzidos pela mesma definição.')
