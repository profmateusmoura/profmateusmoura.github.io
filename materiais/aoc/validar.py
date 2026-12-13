from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import re,subprocess,json
root=Path(__file__).parent
class Page(HTMLParser):
 def __init__(self,text):
  super().__init__();self.ids=[];self.links=[];self.feed(text)
 def handle_starttag(self,t,a):
  d=dict(a)
  if 'id'in d:self.ids.append(d['id'])
  for k in ('href','src'):
   if k in d:self.links.append(d[k])
pages={p.resolve():Page(p.read_text(encoding='utf-8')) for p in root.rglob('*.html')}
for p,x in pages.items():
 assert len(x.ids)==len(set(x.ids)),p
 for link in x.links:
  u=urlsplit(link)
  if u.scheme or u.netloc:continue
  target=(p.parent/unquote(u.path)).resolve() if u.path else p
  assert target.exists(),(p,link)
  if u.fragment and target in pages:assert u.fragment in pages[target].ids,(p,link)
 assert len(re.findall('data-visited=',p.read_text(encoding='utf-8')))==8
manifest=json.loads((root/'manifesto-detalhamentos.json').read_text(encoding='utf-8'))
for chapter in manifest:
 p=root/'modulos'/('modulo-'+str(chapter['chapter']).zfill(2)+'.html')
 assert set(chapter['labs']).issubset(set(pages[p.resolve()].ids)),('Controles da origem perdidos',p)
 text=p.read_text(encoding='utf-8')
 assert len(re.findall(r'class="sim-box"',text))==6,('Quantidade de laboratórios',p)
source=(root/'js/search-index.js').read_text(encoding='utf-8').split('=',1)[1].rstrip(';')
entries=json.loads(source)
assert len(entries)==57
for item in entries:
 target,anchor=item['url'].split('#')
 assert anchor in pages[(root/target).resolve()].ids
for p in (root/'js').glob('*.js'):subprocess.run(['node','--check',str(p)],check=True)
subprocess.run(['node',str(root/'testes.cjs')],check=True)
print('OK: nove páginas, links/âncoras, oito módulos por menu e sintaxe JavaScript.')

