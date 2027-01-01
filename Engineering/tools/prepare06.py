"""Prepare a private integration tree for online checkpoint 06.
The running distribution and original source assets stay in place during testing.
"""
from pathlib import Path as P
import os,shutil,sys,json,hashlib
base=P(__file__).resolve().parents[1]
dest=base/'dev'/'paddock06'
names=['Boost','DJ','Wingo','Snot Rod','Lightning McQueen','Sally','Doc Hudson','The King']
def install(a,b):
 assert a.is_file(),a
 b.parent.mkdir(parents=True,exist_ok=True)
 if b.exists()and a.samefile(b):return
 temp=b.with_name(b.name+'.next')
 assert not temp.exists()
 os.link(a,temp)
 temp.replace(b)
def init():
 assert not dest.exists(),dest
 (dest/'build'/'packed').mkdir(parents=True)
 for name in ('tests','tools','logs','docs','track'):
  (dest/name).mkdir()
 for a in (base/'build').iterdir():
  if a.is_file()and a.name not in ('play.html','vehicles.js','engine.wasm'):
   shutil.copy2(a,dest/'build'/a.name)
 for a in (base/'build'/'env').iterdir():
  if a.is_file():install(a,dest/'build'/'env'/a.name)
 for name in ('node_modules','build/node_modules','build/transport'):
  (dest/name).symlink_to(base/name,target_is_directory=True)
 for loc in ('tests','tools'):
  for a in (base/loc).iterdir():
   if a.suffix in ('.py','.js','.cjs','.rs'):shutil.copy2(a,dest/loc/a.name)
 shutil.copytree(base/'build'/'models',dest/'build'/'models',ignore=shutil.ignore_patterns('*.glb'))
 for a in (base/'build'/'packed').glob('*.webp'):shutil.copy2(a,dest/'build'/'packed'/a.name)
def cars():
 for i in range(17):
  road=i>=8
  kind='road'if road else'cars'
  race=str(i)+'.glb'
  master=str(i)+'.glb' if road else names[i]+'.glb'
  src=base/kind/'revision06'
  install(src/(f'{i}-race.glb' if road else race),dest/'build'/'models'/race)
  install(src/(f'{i}-master.glb' if road else master),dest/kind/'output'/master)
  if road:install(src/f'{i}-race.glb',dest/'road'/'models'/race)
  cached=base/'dev'/'game06'/'packed'/race
  if cached.is_file() and not(dest/'build'/'packed'/race).exists():install(cached,dest/'build'/'packed'/race)
if __name__=='__main__':
 if '--models'not in sys.argv:init()
 cars()
