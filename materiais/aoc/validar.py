from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import re,subprocess,json,hashlib,zipfile,runpy,csv
root=Path(__file__).parent
extra=json.loads((root/'manifesto-complementos.json').read_text(encoding='utf-8'))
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
 assert len(re.findall('data-visited=',p.read_text(encoding='utf-8')))==10
manifest=json.loads((root/'manifesto-detalhamentos.json').read_text(encoding='utf-8'))
for chapter in manifest:
 p=root/'modulos'/('modulo-'+str(chapter['chapter']).zfill(2)+'.html')
 assert set(chapter['labs']).issubset(set(pages[p.resolve()].ids)),('Controles da origem perdidos',p)
 text=p.read_text(encoding='utf-8')
 assert len(re.findall(r'class="sim-box(?:\s|\")',text))==extra['labs'][p.name],('Quantidade de laboratórios',p)
source=(root/'js/search-index.js').read_text(encoding='utf-8').split('=',1)[1].rstrip(';\n')
entries=json.loads(source)
assert len(entries)==extra['search_entries']
for item in entries:
 target,anchor=item['url'].split('#')
 assert anchor in pages[(root/target).resolve()].ids
for p in (root/'js').glob('*.js'):subprocess.run(['node','--check',str(p)],check=True)
subprocess.run(['node',str(root/'testes.cjs')],check=True)
assert len(pages)==11
assert sum(extra['labs'].values())==65
for filename,count in extra['labs'].items():
 text=(root/'modulos'/filename).read_text(encoding='utf-8')
 assert len(re.findall(r'class="sim-box(?:\s|\")',text))==count
assert hashlib.sha256((root/'arquivos/ULA.circ').read_bytes()).hexdigest()==extra['circuit_sha256']
assert hashlib.sha256((root/'arquivos/ULA-corrigida.circ').read_bytes()).hexdigest()==extra['corrected_circuit_sha256']
assert extra['logisim_diagnostic_vectors_per_version']==10551
assert extra['logisim_corrected_unique_vectors']==330496
assert extra['logisim_exhaustive_8_vectors']==327680
native=json.loads((root/'arquivos/ensaio-logisim.json').read_text(encoding='utf-8'))
assert native['corrected_sha256']==extra['corrected_circuit_sha256']
assert native['original_sha256']==extra['circuit_sha256']
assert native['coverage']['word_8_exhaustive'] is True
assert native['coverage']['word_8_pairs']==65536
assert native['results']['corrigida']=={'vectors':330496,'assertion_failures':0,'signed_slt_mismatches':0}
for name,entry in native['diagnostic_sample']['results'].items():
 log=(root/f'arquivos/logisim-{name}.log').read_text(encoding='utf-8')
 assert f"SUMMARY,vectors={entry['vectors']},errors={entry['assertion_failures']},signed_slt_mismatches={entry['signed_slt_mismatches']}," in log
full=json.loads((root/'arquivos/ensaio-8bits.json').read_text(encoding='utf-8'))
assert full['complete'] and full['all_ordered_pairs'] and full['bits']==8
assert (full['pairs_per_operation'],full['total_vectors'],full['total_checks'],full['errors'])==(65536,327680,1638400,0)
assert full['circuit_sha256']==extra['corrected_circuit_sha256']
assert native['results']['corrigida']['vectors']==native['coverage']['cell_vectors']+len(native['coverage']['word_4_circuits'])*native['coverage']['word_4_pairs_per_circuit']*len(native['coverage']['operations'])+full['total_vectors']
assert full['harness_sha256']==hashlib.sha256((root/'arquivos/Exhaustive8.java').read_text(encoding='utf-8').encode('utf-8')).hexdigest()
checker=runpy.run_path(str(root/'arquivos/testar-logisim-8bits.py'))
assert [entry['operation'] for entry in full['results']]==list(checker['OPERATIONS'])
for entry in full['results']:
 log=(root/f"arquivos/logisim-8bits-{entry['operation']}.log").read_text(encoding='utf-8')
 assert f"HARNESS_SHA256,{full['harness_sha256']}\n" in log
 assert checker['parse_log'](log,entry['operation'],full['circuit_sha256'])==entry
with (root/'arquivos/resultados-8bits-logisim.csv').open(encoding='utf-8',newline='') as f:
 rows=list(csv.DictReader(f))
assert rows==[{k:str(v) for k,v in entry.items()} for entry in full['results']]
with zipfile.ZipFile(root/'arquivos/AOC_complementos.zip')as z:
 assert z.testzip()is None
 assert {'ULA.circ','ULA-corrigida.circ','NativeTest.java','testar-logisim.py','ensaio-logisim.md','ensaio-logisim.json','resultados-SLT-logisim.csv','logisim-original.log','logisim-portas.log','logisim-corrigida.log'}.issubset({Path(n).name for n in z.namelist()})
 assert {'Exhaustive8.java','testar-logisim-8bits.py','ensaio-8bits.json','resultados-8bits-logisim.csv',*[f'logisim-8bits-{op}.log' for op in checker['OPERATIONS']]}.issubset({Path(n).name for n in z.namelist()})
 assert not any(Path(n).suffix in ['.jar','.class'] for n in z.namelist())
 for name in z.namelist():
  f=root/'arquivos'/Path(name).name
  if f.suffix=='.circ':assert z.read(name)==f.read_bytes()
  else:assert z.read(name).decode('utf-8').replace('\r\n','\n')==f.read_text(encoding='utf-8')
subprocess.run(['node',str(root/'extensions.test.cjs')],check=True)
subprocess.run(['node',str(root/'alu-steps.test.cjs')],check=True)
subprocess.run(['python','-X','utf8',str(root/'verificar-ula.py')],check=True)
print('OK: onze páginas, 65 laboratórios, busca, XML e ZIP; cinco operações exaustivas de oito bits, logs e referências independentes.')

