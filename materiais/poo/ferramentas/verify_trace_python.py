"""Compara as saídas da demonstração com execução real do Python exibido."""
from pathlib import Path
import json,subprocess,sys
repo=Path(__file__).resolve().parents[3]
js='''const m=require(process.argv[1]);let all=[];for(const n of [2,3])for(const [mode]of m.config[n].modes)for(const [saldo,q,outro]of [[0,1,9],[8,3,2],[3,3,0]]){const r=m.simulate(n,{mode,saldo,q,outro});all.push({n,mode,program:r.program.join('\\n'),expected:r.frames.at(-1).scene.stdout.join('\\n')});}process.stdout.write(JSON.stringify(all));'''
data=json.loads(subprocess.check_output(['node','-e',js,str(repo/'materiais/poo/assets/poo-labs-model.js')],text=True,encoding='utf-8'))
for sample in data:
    p=subprocess.run([sys.executable,'-I','-c',sample['program']],capture_output=True,text=True,encoding='utf-8',timeout=10)
    assert p.returncode==0,(sample,p.stderr)
    assert p.stdout.strip()==sample['expected'],sample
print(f'OK: {len(data)} programas exibidos executados em Python isolado; saída real igual à demonstração.')
