"""Executa exemplos finitos sem placa e sem esperar pausas reais."""
from pathlib import Path
import ast, builtins, contextlib, io, types, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
expected={
(1,'01_terminal.py'):'Entrada: peça presente\nRegra: indicar presença\nSaída: indicador aceso\n',
(3,'01_terminal.py'):'Bancada iniciada\nInserir peça\nRetirar peça\n',
(3,'02_terminal.py'):'Esta frase aparece no console\n',
(4,'01_terminal.py'):'Local: Bancada_01\nTempo: 1.5\n',
(4,'02_terminal.py'):'1\n2\n',
(5,'01_terminal.py'):'Início\nFim\n',
(5,'02_terminal.py'):'Inserir A\nInserir B\nRetirar conjunto\n',
(6,'01_terminal.py'):'True\n',
(6,'02_terminal.py'):'NORMAL\nTeste concluído\n',
(7,'01_terminal.py'):'Peça 1\nPeça 2\nPeça 3\nLote concluído\n',
(8,'01_terminal.py'):'1: início\n2: leitura simulada 39\n3: caminho normal\n4: fim\n'}
for(n,name),output in expected.items():
 source=(root/'pratica'/f'{n:02}'/'exemplos'/name).read_text(encoding='utf-8')
 tree=ast.parse(source)
 assert not any(isinstance(node,ast.While)and isinstance(node.test,ast.Constant)and node.test.value is True for node in ast.walk(tree))
 def importer(name,*args,**kwargs):
  if name=='time':return types.SimpleNamespace(sleep=lambda _:None)
  return builtins.__import__(name,*args,**kwargs)
 scope={'__builtins__':dict(vars(builtins),__import__=importer)}
 capture=io.StringIO()
 with contextlib.redirect_stdout(capture):exec(compile(tree,str(name),'exec'),scope)
 assert capture.getvalue()==output,(n,name,capture.getvalue())
print('OK: 11 exemplos finitos de fundamentos, saída exata; pausas substituídas, sem firmware.')
