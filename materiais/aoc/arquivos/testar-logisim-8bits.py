"""Ensaio exaustivo de 8 bits no motor do Logisim-evolution 3.8.0 (JDK 17).

python testar-logisim-8bits.py --jar /caminho/logisim-evolution-3.8.0-all.jar --logs resultados
O JAR oficial não é redistribuído. --jobs controla quantos processos Java executam juntos.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
import argparse, csv, hashlib, json, os, re, subprocess, tempfile

ROOT = Path(__file__).resolve().parent
OPERATIONS = ('AND', 'OR', 'ADD', 'SUB', 'SLT')
JAR_SHA256 = '4c59be7dadc2329d0e3219ca05ce9c2c858641b206fcea4e3821bb79aef06c2c'
SUMMARY = re.compile(r'^EXHAUSTIVE_DONE,operation=(AND|OR|ADD|SUB|SLT),pairs=(\d+),vectors=(\d+),checks=(\d+),errors=(\d+),observations_sha256=([0-9a-f]{64}),seconds=(\d+)$', re.M)

def digest_reference(operation):
    """Independent Python reference for every observed word and flag, in A/B order."""
    digest = hashlib.sha256()
    inverse = operation in ('SUB', 'SLT')
    for a in range(256):
        signed_a = a if a < 128 else a-256
        for b in range(256):
            signed_b = b if b < 128 else b-256
            if operation == 'AND': result = a & b
            elif operation == 'OR': result = a | b
            elif operation == 'ADD': result = (a+b) % 256
            elif operation == 'SUB': result = (a-b) % 256
            else: result = int(signed_a < signed_b)
            wide = signed_a-signed_b if inverse else signed_a+signed_b
            carry = (a+(255-b)+1)//256 if inverse else (a+b)//256
            digest.update(bytes((a, b, result, carry, int(result == 0), int(not -128 <= wide <= 127), result & 1)))
    return digest.hexdigest()

def parse_log(text, operation, circuit_sha256):
    assert f'CIRCUIT_SHA256,{circuit_sha256}\n' in text, 'Hash do circuito ausente/divergente'
    assert f'JAR_SHA256,{JAR_SHA256}\n' in text, 'Hash do motor ausente/divergente'
    matches = list(SUMMARY.finditer(text))
    assert len(matches) == 1, 'Resumo ausente ou duplicado'
    match = matches[0]
    assert match[1] == operation
    assert tuple(map(int, match.group(2, 3, 4, 5))) == (65536, 65536, 327680, 0), match[0]
    progress = re.findall(rf'^PROGRESS,{operation},pairs=(\d+),errors=(\d+)$', text, re.M)
    assert progress == [(str(n), '0') for n in range(4096, 65537, 4096)], 'Cobertura parcial ou falhas nos lotes'
    expected_digest = digest_reference(operation)
    assert match[6] == expected_digest, 'Observações do motor divergem da referência independente'
    return {'operation': operation, 'pairs': 65536, 'vectors': 65536, 'checks': 327680, 'errors': 0,
            'observations_sha256': match[6], 'reference_sha256': expected_digest, 'seconds': int(match[7])}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--jar', type=Path, required=True)
    parser.add_argument('--java', default='java')
    parser.add_argument('--javac', default='javac')
    parser.add_argument('--logs', type=Path, required=True)
    parser.add_argument('--jobs', type=int, choices=range(1, 6), default=2)
    args = parser.parse_args()
    jar = args.jar.resolve()
    if hashlib.sha256(jar.read_bytes()).hexdigest() != JAR_SHA256:
        parser.error('É necessário o JAR oficial do Logisim-evolution 3.8.0 com SHA-256 documentado.')
    circuit = ROOT/'ULA-corrigida.circ'
    circuit_hash = hashlib.sha256(circuit.read_bytes()).hexdigest()
    harness_hash = hashlib.sha256((ROOT/'Exhaustive8.java').read_bytes()).hexdigest()
    args.logs.mkdir(parents=True, exist_ok=True)
    # Invalidate a previous success report before running a fresh suite.
    (args.logs/'ensaio-8bits.json').write_text(json.dumps({'complete': False}), encoding='utf-8')
    with tempfile.TemporaryDirectory(prefix='aoc-logisim-8-') as classes:
        subprocess.run([args.javac, '-encoding', 'UTF-8', '-cp', str(jar), '-d', classes,
                        str(ROOT/'NativeTest.java'), str(ROOT/'Exhaustive8.java')], check=True)
        def run_operation(operation):
            path = args.logs/f'logisim-8bits-{operation}.log'
            with path.open('w', encoding='utf-8') as log:
                log.write(f'CIRCUIT_SHA256,{circuit_hash}\nJAR_SHA256,{JAR_SHA256}\nHARNESS_SHA256,{harness_hash}\n')
                log.flush()
                result = subprocess.run([args.java, '-Djava.awt.headless=true', '-Xmx384m', '-cp',
                                         os.pathsep.join((str(jar), classes)), 'Exhaustive8', str(circuit), operation],
                                        stdout=log, stderr=subprocess.STDOUT, timeout=1800)
            text = path.read_text(encoding='utf-8')
            assert result.returncode == 0, text
            assert hashlib.sha256(circuit.read_bytes()).hexdigest() == circuit_hash, 'Circuito mudou durante o ensaio'
            return parse_log(text, operation, circuit_hash)
        results = {}
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            futures = {pool.submit(run_operation, operation): operation for operation in OPERATIONS}
            for future in as_completed(futures):
                entry = future.result()
                results[entry['operation']] = entry
                print(f"OK: {entry['operation']} — 65.536 pares, 327.680 asserções, nenhuma divergência.", flush=True)
    report = {'complete': True, 'engine': 'Logisim-evolution 3.8.0', 'java': '17', 'mode': 'native headless propagation',
              'circuit_sha256': circuit_hash, 'jar_sha256': JAR_SHA256, 'harness_sha256': harness_hash,
              'bits': 8, 'all_ordered_pairs': True, 'pairs_per_operation': 65536, 'total_vectors': 327680,
              'total_checks': 1638400, 'errors': 0, 'controls': {'invA': 0, 'upper_Less': 0},
              'results': [results[operation] for operation in OPERATIONS]}
    (args.logs/'ensaio-8bits.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    with (args.logs/'resultados-8bits-logisim.csv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(report['results'][0]))
        writer.writeheader(); writer.writerows(report['results'])
    print('OK: 327.680 vetores de 8 bits e 1.638.400 asserções; cobertura exaustiva nas cinco operações.')

if __name__ == '__main__':
    main()
