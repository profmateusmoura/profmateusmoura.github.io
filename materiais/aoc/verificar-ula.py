"""Inspeção estrutural do XML; não substitui execução no Logisim."""
from pathlib import Path
import xml.etree.ElementTree as E
ROOT=Path(__file__).resolve().parent
r=E.parse(ROOT/'arquivos/ULA.circ').getroot()
assert r.get('source')=='2.7.1'
circuits={c.get('name'):c for c in r.findall('circuit')}
assert set(circuits)=={'ULA','4bits','Uso4Bits','8bits'}
def point(s):return tuple(map(int,s.strip('()').split(',')))
for name,count in [('4bits',4),('8bits',8)]:
    c=circuits[name];wires=[(point(w.get('from')),point(w.get('to')))for w in c.findall('wire')]
    pts=set(p for w in wires for p in w);parent={p:p for p in pts}
    def find(p):
        if parent[p]!=p:parent[p]=find(parent[p])
        return parent[p]
    for a,b in wires:
        assert a[0]==b[0]or a[1]==b[1],('Fio não ortogonal',name,a,b)
        for p in pts:
            if (a[0]==b[0]==p[0]and min(a[1],b[1])<=p[1]<=max(a[1],b[1]))or(a[1]==b[1]==p[1]and min(a[0],b[0])<=p[0]<=max(a[0],b[0])):parent[find(p)]=find(a)
    def connected(a,b):return a in pts and b in pts and find(a)==find(b)
    cells=sorted([point(x.get('loc'))for x in c.findall('comp')if x.get('name')=='ULA'],key=lambda p:p[1]);assert len(cells)==count
    x,y=cells[0];lastx,lasty=cells[-1]
    assert connected((x+70,y),(x+140,y)),(name,'¬B→Cin0')
    for a,b in zip(cells,cells[1:]):assert connected((a[0]+140,a[1]+190),(b[0]+140,b[1])),(name,'Cout→Cin')
    assert connected((lastx+190,lasty+190),(x+10,y+130)),(name,'ADD_MSB→Less0')
print('OK: hierarquia e conectividade XML de ¬B/Cin0, carry entre células e ADD_MSB/Less0 em 4 e 8 bits. Sem execução Logisim.')
