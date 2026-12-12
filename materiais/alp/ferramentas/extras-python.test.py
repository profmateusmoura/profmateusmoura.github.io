"""Compara os modelos novos com o Python real, incluindo falhas de sintaxe."""
from pathlib import Path
import subprocess,json,io,contextlib,ast
HERE=Path(__file__).parent
js='''const M=require('./extras-model.js');const out={memory:{code:M.memoryCode.join('\\n'),frames:M.memory()},simple:[0,3].map(q=>({code:M.simple(q).code.map(x=>x.text).join('\\n'),output:M.simple(q).frames.at(-1).out})),blocks:[3,12].flatMap(q=>['correct','logical','syntax'].map(mode=>{const d=M.blocks(q,mode);return {code:d.code.map(x=>x.text).join('\\n'),syntax:!!d.syntax,output:d.frames.at(-1).out};})),conversion:[['10','str','5','str'],['10','int','5','int'],['10.5','float','5','int'],['abc','int','5','int'],['10,50','float','5','float'],['10','str','5','int']].map(([a,ta,b,tb])=>{const x=M.convert(a,ta),y=M.convert(b,tb),z=M.addition(x,y);return {a,ta,b,tb,expected:x.ok?(y.ok?z:y):x};})};process.stdout.write(JSON.stringify(out));'''
data=json.loads(subprocess.check_output(['node','-e',js],cwd=HERE))
for group in ['simple','blocks']:
    for case in data[group]:
        output=io.StringIO()
        try:
            program=compile(case['code'],'<complemento>','exec')
        except IndentationError:
            assert case.get('syntax');continue
        assert not case.get('syntax')
        with contextlib.redirect_stdout(output):exec(program,{})
        assert output.getvalue().splitlines()==case['output'],case
namespace={};memory=data['memory'];output=io.StringIO()
for statement in ast.parse(memory['code']).body:
    with contextlib.redirect_stdout(output):exec(compile(ast.Module(body=[statement],type_ignores=[]),'<memoria>','exec'),namespace)
    frame=next(f for f in memory['frames'] if f['line']==statement.lineno-1)
    assert frame['vars']=={k:v for k,v in namespace.items() if k!='__builtins__'}
    assert frame['out']==output.getvalue().splitlines()
for c in data['conversion']:
    f={'str':str,'int':int,'float':float}
    try:
        value=f[c['ta']](c['a'])+f[c['tb']](c['b'])
    except (ValueError,TypeError) as err:assert c['expected']['error']==type(err).__name__
    else:assert c['expected']['ok'] and c['expected']['value']==value and c['expected']['type']==type(value).__name__
print('OK: memória linha a linha, decisões, versões com bug/IndentationError e conversões comparados com Python real.')
