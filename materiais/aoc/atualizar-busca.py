"""Regenera o índice offline a partir dos títulos/seções dos capítulos."""
from pathlib import Path
from html import unescape
import re,json
root=Path(__file__).resolve().parent
def plain(s):return re.sub(r'\s+',' ',unescape(re.sub(r'<[^>]*>',' ',s))).strip()
entries=[]
for p in sorted((root/'modulos').glob('modulo-*.html')):
    text=p.read_text(encoding='utf-8');n=int(p.stem[-2:])
    content=re.search(r'<div class="article-content aoc-content">(.*?)</article>',text,re.S)[1]
    headings=list(re.finditer(r'<h2[^>]*id="([^"]+)"[^>]*>(.*?)</h2>',content,re.S))
    for i,m in enumerate(headings):
        section=content[m.start():headings[i+1].start()if i+1<len(headings)else len(content)]
        entries.append({'num':f'{n:02}','title':plain(m[2]),'url':'modulos/'+p.name+'#'+m[1],'text':plain(section)[:14000]})
(root/'js/search-index.js').write_text('window.COURSE_SEARCH_INDEX='+json.dumps(entries,ensure_ascii=False)+';\n',encoding='utf-8',newline='\n')
p=root/'manifesto-complementos.json';manifest=json.loads(p.read_text(encoding='utf-8'));manifest['search_entries']=len(entries);p.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(f'{len(entries)} seções indexadas para busca offline.')
