"""Conferência estrutural das duas versões; o ensaio nativo tem comando separado."""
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

# A versão corrigida conserva a interface e explicita todas as entradas utilizadas.
fixed=E.parse(ROOT/'arquivos/ULA-corrigida.circ').getroot()
cs={c.get('name'):c for c in fixed.findall('circuit')}
assert set(cs)==set(circuits)
for name,loc,n in [('ULA','(670,610)',3),('ULA','(1150,510)',4),('4bits','(1300,320)',4)]+[('ULA',f'(1010,{y})',3) for y in [280,370,450,530]]:
    comp=cs[name].find(f"comp[@loc='{loc}']")
    assert comp.find("a[@name='inputs']").get('val')==str(n),(name,loc)
for name,count,gx,gy,cin,cout,raw,less in [('4bits',4,1600,650,(370,730),(370,920),(420,920),(240,230)),('8bits',8,1850,750,(850,1530),(850,1720),(900,1720),(720,260))]:
    c=cs[name]
    assert len([x for x in c.findall('comp') if x.get('name')=='ULA'])==count
    assert len([x for x in c.findall('comp') if x.get('name')=='XOR Gate'])==2
    tunnels={point(x.get('loc')):x.find("a[@name='label']").get('val') for x in c.findall('comp') if x.get('name')=='Tunnel'}
    assert tunnels=={cin:'CinMSB',(cout[0],cout[1]+80):'CoutMSB',(raw[0],raw[1]+20):'SumMSB',(less[0]-140,less[1]):'SignedLess',(gx-140,gy-20):'CinMSB',(gx-140,gy+20):'CoutMSB',(gx+80,gy):'Overflow',(gx-140,gy+130):'SumMSB',(gx-140,gy+170):'Overflow',(gx+80,gy+150):'SignedLess'}
print('OK: XML do original e da versão corrigida; sete portas e túneis de Overflow/SignedLess em 4/8 bits. Ensaio nativo exaustivo separado: arquivos/testar-logisim-8bits.py.')
