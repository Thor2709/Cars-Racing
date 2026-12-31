"""Pack the challenger GLBs once. Make separate copies of the two actual
engines for local scene captures. Requires node modules in build/.
"""
from pathlib import Path
import json,sys,subprocess,tempfile,shutil,os
app=Path(__file__).resolve().parents[1]
build=app/'build'
traffic=app/'dev/traffic'
target=traffic/'pictures'
def archive(commit,repo):
 result=traffic/'before'
 result.mkdir(parents=True,exist_ok=True)
 files=subprocess.check_output(['git','ls-tree','--name-only',commit+':apex/build'],cwd=repo,text=True)
 for name in files.splitlines():
  if name.endswith('.rs'):(result/name).write_bytes(subprocess.check_output(['git','show',commit+':apex/build/'+name],cwd=repo))
 return result
def link(src,dst):
 if not dst.exists():dst.symlink_to(src)
 assert dst.resolve()==src.resolve()
def stage(tag,src):
 b=traffic/tag
 b.mkdir(exist_ok=True,parents=True)
 if src!=b:
  for p in src.glob('*.rs'):shutil.copyfile(p,b/p.name)
 for p in [build/'production.json',build/'node_modules',build/'env',build/'circuit.json',build/'test.cjs',build/'pack.cjs']:
  link(p,b/p.name)
 if tag=='before':link(traffic/'after/packed',b/'packed')
 else:
  (b/'models').mkdir(exist_ok=True)
  for p in (build/'models').glob('*.glb'):
   link(app/'cars/revision06'/p.name if int(p.stem)<8 else p,b/'models'/p.name)
  subprocess.run(['node','pack.cjs'],cwd=b,check=True)
  link(build/'packed/production.rs',b/'packed/production.rs')
 dims=[json.loads(s.strip().rstrip(','))for s in(b/'packed/chassis.rs').read_text().splitlines()if s.startswith('    [')]
 for key,x in json.loads((app/'docs/FilmLaps06.json').read_text())['candidates'].items():assert dims[int(key)]==x['after']
 subprocess.run(['rustc','-C','opt-level=3','-C','strip=symbols','--target','wasm32-unknown-unknown','--crate-type','cdylib','engine.rs','-o','engine.wasm'],cwd=b,check=True)
if __name__=='__main__':
 target.mkdir(exist_ok=True,parents=True)
 if '--update' in sys.argv:
  for p in build.glob('*.rs'):shutil.copyfile(p,traffic/'after'/p.name)
  subprocess.run(['rustc','-C','opt-level=3','-C','strip=symbols','--target','wasm32-unknown-unknown','--crate-type','cdylib','engine.rs','-o','engine.wasm'],cwd=traffic/'after',check=True)
 else:
  stage('after',build)
  stage('before',archive('8819b089ba9d7fd1d0a32cac5cfb174466a8a93a',Path(sys.argv[1]) if len(sys.argv)>1 else app.parent))
