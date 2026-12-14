"""Verificação offline: python -X utf8 materiais/pse/verificar.py.
Não executa laços de firmware, não abre rede e não grava a flash.
"""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import ast, json, math, re, zipfile

ROOT = Path(__file__).resolve().parent
class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(); self.ids=[]; self.links=[]; self.progress=[]; self.headings=0
        self.feed(source)
    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        if 'id' in attrs:self.ids.append(attrs['id'])
        for k in ('href','src'):
            if k in attrs:self.links.append(attrs[k])
        if 'data-visited' in attrs:self.progress.append(attrs['data-visited'])
        if tag=='h1':self.headings+=1

pages={p.resolve():Page(p.read_text(encoding='utf-8')) for p in ROOT.rglob('*.html')}
assert len(pages)==45
for p,page in pages.items():
    assert len(page.ids)==len(set(page.ids)),('ID repetido',p)
    assert page.headings==1,('Título principal',p,page.headings)
    assert set(page.progress)=={f'{n:02}'for n in range(1,39)},('Progresso',p)
    source=p.read_text(encoding='utf-8')
    assert 'mec_theme' not in source and 'data-course="pse"' in source
    for link in page.links:
        u=urlsplit(link)
        if u.scheme or u.netloc:continue
        target=(p.parent/unquote(u.path)).resolve() if u.path else p
        assert target.exists(),('Link ausente',p,link)
        if u.fragment and target in pages:assert unquote(u.fragment) in pages[target].ids,(p,link)
    assert source.index('assets/search-index.js')<source.index('shared/site.js')

manifest=json.loads((ROOT/'pratica/manifesto.json').read_text(encoding='utf-8'))
assert [a['aula']for a in manifest]==list(range(1,39))
python_files=list((ROOT/'pratica').rglob('*.py'))
for p in python_files:ast.parse(p.read_text(encoding='utf-8'),filename=str(p))
circuits=[]
for p in (ROOT/'pratica').rglob('*.json'):
    d=json.loads(p.read_text(encoding='utf-8'))
    if not isinstance(d,dict) or 'parts' not in d:continue
    circuits.append(p);ids=[part['id']for part in d['parts']]
    assert len(ids)==len(set(ids)),p
    for wire in d['connections']:
        assert wire[0].split(':')[0] in ids and wire[1].split(':')[0] in ids,(p,wire)
assert len(circuits)==78
assert len(list((ROOT/'pratica/projetos').rglob('diagram.json')))==18
for part in range(1,4):
    source=(ROOT/f'parte-{part}.html').read_text(encoding='utf-8')
    from html import unescape
    diagrams=[json.loads(unescape(c)) for c in re.findall(r'<pre[^>]*><code>(.*?)</code></pre>',source,re.S)]
    assert len(diagrams)==6
    for team,diagram in enumerate(diagrams,1):
        stored=json.loads((ROOT/f'pratica/projetos/parte-{part}/equipe-{team}/diagram.json').read_text(encoding='utf-8'))
        assert diagram==stored,('Kit divergente',part,team)
    assert 'copy-btn' not in source and source.count('class="copy-code"')==6
for n in range(1,39):
    p=ROOT/'pratica'/f'{n:02}'/'exercicios'/('01_exercicio.py' if n<=8 else 'exercicio.py')
    assert 'OBJETIVO E ENUNCIADO' in p.read_text(encoding='utf-8')
    page=(ROOT/'aulas'/f'{n:02}.html').read_text(encoding='utf-8')
    codes=re.findall(r'<pre[^>]*><code>(.*?)</code></pre>',page,re.S)
    from html import unescape
    codes=[unescape(c).strip()for c in codes]
    for b in manifest[n-1]['blocos']:
        files=list((ROOT/'pratica'/f'{n:02}').rglob(b['file']));assert len(files)==1,(n,b['file'],files)
        text=files[0].read_text(encoding='utf-8')
        if b['kind']=='python':text='\n'.join(text.splitlines()[4:])
        assert text.strip() in codes,('Página e arquivo divergem',n,b['file'])

zips=list((ROOT/'downloads').glob('*.zip'));assert len(zips)==42
for file in zips:
    with zipfile.ZipFile(file)as z:
        assert z.testzip() is None
        for name in z.namelist():
            relative=Path(name).relative_to('pse')
            archived=z.read(name).decode('utf-8').replace('\r\n','\n')
            current=(ROOT/'pratica'/relative).read_text(encoding='utf-8')
            assert archived==current,('ZIP defasado',file,name)
        if file.name=='pse-completo.zip':
            assert len(z.namelist())==len([p for p in (ROOT/'pratica').rglob('*')if p.is_file()])

search=json.loads((ROOT/'assets/search-index.js').read_text(encoding='utf-8').split('=',1)[1].rstrip(';\n'))
for item in search:
    file,anchor=item['url'].split('#');assert anchor in pages[(ROOT/file).resolve()].ids

def bloco(n,role='gabarito'):
    return next((ROOT/'pratica'/f'{n+8:02}').rglob('*_'+role+'.py')).read_text(encoding='utf-8')
def functions(code, env):
    nodes=[node for node in ast.parse(code).body if isinstance(node,ast.FunctionDef)]
    exec(compile(ast.Module(body=nodes,type_ignores=[]),'<funcoes isoladas>','exec'),env)
    return env

