"""Diagnóstico inicial comparativo no motor do Logisim-evolution 3.8.0 (Java 17).
A cobertura exaustiva de oito bits está em testar-logisim-8bits.py.

python testar-logisim.py --jar /caminho/logisim-evolution-3.8.0-all.jar
Use --java e --javac para informar executáveis fora do PATH.
O JAR deve ser obtido da distribuição oficial; não é incluído no pacote.
"""
from pathlib import Path
import argparse, hashlib, os, subprocess, tempfile
import xml.etree.ElementTree as E

ROOT = Path(__file__).resolve().parent
JAR_SHA256 = '4c59be7dadc2329d0e3219ca05ce9c2c858641b206fcea4e3821bb79aef06c2c'

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--jar', type=Path, required=True)
    p.add_argument('--java', default='java')
    p.add_argument('--javac', default='javac')
    p.add_argument('--somente-corrigida', action='store_true')
    p.add_argument('--logs', type=Path, help='Pasta opcional para guardar as saídas do motor')
    args = p.parse_args()
    jar = args.jar.resolve()
    if hashlib.sha256(jar.read_bytes()).hexdigest() != JAR_SHA256:
        p.error('Este ensaio foi preparado para o JAR oficial da versão 3.8.0; confira a versão e o SHA-256.')
    if args.logs:
        args.logs.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='aoc-logisim-') as tmp:
        subprocess.run([args.javac, '-encoding', 'UTF-8', '-cp', str(jar), '-d', tmp, str(ROOT/'NativeTest.java')], check=True)
        tests = [(ROOT/'ULA-corrigida.circ', 'corrected', 0)]
        if not args.somente_corrigida:
            tree = E.parse(ROOT/'ULA.circ')
            for circuit in tree.getroot().findall('circuit'):
                for comp in circuit.findall('comp'):
                    where = (circuit.get('name'), comp.get('loc'))
                    count = 3 if where[0]=='ULA' and where[1] in ['(670,610)', '(1010,280)', '(1010,370)', '(1010,450)', '(1010,530)'] else 4 if where in [('ULA','(1150,510)'), ('4bits','(1300,320)')] else None
                    if count:
                        E.SubElement(comp, 'a', name='inputs', val=str(count))
            intermediate = Path(tmp)/'ULA-portas.circ'
            tree.write(intermediate, encoding='utf-8', xml_declaration=True)
            tests[:0] = [(ROOT/'ULA.circ', 'original', 1), (intermediate, 'raw', 0)]
        for path, mode, expected_code in tests:
            name=path.name
            command = [args.java, '-Djava.awt.headless=true', '-Xmx384m', '-cp', os.pathsep.join([str(jar), tmp]), 'NativeTest', str(path), mode]
            result = subprocess.run(command, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=600)
            if args.logs:
                (args.logs/(Path(name).stem+'.log')).write_text(result.stderr+result.stdout, encoding='utf-8')
            lines = result.stdout.splitlines()
            print(name)
            for line in lines:
                if line.startswith(('CELL_DONE,', 'WORD_DONE,', 'SUMMARY,')):
                    print('  '+line)
            assert result.returncode == expected_code, result.stderr+result.stdout
            summary = next((s for s in lines if s.startswith('SUMMARY,')), '')
            assert 'vectors=10551,' in summary, result.stderr+result.stdout
            if mode == 'corrected':
                assert 'errors=0,signed_slt_mismatches=0,' in summary, summary
            elif mode == 'raw':
                assert 'errors=0,signed_slt_mismatches=484,' in summary, summary
            else:
                assert 'errors=0,' not in summary, 'O original deveria reproduzir os defeitos conhecidos.'
    print('OK: original reproduziu os defeitos e/ou versão corrigida passou, conforme os ensaios selecionados.')

if __name__ == '__main__':
    main()
