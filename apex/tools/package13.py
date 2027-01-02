"""Build reproducible ZIPs from the approved 13 A build. No external fetches."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

APEX=Path(__file__).resolve().parents[1]
NAME='Apex-Run-13A'
README="""APEX RUN 13 A    /    ZANDVOORT

1. Right-click the ZIP and choose Extract All. Open the extracted folder.
2. Keep vehicles.js beside play.html. Double-click play.html to launch the game
   in a current version of Microsoft Edge or Google Chrome.
3. Choose a car with the left and right arrows. Press Enter to race or
   Space to start with Auto driving.

Use WASD or the arrows to drive. Press Q for reverse, E for the handbrake
and Shift for boost. Space toggles Auto. C changes the camera. Hold V to look
back. Use F to recover or Esc to pause. O opens settings and M toggles sound.

All 17 driving models, the circuit, lighting and sound work locally.
No installation, internet connection or local server is required. The files
in this folder have no expiry. If the game opens without any cars, check
that you extracted both files and kept the file names unchanged.

To view the optional full-detail models in the garage, extract the 4K ZIP
separately. In the garage select Load 4K and select the files from Masters.
These models are for inspection. You can race without them.
"""
MASTERS="""APEX RUN 13 A    /    OPTIONAL 4K MODELS

First extract the Offline ZIP and open play.html. Choose Load 4K in the
garage. In the Masters folder select all 17 GLB files at once. Each car
can then use its full-detail model for inspection. After you close the
page the browser will ask you to select the files again next time.

8   Porsche 944 Turbo S       9   Porsche 911 Turbo S
10  Aston Martin DB5         11   Aston Martin V8 Vantage (1977)
12  V8 Vantage (2005)        13   Aston Martin Vantage (2026)
14  BMW 730d xDrive          15   Volvo V70 R AWD
16  Holden Commodore SS V Redline

The other eight files use the names of the cars.
"""
def file_bytes(value):
    return value.read_bytes() if isinstance(value,Path) else value.replace('\n','\r\n').encode()

def pack(out,kind,items):
    assert all(not name.startswith('/') and '..' not in Path(name).parts for name in items)
    archive=out/f'{NAME}-{kind}.zip'
    temp=archive.with_suffix('.part')
    with ZipFile(temp,'w') as z:
        for name,value in sorted(items.items()):
            info=ZipInfo(name,(2027,1,2,0,0,0))
            info.create_system=3
            info.external_attr=0o100644 << 16
            z.writestr(info,file_bytes(value),compress_type=ZIP_DEFLATED,compresslevel=2)
    with ZipFile(temp) as z:
        assert sorted(z.namelist())==sorted(items)
        for name,v in items.items():
            assert z.read(name)==file_bytes(v),name
    temp.replace(archive)
    checksum=sha256(archive.read_bytes()).hexdigest()
    print(archive.name,len(items),archive.stat().st_size,checksum,flush=True)

def ship(build,dest,hosted,targets):
    dest.mkdir(exist_ok=True,parents=True)
    if 'offline' in targets:
        assert 'Apex Run 13 A' in (build/'play.html').read_text()
        assert (build/'vehicles.js').read_bytes().count(b'.glb"')==17
        files={'play.html':build/'play.html','vehicles.js':build/'vehicles.js','Read me.txt':README}
        folder=dest/NAME
        folder.mkdir(exist_ok=True)
        for name,item in files.items():
            file=folder/name
            file.write_bytes(file_bytes(item))
            assert file.read_bytes()==file_bytes(item)
        pack(dest,'Offline',{NAME+'/'+k:v for k,v in files.items()})
    if 'site' in targets:
        assert 'Apex Run 13 A' in (hosted/'index.html').read_text()
        assert len(json.loads((hosted/'masters/catalogue.json').read_text()))==17
        files={p.relative_to(hosted).as_posix():p for p in hosted.rglob('*') if p.is_file()}
        assert all(not file.is_symlink() for file in files.values())
        assert all(p.split('/')[0] in ('index.html','game.js','launch.js','assets','masters',
                    'licences.txt','decode-worker.js','transport.wasm.gz.bin') for p in files)
        pack(dest,'Site',files)
    if 'masters' in targets:
        models={'Masters/'+p.name:p for folder in ('road','cars')
                for p in (APEX/folder/'output').glob('*.glb')}
        assert len(models)==17
        pack(dest,'4K',{'Masters/Read me.txt':MASTERS,**models})

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('build',type=Path)
    p.add_argument('dest',type=Path)
    p.add_argument('--site',type=Path)
    p.add_argument('--only',nargs='+',choices=['offline','site','masters'],default=['offline','site','masters'])
    a=p.parse_args()
    ship(a.build,a.dest,a.site or a.build/'dist',a.only)
