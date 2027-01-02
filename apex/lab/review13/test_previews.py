"""Run explicitly with Python from apex and a Playwright environment."""
from io import BytesIO
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import zipfile

from PIL import Image


def check():
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)
        folder=root/'folder'
        (folder/'één').mkdir(parents=True)
        img=Image.new('RGB',(900,480),'red')
        tag=Image.Exif()
        tag[274]=6
        tag[34665]={37386:55,41989:82}
        img.save(folder/'één'/'1.jpg',exif=tag)
        buf=(folder/'één'/'1.jpg').read_bytes()
        (folder/'2.jpg').write_bytes(buf)
        img.resize((340,200)).save(folder/'3.png')
        (folder/'4.jpeg').write_bytes(b'invalid')
        (folder/'5.txt').write_text('ignored')
        before=zipfile.ZIP64_LIMIT
        for dest,cap in [('photos.zip',before),('photos64.zip',110)]:
            zipfile.ZIP64_LIMIT=cap
            with zipfile.ZipFile(root/dest,'w') as z:
                for p in reversed(sorted(folder.rglob('*.*'))):
                    z.write(p,str(p.relative_to(folder)),compress_type=zipfile.ZIP_DEFLATED if p.suffix=='.jpg' else 0)
                z.writestr('../notsafe/./bad.jpg',b'bad')
        zipfile.ZIP64_LIMIT=before
        subprocess.run(['node',Path(__file__).with_name('check_previews.cjs'),root],check=True)
        for p in root.glob('*-out.zip'):
            with zipfile.ZipFile(p) as z:
                assert z.testzip() is None
                assert len(z.namelist())==3
                r=json.loads(z.read('photos.json'))['records']
                assert any('één/1.jpg' in x['source'] for x in r)
                assert not any('..' in x['source'] for x in r)
                assert sum('duplicateOf' in x for x in r)==1
                assert sum('error' in x for x in r)==(1 if 'folder' in p.name else 2)
                x=next(x for x in r if x.get('sha256')==hashlib.sha256(buf).hexdigest() and 'preview' in x)
                assert x['lens']['equivalent35mm']==82 and x['lens']['orientation']==6
                assert x['orientedSize']==[480,900] and x['size']==[256,480]
                cached=Image.open(BytesIO(z.read(x['preview'])))
                assert not cached.getexif()
                assert list(cached.size)==x['size']


if __name__=='__main__':check()
