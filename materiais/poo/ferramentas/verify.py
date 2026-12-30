"""Valida POO e seus ZIPs; --all-packages também confere os pacotes de ALP/PED."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import argparse, ast, json, subprocess, sys, zipfile, re

sys.stdout.reconfigure(encoding='utf-8')
parser=argparse.ArgumentParser();parser.add_argument('--repo',type=Path,required=True);parser.add_argument('--all-packages',action='store_true',help='Confere também os ZIPs completos de ALP e PED');args=parser.parse_args();repo=args.repo.resolve()
root=repo/'materiais/poo'
manifest=json.loads((root/'assets/exemplos-manifest.json').read_text(encoding='utf-8'))
for item in manifest:
    p=root/'pratica'/item['path']
    result=subprocess.run([sys.executable,'-X','utf8',str(p)],capture_output=True,text=True,encoding='utf-8',timeout=8)
    assert result.returncode==0,(p,result.stderr)
    assert result.stdout.strip()==item['expected'],(p,result.stdout,item['expected'])
for p in (root/'pratica').rglob('*.py'):ast.parse(p.read_text(encoding='utf-8'),str(p))
assert len(list((root/'pratica').glob('*/exercicios/*.py')))==170
class Page(HTMLParser):
    def __init__(self):super().__init__();self.ids=set();self.links=[];self.codes=[];self.in_code=False;self.code='';self.nav=0;self.labs=0;self.challenges=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:assert a['id'] not in self.ids,a['id'];self.ids.add(a['id'])
        if tag in ('a','link') and 'href' in a:self.links.append(a['href'])
        if tag in ('script','img') and 'src' in a:self.links.append(a['src'])
        if 'data-visited' in a:self.nav+=1
        if 'data-poo-lab' in a:self.labs+=1
        if 'data-code-challenge' in a:self.challenges+=1
        if tag=='code':self.in_code=True;self.code=''
    def handle_endtag(self,t):
        if t=='code' and self.in_code:self.codes.append(self.code);self.in_code=False
    def handle_data(self,d):
        if self.in_code:self.code+=d
pages={}
for p in root.rglob('*.html'):
    if 'pratica' in p.parts or 'ferramentas' in p.parts:continue
    parsed=Page();parsed.feed(p.read_text(encoding='utf-8'));pages[p.resolve()]=parsed
for p,parsed in pages.items():
    for href in parsed.links:
        u=urlsplit(href)
        if u.scheme or u.netloc or not u.path and not u.fragment:continue
        target=(p.parent/unquote(u.path)).resolve() if u.path else p
        assert target.exists(),(p,href)
        if u.fragment and target in pages:assert unquote(u.fragment) in pages[target].ids,(p,href)
    if parsed.labs:
        assert parsed.nav==17 and parsed.labs==1 and parsed.challenges==3,(p,parsed.nav,parsed.labs,parsed.challenges)
        for code in parsed.codes:
            if '\n' in code:ast.parse(code)
search=json.loads((root/'assets/search-index.json').read_text(encoding='utf-8'))
for item in search:
    u=urlsplit(item['url']);target=(root/u.path).resolve()
    assert target in pages and u.fragment in pages[target].ids,item['url']
inventories={}
archive_errors=[]
courses=[('poo','POO_Lojas_Blue.zip')]
if args.all_packages:courses=[('alp','ALP_Lojas_Blue.zip'),('ped','PED_Praticas_Python.zip')]+courses
for course,name in courses:
    practice=repo/'materiais'/course/'pratica'
    files={p.relative_to(practice).as_posix():p.read_bytes() for p in practice.rglob('*') if p.is_file() and '__pycache__' not in p.parts}
    archive=repo/'materiais'/course/'arquivos'/name
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        packed={'/'.join(n.split('/')[1:]):z.read(n) for n in z.namelist() if not n.endswith('/')}
        missing=sorted(files.keys()-packed.keys());extra=sorted(packed.keys()-files.keys());changed=sorted(n for n in files.keys()&packed.keys() if files[n]!=packed[n])
        if missing or extra or changed:archive_errors.append(f'{course}: ausentes no ZIP={missing}; extras={extra}; conteúdo diferente={changed}')
    offline=Page();offline.feed((practice/'INDICE_OFFLINE.html').read_text(encoding='utf-8'))
    for link in offline.links:
        assert (practice/unquote(urlsplit(link).path)).is_file(),(course,link)
    inventories[course]={'exemplos':len(list(practice.glob('*/exemplos/*.py'))),'exercicios':len(list(practice.glob('*/exercicios/*.py'))),'arquivos':len(files)}
# O índice JS permite busca por file://, sem depender de fetch de JSON.
js=(root/'assets/search-index.js').read_text(encoding='utf-8')
assert json.loads(js.split('=',1)[1].rstrip(';\n'))==search
for page,parsed in pages.items():
    if parsed.labs or page==root/'index.html':
        html=page.read_text(encoding='utf-8')
        assert html.count('assets/search-index.js')==1,page
        assert html.index('assets/search-index.js')<html.index('shared/site.js'),page
        assert 'Mudou nesta etapa' not in html,page
from content import legacy_map
for legacy,target in legacy_map.items():
    folder=root/'pratica'/target
    expected={p.relative_to(folder).as_posix():p.read_bytes() for p in folder.rglob('*') if p.is_file() and '__pycache__' not in p.parts}
    with zipfile.ZipFile(root/'arquivos'/f'POO_{legacy}.zip') as z:
        assert z.testzip() is None
        actual={n.removeprefix(f'POO/{target}/'):z.read(n) for n in z.namelist() if not n.endswith('/')}
        assert actual==expected,legacy
assert not archive_errors,'Pacotes divergentes:\n'+'\n'.join(archive_errors)
print(f'OK: {len(manifest)} exemplos executados e saídas conferidas; 170 exercícios; links, códigos, busca e {len(pages)} páginas.')
print(f'POO: {len(legacy_map)} ZIPs compatíveis conferidos. Pacotes completos com igualdade byte a byte:',json.dumps(inventories,ensure_ascii=False))