# Domínio, unidades e referências: testes que detectam erros de conversão.
e=functions(bloco(12),{})
v=e['recuperar_vin'](1.9173913043478261,22000,3300)
assert math.isclose(v,14.7,rel_tol=1e-10)
e=functions(bloco(16,'terminal'),{'math':math,'BETA':3950,'R0':10000.,'T0':298.15})
assert math.isclose(e['resistencia_para_celsius'](10000),25,abs_tol=1e-9)
assert math.isclose(e['erro_percentual'](1,0),100/273.15,rel_tol=1e-10)
assert math.isclose(e['erro_percentual'](25.6,25),.6/298.15*100,rel_tol=1e-10)
try:e['erro_percentual'](1,-273.15)
except ValueError:pass
else:raise AssertionError('Zero absoluto não rejeitado')

# Persistência: sintaxe JSON correta também pode conter configuração inválida.
e=functions(bloco(27),{'json':json})
validate=e['validar_config']
assert validate({'limiar':75,'logs':[10,30]})['limiar']==75
for invalid in [[],{'limiar':75}, {'limiar':True,'logs':[]},{'limiar':101,'logs':[]},{'limiar':float('nan'),'logs':[]},{'limiar':75,'logs':[1]*6}]:
    try:validate(invalid)
    except ValueError:pass
    else:raise AssertionError(('Configuração inválida aceita',invalid))

# Mensagem inválida deve ser rejeitada integralmente, sem acionar o LED.
class Led:
    def __init__(self):self.state=0;self.writes=0
    def value(self,v=None):
        if v is not None:self.state=v;self.writes+=1
        return self.state
led=Led(); e=functions(bloco(29),{'json':json,'setpoint':35.,'atuador':led,'TOPICO_SUB':b'teste/cmd'})
e['callback_mqtt'](b'teste/cmd',b'{"sp":42.5,"atuador":1}')
assert e['setpoint']==42.5 and led.state==1
before=led.writes
for invalid in [b'[]',b'null',b'{}',b'{"sp":999,"atuador":0}',b'{"sp":true}',b'{"atuador":"false"}',b'{"sp":NaN}',b'quebrado']:
    e['callback_mqtt'](b'teste/cmd',invalid)
    assert led.state==1 and led.writes==before and e['setpoint']==42.5,invalid
e['callback_mqtt'](b'outro/cmd',b'{"atuador":0}')
assert led.state==1

# HTTP: fragmentação, limites, UTF-8 e GET sem efeitos de escrita.
class Connection:
    def __init__(self, chunks=()):self.chunks=list(chunks);self.sent=b''
    def settimeout(self,seconds):assert 0<seconds<=.2
    def recv(self,n):
        if not self.chunks:return b''
        chunk=self.chunks.pop(0);self.chunks.insert(0,chunk[n:]) if len(chunk)>n else None
        return chunk[:n]
    def sendall(self,data):self.sent+=data
class Clock:
    ticks=0
    def ticks_ms(self):self.ticks+=10;return self.ticks
    def ticks_diff(self,a,b):return a-b
e=functions(bloco(28),{'json':json,'atuador':Led(),'time':Clock()})
c=Connection();e['responder'](c,'200 OK','text/plain','ação')
header,body=c.sent.split(b'\r\n\r\n');assert b'Content-Length: 6' in header and body=='ação'.encode()
c=Connection([b'GET /api/',b'status HTTP/1.1\r\nHost: esp',b'32\r\n\r\n'])
assert e['ler_requisicao'](c)==('GET','/api/status')
for chunks in [[b'GET /'],[b'x'*2048],[b'GET / HTTP/9.9\r\n\r\n'],[b'a']*30]:
    try:e['ler_requisicao'](Connection(chunks))
    except ValueError:pass
    else:raise AssertionError(('Requisição inválida aceita',chunks[:1]))
c=Connection();e['atender'](c,'GET','/atuador/on',25,'127.0.0.1')
assert b'405 Method Not Allowed' in c.sent and e['atuador'].state==0
c=Connection();e['atender'](c,'POST','/atuador/on',25,'127.0.0.1')
assert e['atuador'].state==1 and b'200 OK' in c.sent
c=Connection();e['atender'](c,'GET','/inexistente',25,'127.0.0.1')
assert b'404 Not Found' in c.sent

# Reversão: verificar estados transitórios após CADA escrita, não só estado final.
class Output:
    group=[]
    def __init__(self,v=0):self.v=v;self.group.append(self)
    def value(self,v=None):
        if v is not None:
            self.v=v
            assert sum(x.v for x in self.group)<=1,'Dois sentidos ativos durante troca'
        return self.v
loop=next(x for x in ast.parse(bloco(10,'demonstracao')).body if isinstance(x,ast.While))
for old,direction in [(0,'recua'),(1,'avanca')]:
    Output.group=[]; a=Output(old);r=Output(1-old)
    env={'rele_avanca':a,'rele_recua':r,'led_alarme':Led(),'btn_avanca':Led(),'btn_recua':Led(),'sw_emerg':Led(),'time':type('T',(),{'sleep':lambda *_:None})()}
    env['sw_emerg'].state=1;env['btn_avanca'].state=0 if direction=='avanca' else 1;env['btn_recua'].state=0 if direction=='recua' else 1
    exec(compile(ast.Module(body=loop.body,type_ignores=[]),'<um ciclo>','exec'),env)
    assert (a.v,r.v)==((1,0) if direction=='avanca' else (0,1))

print(f'OK: {len(pages)} páginas; 38 aulas/menus; {len(search)} entradas de busca; {len(python_files)} Python; {len(circuits)} circuitos; 42 ZIPs sincronizados; conversões, configuração, HTTP, MQTT e reversão.')
print('Limite: sem execução em ESP32, ensaio elétrico ou sessão Wokwi.')
