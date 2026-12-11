from pathlib import Path
import ast,json,subprocess,sys
root=Path(__file__).parent/'generated';mapping=json.loads((root/'assets/legacy-map.json').read_text(encoding='utf-8'));runner='''import runpy,sys,json
from unittest.mock import patch
with patch('builtins.input',side_effect=json.loads(sys.argv[2])):
    runpy.run_path(sys.argv[1],run_name='__main__')
'''
count=0
for new in mapping.values():
    if '/exemplos/' not in new:continue
    p=root/'pratica'/new;s=p.read_text(encoding='utf-8');answers=[];collect=False;expect=[]
    for line in s.splitlines():
        if line.startswith('# Execução guiada:') or line.startswith('# Entradas guiadas,'):collect=True;continue
        if collect:
            if line.startswith('#   '):answers.append(line[4:])
            else:collect=False
        if line.startswith('# Confira na saída: '):expect.append(ast.literal_eval(line.split(': ',1)[1]))
    r=subprocess.run([sys.executable,'-X','utf8','-c',runner,str(p),json.dumps(answers)],capture_output=True,text=True,encoding='utf-8',timeout=5)
    assert r.returncode==0,(p,r.stderr,answers)
    for fragment in expect:assert fragment in r.stdout,(p,fragment,r.stdout)
    count+=1
print('OK:',count,'exemplos preservados executados com entradas guiadas e saída verificada.')
