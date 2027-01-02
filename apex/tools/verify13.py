"""Check a 13 A release directory or GitHub ZIP without extracting or executing it."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

def digest(file):
    with file as handle:
        h = hashlib.sha256()
        for block in iter(lambda: handle.read(1024 * 1024), b''):
            h.update(block)
        return h.hexdigest()

def verify(kind, path):
    manifest = Path(__file__).resolve().parents[1] / 'docs' / 'Downloads13.json'
    expected = json.loads(manifest.read_text(encoding='utf-8'))[kind]
    if path.is_dir():
        actual = {p.relative_to(path).as_posix(): digest(p.open('rb'))
                  for p in path.rglob('*') if p.is_file()
                  and p.relative_to(path).parts[0] not in ('.git', '.openai')}
    else:
        with zipfile.ZipFile(path) as archive:
            entries = [i for i in archive.infolist() if not i.is_dir()]
            names = [i.filename for i in entries]
            if len(set(names)) != len(entries):
                raise ValueError('Duplicate ZIP member')
            if not set(names).intersection(expected) and len({n.split('/')[0] for n in names}) == 1:
                names = [n.partition('/')[2] for n in names]
            actual = {n: digest(archive.open(i)) for n, i in zip(names, entries)}
    errors = [f'{k} {s}' for k in sorted(set(expected) | set(actual))
              if (s := 'unexpected' if k not in expected else 'missing' if k not in actual
                  else 'checksum mismatch' if expected[k] != actual[k] else '')]
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'13 A {kind} verified. {len(actual)} files match.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('kind', choices=['site', 'masters', 'offline'])
    parser.add_argument('path', type=Path)
    args = parser.parse_args()
    verify(args.kind, args.path)
