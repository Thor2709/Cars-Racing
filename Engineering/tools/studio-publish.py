"""Append native studio views to an existing Cars-Racing checkout in small, verifiable pushes.
Run from the publishing Git working directory. This does not alter any other paths.
"""
from pathlib import Path
import os,hashlib,json,sys,subprocess
root=Path(__file__).resolve().parents[1]
repo=Path.cwd()
assert (repo/'.git').is_dir()
sys.path.insert(0,str(root/'tools'))
from studio import names,verify_set
def git(*args,read=False):
 return subprocess.run(['git','-c','user.name=Apex Run','-c','user.email=build@localhost','-c','gc.auto=0','-c','pack.threads=2','-c','pack.compression=1','-c','pack.window=2',*map(str,args)],check=True,stdout=subprocess.PIPE if read else None).stdout
assert git('remote','get-url','origin',read=True).decode().strip()=='https://github.com/Thor2709/Cars-Racing.git'
def publish(paths,label):
 assert paths and all(Path(s).is_relative_to('apex/show/full') for s in paths)
 git('add','--',*paths)
 if git('diff','--cached','--name-only','--',*paths,read=True):
  git('commit','-q','-m',label,'--',*paths)
 local=git('rev-parse','HEAD',read=True).strip()
 if local!=git('ls-remote','origin','refs/heads/main',read=True).split()[0]:
  git('push','origin','HEAD:refs/heads/main')
  assert local==git('ls-remote','origin','refs/heads/main',read=True).split()[0]
 print(local.decode(),len(paths),label,flush=True)
def verified(i):
 os.chdir(root)
 try:return verify_set(i)
 finally:os.chdir(repo)
def review(i,poses):
 origin,fingerprints=verified(i)
 src=root/origin
 dest=Path('apex')/origin
 name=names[i].replace('-',' ')
 def put(p):
  assert p.is_file() and not p.is_symlink()
  k=p.relative_to(src)
  q=dest/k
  q.parent.mkdir(exist_ok=True,parents=True)
  if q.exists():
   if os.path.samefile(p,q) or q.read_bytes()==p.read_bytes():return q
   if q.suffix=='.jpg':raise FileExistsError(q)
   q.write_bytes(p.read_bytes())
  elif q.suffix=='.jpg' and k.parts[0] in ('Original','Workshop','Current'):
   # Immutable gallery renders already validated by source hash.
   os.link(p,q)
  else:q.write_bytes(p.read_bytes())
  return q
 if not poses:
  for rev,n in [('Original','original model'),('Workshop','first remodel'),('Current','current race geometry')]:
   paths=[put(p)for p in sorted((src/rev).glob('*.jpg'))]
   assert len(paths)==48
   if rev=='Original':
    paths.append(put(src/'lens.json'))
    q=dest/'Credits.txt'
    q.write_bytes(subprocess.check_output(['node','-e',f'process.stdout.write(require("./show/assets.cjs").credit({i}))'],cwd=root))
    paths.append(q)
   if rev=='Current':
    tags=['# '+name,'','[Model author, changes and rights](Credits.txt) · [Camera settings](lens.json)','',
     'Open any link to see a 3,840 × 2,304 studio image. The angles and framing are shared across versions. The film and publicity rows use neutral models from the fitted cameras. The separately posed portraits use different lighting and stance.','',
     '| Angle | Source | Prior remodel | Current |','|---|---|---|---|']
    for k in json.loads((src/'lens.json').read_text()):
     links=[f'[{key}]({rev}/{k}.jpg)' for rev,key in [('Original','Original'),('Workshop','Earlier'),('Current','View')]]
     tags.append('| '+k.replace('-',' ')+' | '+' | '.join(links)+' |')
    q=dest/'README.md';q.write_text('\n'.join(tags)+'\n')
    paths.append(q)
   assert sum(p.stat().st_size for p in paths)<90000000
   publish(paths,f'{name} - add 48 matched 4K views of the {n}')
 else:
  keys=['Portrait/Film.jpg','Portrait/Print.jpg','Compare.html','Barlow-LICENSE.txt','Silhouettes.json','Reference/Film.jpg','Reference/Print.png','Readme.txt']
  paths=[put(src/k)for k in keys]
  q=dest/'README.md'
  assert q.exists()
  s=q.read_text()
  if 'Compare.html' not in s:
   line='Open [Compare.html](Compare.html) from a local checkout to use the 360° controls, outlines and wipe slider. The viewer pairs the two lit portraits with the original Disney/Pixar references for visual assessment. The rights and sources for those images are listed in [Readme.txt](Readme.txt).'
   q.write_text(s.replace('\n\n','\n\n'+line+'\n\n',1))
  paths.append(q)
  publish(paths,f'{name} - add the two posed portraits and offline review')
if __name__=='__main__':
 assert git('branch','--show-current',read=True).strip()==b'main'
 assert not git('diff','--cached','--name-only',read=True)
 for ch in sys.argv[1]:review(int(ch),'--portraits' in sys.argv[2:])

