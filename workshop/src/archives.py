from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from PIL import Image
from io import BytesIO
import json
def archive(path):
 return ZipFile('../'+path,'w',compression=ZIP_DEFLATED,compresslevel=4)
def docs(f):
 f.write('NOTES.md','Read me.md')
 f.write('../grid8/models/credits.json','Model credits.json')
 f.write('../Outline-study.png','Outline-study.png')
 for path in ['maps.csv','dimensions.csv']:f.write(path)
with archive("Cars-4K.zip") as f:
 docs(f)
 for p in sorted(Path('models').glob('*.glb')): f.write(p,'Masters/'+p.name)
print("masters",flush=True)
with archive('Apex-Run-source.zip') as f:
 docs(f)
 for p in Path('../revised').rglob('*'):
  if p.is_file() and p.name!='play.html' and '__pycache__' not in str(p) and 'node_modules' not in str(p):
   f.write(p,str(p)[3:])
 for p in Path('../grid8/models').iterdir():f.write(p,str(p)[3:])
 for p in Path('src').glob('*'):
  if p.is_file() and p.name not in ['archives.py','section.py','retune.py']:f.write(p,'workshop/'+str(p))
 for i in range(8):
  a=Path(f'fit/art{i}.png');b=BytesIO();alpha=Image.open(a).convert('RGBA').getchannel('A').point(lambda x:255 if x>208 else 0);mask=Image.new('LA',alpha.size);mask.putalpha(alpha);mask.save(b,'PNG')
  f.writestr('workshop/'+str(a),b.getvalue())
  for name in [f'{i}.json',f'result{i}.json']:f.write('fit/'+name,'workshop/fit/'+name)
 for name in ['BUILD.md','NOTES.md']:f.write(name,'workshop/'+name)
print("source",flush=True)
for p in ['Cars-4K.zip','Apex-Run-source.zip']:
 with ZipFile('../'+p) as f: assert f.testzip()==None; print(len(f.namelist()),p,flush=True)
