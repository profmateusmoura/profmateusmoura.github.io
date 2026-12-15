"""Banco offline do construtor; executar a partir de qualquer pasta."""
from pathlib import Path
import ast, json, re
ROOT=Path(__file__).resolve().parents[2]
bank=[]
for p in sorted((ROOT/'materiais/alp/pratica/fluxogramas/fichas').glob('F*.md')):
    source=p.read_text(encoding='utf-8')
    situation=re.search(r'## Situação\s*(.*?)(?=\n##|$)',source,re.S)[1].strip()
    domain=re.search(r'## Domínio\s*(.*?)(?=\n##|$)',source,re.S)[1].strip()
    bank.append({'id':'ALP-'+p.stem,'title':source.splitlines()[0].split(' - ',1)[1],'text':situation+'\n\nDomínio: '+domain})
for p in sorted((ROOT/'materiais/pse/pratica').glob('[0-9][0-9]/exercicios/*.py')):
    doc=ast.get_docstring(ast.parse(p.read_text(encoding='utf-8')))
    if doc:bank.append({'id':'PSE-'+p.parent.parent.name+'-'+p.stem.split('_')[0],'title':doc.splitlines()[0],'text':doc})
bank.append({'id':'livre','title':'Texto livre · criar seu enunciado','text':'Cole seu enunciado no campo Texto livre e clique em Aplicar enunciado. Depois selecione uma parte desta área para criar um bloco.'})
assert len({q['id']for q in bank})==len(bank),'IDs de questões repetidos'
target=ROOT/'materiais/shared/flow-question-bank.js'
target.write_text('window.FLOW_QUESTION_BANK='+json.dumps(bank,ensure_ascii=False).replace('</','<\\/')+';\n',encoding='utf-8',newline='\n')
print(f'{len(bank)-1} questões e uma opção de texto livre.')
