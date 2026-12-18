"""Restore only the 31 CODH files pinned for this study. No automatic retries."""
import argparse
import csv
import hashlib
from pathlib import Path
from urllib.request import urlopen
from time import sleep

ROOT = Path(__file__).resolve().parent

def manifest():
    with (ROOT / 'sources.csv').open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    names = {'data/owariya.csv', 'data/geo.csv'} | {
        f'data/{n}.json' for n in [*range(1, 29), 30]}
    if len(rows) != 31 or {r['path'] for r in rows} != names:
        raise ValueError('Unexpected input list')
    for r in rows:
        if not r['url'].startswith('https://codh.rois.ac.jp/edo-maps/'):
            raise ValueError('Unexpected source')
    return rows

def verify(blob, row):
    if hashlib.sha256(blob).hexdigest() != row['sha256']:
        raise ValueError('Source version mismatch: ' + row['path'])

def check():
    if not __debug__:
        raise RuntimeError('Run without -O')
    for r in manifest():
        verify((ROOT / r['path']).read_bytes(), r)

def restore(source, online):
    for r in manifest():
        path = ROOT / r['path']
        if path.exists():
            verify(path.read_bytes(), r)
            continue
        if online:
            sleep(1.2)
            with urlopen(r['url'], timeout=30) as response:
                blob = response.read()
        else:
            blob = (source / path.name).read_bytes()
        verify(blob, r)
        path.parent.mkdir(exist_ok=True)
        with path.open('xb') as f:
            f.write(blob)
    check()
    print('PASS: 31 input hashes')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--from-dir', type=Path)
    group.add_argument('--download', action='store_true')
    args = parser.parse_args()
    restore(args.from_dir, args.download)
