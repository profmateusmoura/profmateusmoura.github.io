"""Conferência estrutural das páginas, dos downloads e da sequência nova."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json,collections,zipfile,ast,sys
HERE=Path(__file__).parent.resolve();root=HERE/'generated';repo=Path(sys.argv[1]) if len(sys.argv)>1 else HERE.parents[2]
class Page(HTMLParser):
    def __init__(self,text):
        super().__init__();self.ids=[];self.links=[];self.labs=[];self.feed(text)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if a.get('id'):self.ids.append(a['id'])
        if a.get('data-flow-lab'):self.labs.append(a['data-flow-lab'])
        for key in ['href','src']:
            if a.get(key):self.links.append(a[key])
pages={p:Page(p.read_text(encoding='utf-8')) for p in root.rglob('*.html') if 'ferramentas' not in p.relative_to(root).parts}
errors=[];links=0
for p,page in pages.items():
    repeated=[key for key,n in collections.Counter(page.ids).items() if n>1]
    if repeated:errors.append((str(p),'IDs repetidos',repeated))
    for url in page.links:
        u=urlsplit(url)
        if u.scheme or u.netloc:continue
        target=(p.parent/unquote(u.path)).resolve() if u.path else p.resolve()
        if not target.is_relative_to(root.resolve()):
            relative=p.relative_to(root);target=(repo/'materiais/alp'/relative.parent/unquote(u.path)).resolve()
        if not target.is_file():errors.append((str(p),'arquivo ausente',url));continue
        if u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:errors.append((str(p),'âncora ausente',url))
        links+=1
assert not errors,'\n'.join(map(str,errors[:25]))
labs=[lab for page in pages.values() for lab in page.labs]
assert len(labs)==len(set(labs))==32
for name,folder,prefix in [('ALP_Lojas_Blue.zip','pratica','ALP'),('ALP_Exercicios_Fluxogramas.zip','fluxogramas','ALP_Fluxogramas')]:
    with zipfile.ZipFile(root/'arquivos'/name) as z:
        assert z.testzip() is None
        expected={prefix+'/'+p.relative_to(root/folder).as_posix():p for p in (root/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts}
        assert set(z.namelist())==set(expected)
        for key,p in expected.items():assert z.read(key)==p.read_bytes(),key
summary=json.loads((root/'summary.json').read_text(encoding='utf-8'))
for n,c in enumerate(summary['chapters'],1):
    for p in (root/'pratica'/c['slug']).glob('exemplos/00_*.py'):
        tree=ast.parse(p.read_text(encoding='utf-8'));types={type(x).__name__ for x in ast.walk(tree)}
        if n<4:assert not any(isinstance(x,ast.Call) and isinstance(x.func,ast.Name) and x.func.id=='input' for x in ast.walk(tree)),p
        if n<7:assert not {'If','For','While','FunctionDef','Match'}&types,p
        if n<10:assert 'For' not in types,p
        if n<13:assert 'FunctionDef' not in types,p
assert len(list((root/'pratica').glob('*/exemplos/*.py')))==206
assert len(list((root/'pratica').glob('*/exercicios/*.py')))==369
print(f'OK: {len(pages)} páginas, {links} links locais, 32 laboratórios, ZIPs idênticos às pastas; pré-requisitos dos exemplos novos e contagens conferidos.')
