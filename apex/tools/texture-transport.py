"""Try reversible JPEG repacking on the textures, with an independent restore.
Run in apex. Only cache a compressed stream when both byte-level checks pass.
"""
import json,os,sys,hashlib,struct,time,subprocess,tempfile
from pathlib import Path
cache=Path(sys.argv[1]);codec=Path(sys.argv[2]).resolve()
cache.mkdir(exist_ok=True,parents=True)
def texture_chunks(glb):
 b=glb.read_bytes()
 n=struct.unpack_from('<I',b,12)[0];g=json.loads(b[20:20+n])
 for rep in g.get('images',[]):
  if 'bufferView' not in rep:continue
  v=g['bufferViews'][rep['bufferView']]
  x=28+n+v.get('byteOffset',0);end=x+v['byteLength']
  if b[x:x+2]!=b'\xff\xd8':continue
  yield x,b[x:end]
def digest(x):return hashlib.sha256(x).hexdigest()
def compress(src):
 dst=cache/(digest(src)+'.lep')
 if dst.is_file():return dst.read_bytes()
 if len(src)<20000:return src
 with tempfile.TemporaryDirectory() as temp:
  a=Path(temp)/'picture.jpg';q=Path(temp)/'encoded.lep';p=Path(temp)/'restored.jpg'
  a.write_bytes(src)
  subprocess.run([codec,'photo',a,q],stdout=subprocess.DEVNULL,check=True)
  out=q.read_bytes()
  if not out or len(out)>=len(src):return src
  subprocess.run([codec,'verify',q,p,str(len(src)),'2'],stdout=subprocess.DEVNULL,check=True)
  assert p.read_bytes()==src
  dst.write_bytes(out)
  return out
start=time.monotonic()
names=['Boost','DJ','Wingo','Snot Rod','Lightning McQueen','Sally','Doc Hudson','The King']
for typ in ['standard','master']:
 paths=[Path('build/packed')/f'{i}.glb'for i in range(8)] if typ=='standard' else [Path('cars/output')/(k+'.glb') for k in names]
 info=[]
 for i,glb in enumerate(paths):
  records=[]
  for x,original in texture_chunks(glb):
   result=compress(original)
   records.append({'offset':x,'size':len(original),'stored':len(result),'hash':digest(original),'encoded':digest(result)})
  info.append(records)
  print(typ,i,sum(r['size']for r in records),sum(r['stored']for r in records),round(time.monotonic()-start,2),flush=True)
 (cache/(typ+'.json')).write_text(json.dumps(info,indent=1)+'\n')

