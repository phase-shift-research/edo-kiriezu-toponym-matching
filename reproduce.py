"""Run from a clean checkout with the input files already restored."""
import csv
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from inputs import check


def run(script, *args):
    command = [sys.executable, '-B', str(ROOT / script), *args]
    subprocess.run(command, cwd=ROOT, check=True)


if __name__ == '__main__':
    check()
    records = (ROOT / 'expected.sha256').read_text(encoding='ascii').splitlines()
    expected = {name: digest for digest, name in (s.split('  ') for s in records)}
    if set(expected) != {'results/queries.csv', 'results/summary.csv'}:
        raise ValueError('Invalid output list')
    for name, digest in expected.items():
        path = ROOT / name
        if path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError('Protecting changed file: ' + name)
    run('evaluate.py', '--pilot')
    run('evaluate.py')
    run('verify.py')
    for name, digest in expected.items():
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
            raise ValueError('Output mismatch: ' + name)
    with (ROOT / 'results/queries.csv').open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 1821 or len({r['group'] for r in rows}) != 824:
        raise ValueError('Unexpected evaluation size')
    print('PASS: 1,821 predictions, 824 groups, both CSV hashes match ED08')

