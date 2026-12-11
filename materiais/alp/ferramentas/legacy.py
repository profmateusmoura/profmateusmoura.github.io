"""Leitura da edição anterior, preservando explicações e os 418 arquivos Python."""
from html.parser import HTMLParser
from html import escape
from pathlib import Path
import re

class Node:
    def __init__(self,tag=None,attrs=(),parent=None):self.tag=tag;self.attrs=dict(attrs);self.children=[];self.parent=parent
    def text(self):return ''.join(c if isinstance(c,str) else c.text() for c in self.children)
    def find(self,predicate):
        if predicate(self):return self
        for c in self.children:
            if isinstance(c,Node):
                found=c.find(predicate)
                if found:return found
    def html(self):
        if self.tag is None:return ''.join(escape(c) if isinstance(c,str) else c.html() for c in self.children)
        if self.tag=='script' or any(k.startswith('data-practice') or k.startswith('data-lab') or k=='data-alp-lab' for k in self.attrs):return ''
        if 'alp-lab' in self.attrs.get('class','') or 'lab-feedback' in self.attrs.get('class',''):return ''
        attrs=''.join(' '+k+('="'+escape(v or '',quote=True)+'"' if v is not None else '') for k,v in self.attrs.items())
        start='<'+self.tag+attrs+'>'
        if self.tag in ['meta','link','img','input','br','hr','source','wbr']:return start
        return start+''.join(escape(c) if isinstance(c,str) else c.html() for c in self.children)+'</'+self.tag+'>'
class Tree(HTMLParser):
    def __init__(self):super().__init__(convert_charrefs=True);self.root=Node();self.current=self.root
    def handle_starttag(self,t,a):
        n=Node(t,a,self.current);self.current.children.append(n)
        if t not in ['meta','link','img','input','br','hr','source','wbr']:self.current=n
    def handle_endtag(self,t):
        n=self.current
        while n.parent:
            if n.tag==t:self.current=n.parent;break
            n=n.parent
    def handle_data(self,d):self.current.children.append(d)

def sections(path):
    tree=Tree();tree.feed(path.read_text(encoding='utf-8'))
    article=tree.root.find(lambda n:'article-content' in n.attrs.get('class','').split())
    assert article,path
    result=[];active=None
    for child in article.children:
        if isinstance(child,Node) and child.tag=='h2':
            text=child.text().replace('#','').strip();match=re.match(r'^(\d+)\.\s*(.*)',text)
            if match:
                active=dict(number=int(match[1]),title=match[2],old_id=child.attrs.get('id'),body=[]);result.append(active)
            else:active=None
        elif active:
            rendered=escape(child) if isinstance(child,str) else child.html()
            active['body'].append(rendered)
    for section in result:section['html']=''.join(section.pop('body'))
    return result

def copy_practice(original,output,chapters,legacy_map):
    source=original/'pratica';dest=output/'pratica';mapping={}
    for p in source.glob('*/**/*.py'):
        topic=p.relative_to(source).parts[0]
        if topic not in legacy_map:continue
        newtopic=chapters[legacy_map[topic]-1]['slug'];kind=p.parent.name
        target=dest/newtopic/kind/('10_'+topic+'__'+p.name)
        mapping[p.relative_to(source).as_posix()]=target.relative_to(dest).as_posix()
    for old,new in mapping.items():
        p=source/old;target=dest/new;target.parent.mkdir(parents=True,exist_ok=True)
        text=p.read_text(encoding='utf-8-sig')
        # Reescrever primeiro os caminhos completos. Os arquivos continuam independentes.
        for a,b in sorted(mapping.items(),key=lambda x:len(x[0]),reverse=True):text=text.replace(a,b)
        # Referências por nome no próprio assunto também precisam acompanhar a mudança.
        topic=old.split('/')[0]
        for a,b in mapping.items():
            if a.split('/')[0]==topic:
                # Não duplicar prefixos de caminhos já substituídos.
                text=re.sub(r'(?<![\w/])'+re.escape(Path(a).name)+r'(?![\w])',Path(b).name,text)
        target.write_text(text,encoding='utf-8')
    assert len([p for p in mapping if '/exemplos/' in p])==117
    assert len([p for p in mapping if '/exercicios/' in p])==301
    return mapping
