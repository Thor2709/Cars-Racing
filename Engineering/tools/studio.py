"""Verify the studio set and publish three independent ZIPs for a complete car folder.
Run from apex, after node show/assets.cjs native <index>. No dependencies needed.
"""
import hashlib,json,sys,zipfile
from pathlib import Path
names=['Boost','DJ','Wingo','Snot-Rod','Lightning-McQueen','Sally','Doc-Hudson','The-King']
def size(b):
 assert b[:2]==b'\xff\xd8'
 p=2
 while b[p]==255:
  k=b[p+1]
  if k in (192,193,194,195):
   return (int.from_bytes(b[p+7:p+9],'big'),int.from_bytes(b[p+5:p+7],'big'))
  p+=2+int.from_bytes(b[p+2:p+4],'big')
 raise ValueError('Not a valid studio JPEG')
def verify_set(i):
 root=Path(f'show/full/{i}')
 lens=json.loads((root/'lens.json').read_text())
 assert len(lens)==48
 for j in range(0,360,15):
  assert f'Orbit-{j:03}' in lens
  if j%30==0:assert f'Detail-{j:03}' in lens
 assert {'Film','Print','Roof'}.issubset(lens)
 files={}
 for rev in ['Original','Workshop','Current']:
  expected=set(lens.keys())
  for f in (root/rev).glob('*.jpg'):
   b=f.read_bytes()
   assert size(b)==(3840,2304),f
   tag=hashlib.sha256(b).hexdigest()
   expected.remove(f.stem)
   files[f.relative_to(root).as_posix()]=tag
  assert not expected,(rev,expected)
 assert len(set(files.values()))==len(files),'Duplicate images'
 return root,files
def pack(i):
 root,hashes=verify_set(i)
 name=f'{i+1:02}-{names[i]}'
 dest=Path('release/Cars')/name
 dest.mkdir(exist_ok=True,parents=True)
 table={}
 common=['Compare.html','lens.json','Silhouettes.json','Barlow-LICENSE.txt','Readme.txt',
        'Portrait/Film.jpg','Portrait/Print.jpg','Reference/Film.jpg','Reference/Print.png']
 for k in common:
  data=(root/k).read_bytes()
  if k.startswith('Portrait/'):assert size(data)==(3840,2304),k
  hashes[k]=hashlib.sha256(data).hexdigest()
 groups=['A-Current','B-Original','C-Workshop']
 items=set()
 for flag in groups:
  rev=flag.split('-',1)[-1]
  dst=dest/(name+'-'+flag+'.zip')
  with zipfile.ZipFile(dst,'w',compression=zipfile.ZIP_STORED) as z:
   for k in sorted(hashes):
    if k.startswith(rev+'/') or (flag==groups[0] and k in common):
     assert k not in items
     items.add(k)
     z.write(root/k,name+'/'+k)
   if flag==groups[0]:
    z.writestr(name+'/SHA256.txt',''.join(f'{h}  {k}\n' for k,h in sorted(hashes.items())))
   else:z.writestr(name+'/'+rev+'/Credits.txt',(root/'Readme.txt').read_bytes())
  count=0
  with zipfile.ZipFile(dst) as z:
   for entry in z.namelist():
    b=z.read(entry)
    k=entry.split('/',1)[1]
    if k in hashes:assert hashlib.sha256(b).hexdigest()==hashes[k]
    if k.startswith(rev+'/') and k.endswith('.jpg'):count+=1
  assert dst.stat().st_size<102*1000*1000 and count==48
  table[dst.name]=dict(bytes=dst.stat().st_size,sha256=hashlib.file_digest(dst.open('rb'),'sha256').hexdigest())
 assert items==set(hashes)
 (dest/'parts.json').write_text(json.dumps(table,indent=2)+'\n')
 desc=f"""{names[i].replace('-',' ')}   /   APEX RUN    •    4K MODEL REVIEW

To see the current work right away, open the individual images in the first Drive subfolder.
For the complete comparison download the three ZIPs here and extract into the same folder.
Open {name}/Compare.html locally. This viewer works offline. Keep its subfolders together.

A holds the current 48 views, two separately lit 4K portraits, the film and print
references at source resolution, credits, measurements and the viewer.
B contains the same angles for the supplied model and C shows the first remodel.
Each version includes 24 orbit frames, 12 closer views and 12 additional angles.
The original, workshop and current images all use the same camera at each stop.
The two portraits use separately lit and posed scenes. The reference art and film frames
belong to their respective owners. Rights and sources are listed in the Readme.

"""+'\n'.join(k+'  '+v['sha256']for k,v in table.items())+'\n'
 (dest/'Opening the 4K comparison.txt').write_text(desc)
 print(name,len(hashes),'verified',sum(x['bytes']for x in table.values()),flush=True)
if __name__=='__main__':
 for n in sys.argv[1]:pack(int(n)) if '--check' not in sys.argv else print(n,len(verify_set(int(n))[1]),flush=True)

