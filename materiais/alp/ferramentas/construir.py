"""Reconstrói em generated/, sem sobrescrever páginas publicadas."""
from pathlib import Path
import argparse,zipfile,subprocess,sys
HERE=Path(__file__).parent.resolve()
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--viz',default='@viz-js/viz',help='Pacote Node ou caminho absoluto para @viz-js/viz')
p.add_argument('--python-pdf',default=sys.executable,help='Python com reportlab instalado')
p.add_argument('--portal-root',type=Path,default=HERE.parents[2])
args=p.parse_args()
with zipfile.ZipFile(HERE/'fontes_legadas.zip') as z:
    for name in z.namelist():
        target=(HERE/name).resolve()
        if not target.is_relative_to(HERE/'original'):raise ValueError('Caminho inválido no arquivo de fontes')
    z.extractall(HERE)
def run(*cmd):subprocess.run(list(map(str,cmd)),cwd=HERE,check=True)
run(sys.executable,'prepare.py')
run('node','render.cjs',HERE/'generated/assets/fluxos',args.viz)
run(sys.executable,'shapes.py')
run(sys.executable,'build.py')
run(args.python_pdf,'paper.py')
run(sys.executable,'finish.py')
run(sys.executable,'verify_examples.py')
run(sys.executable,'verify_legacy.py')
run('node','flow-model.test.cjs')
run('node','flow-ui.test.cjs')
run(sys.executable,'audit.py',args.portal_root)
print('Reconstrução e verificações concluídas em',HERE/'generated')
