from pathlib import Path
import json,subprocess,sys,ast
HERE=Path(__file__).parent;root=HERE/'generated'
runner='''import runpy,sys,json
from unittest.mock import patch
values=json.loads(sys.argv[2])
with patch("builtins.input",side_effect=values):
    runpy.run_path(sys.argv[1],run_name="__main__")
'''
items=json.loads((root/'assets/exemplos-manifest.json').read_text(encoding='utf-8'))
for item in items:
    p=root/'pratica'/item['path'];r=subprocess.run([sys.executable,'-X','utf8','-c',runner,str(p),json.dumps(item['inputs'])],capture_output=True,text=True,encoding='utf-8',timeout=5)
    assert r.returncode==0,(p,r.stderr)
    assert r.stdout.strip()==item['expected'],(p,r.stdout,item['expected'])
for p in (root/'pratica').rglob('*.py'):ast.parse(p.read_text(encoding='utf-8'),str(p))
print(f'OK: {len(items)} exemplos novos, respostas guiadas e saídas conferidas; toda a prática com sintaxe válida.')
