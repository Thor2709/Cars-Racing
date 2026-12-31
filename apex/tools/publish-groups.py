"""Push a finite sequence of project asset batches. No remote history rewriting."""
import os,subprocess,sys
from pathlib import Path
def git(*args,read=False):
 return subprocess.run(['git','-c','user.name=Apex Run','-c','user.email=build@localhost','-c','pack.threads=2','-c','pack.compression=1','-c','pack.window=2',*args],check=True,stdout=subprocess.PIPE if read else None).stdout
assert git('remote','get-url','origin',read=True).decode().strip()=='https://github.com/Thor2709/Cars-Racing.git'
def publish(paths,label):
 if not paths:return
 git('add','--',*map(str,paths))
 if git('diff','--cached','--name-only',read=True):
  git('commit','-q','-m',label)
 local=git('rev-parse','HEAD',read=True).strip()
 if local!=git('ls-remote','origin','refs/heads/main',read=True).split()[0]:
  git('push','origin','HEAD:refs/heads/main')
  assert local==git('ls-remote','origin','refs/heads/main',read=True).split()[0]
 print(local.decode(),len(paths),label,flush=True)
def chunked(patterns,label):
 a=[];size=0;j=1
 for pat in patterns:
  for f in sorted(Path('.').glob(pat)):
   if not f.is_symlink() and (not f.is_file() or f.name.startswith('.')):continue
   sz=f.lstat().st_size
   if size+sz>82000000:
    publish(a,f'{label} ({j})')
    a=[];size=0;j+=1
   size+=sz;a.append(f)
 publish(a,label if j==1 else f'{label} ({j})')
publish(['apex/docs','README.md','apex/media','apex/tools/checkpoint.py'],'Record assignments, development log, source credits and launch evidence')
chunked(['grid8/models/*','apex/grid8','apex/build/models/*'],'Supply attributed source cars and editable race geometry')
chunked(['apex/cars/output/*','apex/cars/textures/*'],'Add 4K revised masters and authored material maps')
chunked(['workshop/**/**','workshop/**/*','apex/cars/fit','apex/cars/cache'],'Include original workshop stages, calibration data and tools')
chunked(['Zandvoort/Circuit/*.LAZ','Zandvoort/*.json','apex/refs/pdok/*'],'Add circuit lidar extracts, 3DBAG geometry and geographic context')

