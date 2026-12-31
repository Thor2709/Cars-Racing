"""Publish reviewed road-car frames with fixed camera metadata to the game repository.
From the Cars-Racing checkout run python ../apex/tools/road-publish.py 8 9 ...
The publisher verifies 48 real, dimensioned JPEGs per geometry state. The source
images are immutable. Use a new version folder when revising a published set.
"""
from pathlib import Path
import hashlib,json,os,subprocess,sys,shutil
from studio import size

root=Path(__file__).resolve().parents[1]
repo=Path.cwd()
assert (repo/'.git').is_dir() and repo!=root
ids={8:'944 Turbo S',9:'911 Turbo S (930)',10:'DB5',11:'V8 Vantage (1977)',12:'V8 Vantage (2005)',13:'Vantage',14:'730d xDrive M Sport'}
def git(*args,read=False):
 x=subprocess.run(['git','-c','user.name=Apex Run','-c','user.email=build@localhost','-c','gc.auto=0','-c','pack.threads=2','-c','pack.compression=1','-c','pack.window=2',*map(str,args)],stdout=subprocess.PIPE if read else None,check=True)
 if read:return x.stdout.decode().strip()

def push(paths,msg):
 assert paths and all(p.is_relative_to('apex/show/real') for p in paths)
 git('add','--',*paths)
 if git('diff','--cached','--name-only','--',*paths,read=True):
  git('commit','-q','-m',msg,'--',*paths)
 rev=git('rev-parse','HEAD',read=True)
 def tip():return git('ls-remote','origin','refs/heads/main',read=True).split()[0]
 if tip()!=rev:git('push','origin','HEAD:refs/heads/main')
 assert tip()==rev
 print(msg,rev,flush=True)

def stage(i,verify=False):
 name=ids[i]
 src=root/'show/real'/str(i)
 dst=Path('apex/show/real')/str(i)
 lens=json.loads((src/'lens.json').read_text())
 assert len(lens)==48
 assert all(f'Orbit-{j:03}' in lens for j in range(0,360,15))
 assert all(f'Detail-{j:03}' in lens for j in range(0,360,30))
 shots={}
 for stage in ('Original','Current'):
  gallery=sorted((src/stage).glob('*.jpg'))
  assert sorted(lens)==[p.stem for p in gallery]
  for p in gallery:
   assert not p.is_symlink()
   data=p.read_bytes()
   assert size(data)==(3840,2304),p
   shots[p.relative_to(src).as_posix()]=hashlib.sha256(data).hexdigest()
 assert len(shots)==len(set(shots.values()))==96
 extra=['Compare.html','Silhouettes.json','Readme.txt','Barlow-LICENSE.txt','lens.json','Reference/Photo.jpg']
 for f in extra:assert (src/f).is_file() and (src/f).stat().st_size<12_500_000,f
 print('Checked',i,name,96,flush=True)
 if verify:return
 pending=[];mb=0
 def put(f):
  p=src/f
  q=dst/f
  assert p.is_file() and not p.is_symlink() and not q.is_symlink()
  q.parent.mkdir(parents=True,exist_ok=True)
  if q.exists():
   if q.samefile(p) or q.read_bytes()==p.read_bytes():return q
   raise FileExistsError(q)
  if f in shots:os.link(p,q)
  else:shutil.copy2(p,q)
  return q
 for state in ('Original','Current'):
  for f in sorted(shots):
   if f.split('/')[0]!=state:continue
   if mb+(src/f).stat().st_size>44_000_000:
    push(pending,f'{name} · {state.lower()} studio views, part 1')
    mb=0;pending=[]
   pending.append(put(f));mb+=pending[-1].stat().st_size
  push(pending,f'{name} · complete {state.lower()} angles and close-ups')
  mb=0;pending=[]
 pending=[put(f) for f in extra]
 note=['# '+name,'','[Camera data](lens.json) · [Photo source and limitations](Readme.txt) · [SHA-256](checksums.json)','',
 'Open Compare.html from a local checkout with its folders intact. Each row below compares an early body study and the playable checkpoint 04 mesh from the same camera. Both renders are 3840 × 2304. The fitted reference camera is approximate.','',
 '| View | Early body | Checkpoint 04 |','|---|---|---|']
 for k in lens:note.append(f'| {k.replace("-"," ")} | [Before](Original/{k}.jpg) | [After](Current/{k}.jpg) |')
 for file,body in [('README.md','\n'.join(note)+'\n'),('checksums.json',json.dumps(shots,indent=1,sort_keys=True)+'\n')]:
  p=dst/file;p.write_text(body);pending.append(p)
 push(pending,f'{name} · add offline review and verification data')
 assert git('status','--porcelain','--',dst,read=True)==''
if __name__=='__main__':
 assert git('remote','get-url','origin',read=True)=='https://github.com/Thor2709/Cars-Racing.git'
 assert git('branch','--show-current',read=True)=='main'
 assert not git('diff','--cached','--name-only',read=True)
 for k in sys.argv[1:]:
  if k!='--check':stage(int(k),'--check' in sys.argv)

