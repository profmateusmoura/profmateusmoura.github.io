"""Símbolos de teclado e exibição específicos, preservando o layout das conexões."""
from pathlib import Path
import xml.etree.ElementTree as ET
import json,re,textwrap
S='http://www.w3.org/2000/svg';ET.register_namespace('',S)
def tag(n):return '{'+S+'}'+n
def custom(shape,x,y,w,h):
    if shape=='manual':d=f'M{x},{y+12} L{x+w},{y} L{x+w},{y+h} L{x},{y+h} Z';return ET.Element(tag('path'),{'d':d,'fill':'#dcecfb'})
    if shape=='display':
        d=f'M{x+14},{y} L{x+w-18},{y} Q{x+w+12},{y+h/2} {x+w-18},{y+h} L{x+14},{y+h} L{x},{y+h/2} Z'
        return ET.Element(tag('path'),{'d':d,'fill':'#e8e1fa'})
    if shape=='decision':return ET.Element(tag('polygon'),{'points':f'{x+w/2},{y} {x+w},{y+h/2} {x+w/2},{y+h} {x},{y+h/2}','fill':'#fff0cc'})
    return ET.Element(tag('rect'),{'x':str(x),'y':str(y),'width':str(w),'height':str(h),'rx':str(h/2 if shape=='terminal' else 4),'fill':'#dcefe4' if shape!='subprogram' else '#dcecfb'})
def apply(rootdir):
    data=json.loads((rootdir/'data.json').read_text(encoding='utf-8'))
    for g in data:
        path=rootdir/'assets/fluxos'/f'{g["id"]}.raw.svg';svg=ET.fromstring(path.read_text(encoding='utf-8'))
        svg.set('data-diagram','');svg.set('role','img');svg.set('aria-label',g['id']+' · '+g['title']);svg.set('class','alp-flowchart')
        for obj in svg.iter():
            if 'id' in obj.attrib:obj.set('id',g['id']+'_'+obj.get('id'))
        for group in svg.iter(tag('g')):
            cls=group.get('class','')
            title=group.find(tag('title'));name=title.text if title is not None else ''
            if cls=='node':
                n=g['nodes'][name];group.set('data-node',name);group.set('class','node flow-node '+n['shape'])
                primitive=next(c for c in group if c.tag in [tag('ellipse'),tag('polygon'),tag('rect')])
                if primitive.tag==tag('ellipse'):
                    w=2*float(primitive.get('rx'));h=2*float(primitive.get('ry'));x=float(primitive.get('cx'))-w/2;y=float(primitive.get('cy'))-h/2
                else:
                    pts=[tuple(map(float,p.split(','))) for p in primitive.get('points').split()];xs,ys=zip(*pts);x,y,w,h=min(xs),min(ys),max(xs)-min(xs),max(ys)-min(ys)
                group.remove(primitive);p=custom(n['shape'],x,y,w,h);p.set('stroke','#315c4e');p.set('stroke-width','2');group.insert(1,p)
                if n['shape']=='subprogram':
                    for xx in [x+10,x+w-10]:group.insert(2,ET.Element(tag('path'),{'d':f'M{xx},{y} V{y+h}','stroke':'#315c4e','stroke-width':'2','fill':'none'}))
                title.text=n['label']
            elif cls=='edge':
                a,b=name.split('->');group.set('data-from',a);group.set('data-to',b);group.set('class','edge flow-edge')
        for text in svg.iter(tag('text')):text.set('fill','#18382d')
        (rootdir/'assets/fluxos'/f'{g["id"]}.svg').write_text(ET.tostring(svg,encoding='unicode'),encoding='utf-8')
        path.unlink()
        for name,f in g['functions'].items():
            from engine import human
            sub=ET.Element(tag('svg'),{'width':'620','height':'360','viewBox':'0 0 620 360','role':'img','aria-label':'Subprograma '+name})
            ET.SubElement(sub,tag('rect'),{'width':'620','height':'360','rx':'16','fill':'#f7faf8'})
            for kind,y,h in [('terminal',25,55),('process',125,100),('terminal',275,55)]:
                p=custom(kind,50,y,520,h);p.set('stroke','#315c4e');p.set('stroke-width','2');sub.append(p)
            for y in [80,225]:
                ET.SubElement(sub,tag('path'),{'d':f'M310,{y} v40','stroke':'#315c4e','stroke-width':'2'})
                ET.SubElement(sub,tag('path'),{'d':f'M304,{y+34} L310,{y+44} L316,{y+34}','stroke':'#315c4e','stroke-width':'2','fill':'none'})
            labels=[(58,name+'('+', '.join(f['params'])+')'),(157,'resultado ← '+human(f['expr'])),(307,'Retornar resultado ao chamador')]
            for y,label in labels:
                for j,line in enumerate(textwrap.wrap(label,48)):
                    t=ET.SubElement(sub,tag('text'),{'x':'310','y':str(y+j*22),'text-anchor':'middle','font-family':'Arial','font-size':'17','fill':'#18382d'});t.text=line
            (rootdir/'assets/fluxos'/f'{g["id"]}_{name}.svg').write_text(ET.tostring(sub,encoding='unicode'),encoding='utf-8')
    # Legenda feita com os mesmos caminhos dos fluxos.
    svg=ET.Element(tag('svg'),{'width':'900','height':'420','viewBox':'0 0 900 420','role':'img','aria-label':'Legenda dos símbolos de fluxograma'})
    ET.SubElement(svg,tag('rect'),{'width':'900','height':'420','fill':'#f7faf8','rx':'16'})
    items=[('terminal','Início / Fim'),('manual','Entrada pelo teclado'),('display','Saída na tela'),('process','Processamento'),('decision','Decisão: Sim / Não'),('subprogram','Chamada de função')]
    for i,(kind,label) in enumerate(items):
        x=25+(i%3)*300;y=25+(i//3)*200;p=custom(kind,x,y,250,100);p.set('stroke','#315c4e');p.set('stroke-width','2');svg.append(p)
        if kind=='subprogram':
            for xx in [x+10,x+240]:ET.SubElement(svg,tag('path'),{'d':f'M{xx},{y} V{y+100}','stroke':'#315c4e','stroke-width':'2'})
        txt=ET.SubElement(svg,tag('text'),{'x':str(x+125),'y':str(y+155),'text-anchor':'middle','font-family':'Arial','font-size':'19','fill':'#18382d'});txt.text=label
    (rootdir/'assets/fluxos/legenda.svg').write_text(ET.tostring(svg,encoding='unicode'),encoding='utf-8')
if __name__=='__main__':apply(Path(__file__).parent/'generated')
