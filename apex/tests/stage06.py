"""Build the next roster without changing a running or historical edition.
From apex, run python tests/stage06.py. The stage contains relative inputs
for pack.cjs and the real packed car files used by the game.
"""
from pathlib import Path
import hashlib,json,os,sys,subprocess
app=Path(__file__).resolve().parents[1]
build=app/'build'
dest=app/'dev/game06'
def digest(path):
 with path.open('rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def copy(source,target):
 assert source.is_file() and not source.is_symlink(),source
 target.parent.mkdir(exist_ok=True,parents=True)
 if target.exists() and target.samefile(source):return
 temp=target.with_name(target.name+'.publishing')
 os.link(source,temp)
 os.replace(temp,target)
def fleet():
 for i in range(8+len(json.loads((build/'production.json').read_text()))):
  origin='cars' if i<8 else 'road'
  file=str(i)+'.glb'
  new=app/origin/'revision06'/(file if i<8 else f'{i}-race.glb')
  old=app/origin/'models'/file
  if i<8 or i==14:assert new.exists()
  yield i,new if new.exists()else old
def stage():
 dest.mkdir(parents=True,exist_ok=True)
 for i,src in fleet():
  name=str(i)+'.glb'
  copy(src,dest/'models'/name)
  if not (dest/'packed'/name).exists():
   for prior in (app/'dev/traffic/after/packed'/name,build/'packed'/name):
    if prior.is_file():
     copy(prior,dest/'packed'/name);break
 subprocess.run(['node',build/'pack.cjs'],cwd=dest,check=True)
 copy(build/'packed/production.rs',dest/'packed/production.rs')
 report=[dict(slot=i,file=str(src.relative_to(app)),sha256=digest(src),packed=digest(dest/'packed'/f'{i}.glb')) for i,src in fleet()]
 (dest/'fleet.json').write_text(json.dumps(report,indent=1)+'\n')
 return report
if __name__=='__main__':stage()
