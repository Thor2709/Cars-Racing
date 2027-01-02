"""Pack the offline finder. Optional folder contains 01.jpg, 02.png, etc."""
import argparse
import base64
import json
from pathlib import Path


def build(folder=None):
    here = Path(__file__).resolve().parent
    data = json.loads((here/'credits.json').read_text())
    photos = {}
    if folder is not None:
        for file in sorted(folder.iterdir()):
            key = file.stem[:2]
            typ = {'.jpg':'jpeg', '.jpeg':'jpeg', '.webp':'webp', '.png':'png', '.avif':'avif'}.get(file.suffix.lower())
            if not typ or key not in {row[0] for row in data}:
                continue
            if key in photos:
                raise ValueError('Duplicate photo '+key)
            photos[key] = 'data:image/'+typ+';base64,'+base64.b64encode(file.read_bytes()).decode()
    template = (here/'finder.html').read_text()
    for placeholder, info in [('[]',data),('{}',photos)]:
        src = 'type="application/json">'+placeholder+'</script>'
        assert template.count(src)==1
        template = template.replace(src, src.replace(placeholder,json.dumps(info).replace('<',r'\u003c')))
    return template


if __name__ == '__main__':
    args = argparse.ArgumentParser()
    args.add_argument('html',type=Path)
    args.add_argument('folder',type=Path,nargs='?')
    opts = args.parse_args()
    opts.html.write_text(build(opts.folder))
