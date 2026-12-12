"""Verifica PED sem dependências Python externas. Execute: python -X utf8 materiais/ped/ferramentas/validar_ped.py."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import ast, collections, contextlib, hashlib, io, json, random, re, runpy, subprocess, zipfile
PED = Path(__file__).resolve().parents[1]
REPO = PED.parents[1]
issues = []
class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(); self.ids = []; self.links = []; self.feed(source)
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if 'id' in d: self.ids.append(d['id'])
        for key in ('href', 'src'):
            if key in d: self.links.append(d[key])
pages = {p.resolve(): Page(p.read_text(encoding='utf-8')) for p in PED.rglob('*.html')}
for p, page in pages.items():
    assert len(page.ids) == len(set(page.ids)), ('IDs repetidos', p)
    for link in page.links:
        u = urlsplit(link)
        if u.scheme or u.netloc or not u.path and not u.fragment: continue
        q = (p.parent / unquote(u.path)).resolve() if u.path else p
        assert q.exists(), ('Link local inexistente', p, link)
        if u.fragment and q in pages: assert u.fragment in pages[q].ids, ('Âncora inexistente', p, link)
chapters = sorted((PED / 'cadernos').glob('*.html'))
assert len(chapters) == 10
for p in chapters + [PED / 'index.html']:
    text = p.read_text(encoding='utf-8')
    assert 'data-progress-key="ped_v1_progresso"' in text
    assert len(re.findall(r'data-visited="', text)) == 10
    assert text.index('assets/search-index.js') < text.index('shared/site.js')
search = json.loads((PED / 'assets/search-index.json').read_text(encoding='utf-8'))
for entry in search:
    path, anchor = entry['url'].split('#')
    assert anchor in pages[(PED / path).resolve()].ids
embedded = (PED / 'assets/search-index.js').read_text(encoding='utf-8')
assert json.loads(embedded.split(' = ', 1)[1].rstrip(';\n')) == search
sha = lambda s: hashlib.sha256(s.encode('utf-8')).hexdigest()
manifest = json.loads((PED / 'ferramentas/acervo-preservado.json').read_text(encoding='utf-8'))
blocks = collections.Counter(sha(x) for p in chapters for x in re.findall(r'<pre\b.*?</pre>', p.read_text(encoding='utf-8'), re.S))
assert not collections.Counter(manifest['code_blocks']) - blocks, 'Código anterior perdido'
for name, digest in manifest['practice'].items():
    assert sha((PED / 'pratica' / name).read_text(encoding='utf-8-sig')) == digest, name
for p in (PED / 'pratica').rglob('*.py'): ast.parse(p.read_text(encoding='utf-8-sig'))
examples = list((PED / 'pratica').glob('*/exemplos/*.py'))
exercises = list((PED / 'pratica').glob('*/exercicios/*.py'))
assert len(examples) == 91 and len(exercises) == 188
for p in examples:
    result = subprocess.run(['python', '-X', 'utf8', str(p)], capture_output=True, text=True, encoding='utf-8', timeout=10)
    assert result.returncode == 0, (p, result.stderr)
with zipfile.ZipFile(PED / 'arquivos/PED_Lojas_Blue.zip') as z:
    expected = set()
    for p in (PED / 'pratica').rglob('*'):
        if p.is_file() and '__pycache__' not in p.parts:
            name = 'PED/' + p.relative_to(PED / 'pratica').as_posix(); expected.add(name)
            assert z.read(name) == p.read_bytes(), name
    assert set(z.namelist()) == expected
m = runpy.run_path(str(PED / 'pratica/11_arvores/exemplos/95_abb_avl.py'))
node_checks = 0
def valid(n, lo=-1, hi=1001):
    global node_checks
    if n is None: return 0
    assert lo < n['valor'] < hi
    l = valid(n['esquerda'], lo, n['valor']); r = valid(n['direita'], n['valor'], hi)
    assert n['altura'] == 1 + max(l, r) and abs(l-r) <= 1
    node_checks += 1
    return 1 + max(l, r)
rng = random.Random(731)
for trial in range(100):
    values = rng.sample(range(1000), 30); root = None; present = set()
    for v in values:
        root = m['inserir'](root, v); present.add(v); valid(root); assert m['percorrer'](root) == sorted(present)
    rng.shuffle(values)
    for v in values:
        root = m['remover'](root, v); present.remove(v); valid(root); assert m['percorrer'](root) == sorted(present)
subprocess.run(['node', str(PED / 'ferramentas/structures-model.test.cjs')], check=True)
for p in (PED / 'assets').glob('*.js'): subprocess.run(['node', '--check', str(p)], check=True, capture_output=True)
alp = (REPO / 'materiais/alp/cadernos/13_funcoes_e_subprogramas.html').read_text(encoding='utf-8')
assert 'M400,250 H480 V100 H560' not in alp and 'M560,360 H480 V310 H235 V345' not in alp
assert 'Fluxograma independente da função: parâmetros e retorno' in alp
print(json.dumps({'cadernos': 10, 'html': len(pages), 'busca_secoes': len(search), 'blocos_preservados': len(manifest['code_blocks']), 'exemplos_executados': len(examples), 'exercicios': len(exercises), 'verificacoes_nos_avl_python': node_checks, 'links_ids_zip_js_alp': 'OK'}, ensure_ascii=False, indent=2))

