"""Pack and drive draft replacements without modifying the current release."""
from pathlib import Path
import json, subprocess, os, shutil, tempfile, sys, re
root=Path(__file__).resolve().parents[1]
build=root/'build'
def dimensions(path):
 return [json.loads(s.strip().rstrip(',')) for s in path.read_text().splitlines() if s.startswith('    [')]
def run(slot,ids):
 (root/'dev').mkdir(exist_ok=True)
 with tempfile.TemporaryDirectory(dir=root/'dev',prefix='gridtrial-') as scratch:
  trial=Path(scratch)
  b=trial/'build'
  for d in [b/'models',b/'packed',trial/'tests',trial/'docs']:d.mkdir(parents=True)
  for p in list(build.glob('*.rs'))+list(build.glob('*.js'))+list(build.glob('*.json'))+[build/'pack.cjs',build/'test.cjs',build/'packed/production.rs']:
   if p.name!='vehicles.js':shutil.copyfile(p,b/p.relative_to(build))
  for name in ['node_modules','env']:(b/name).symlink_to(build/name,target_is_directory=True)
  for name in ['headers.cjs','laps.cjs','dynamics.cjs']:shutil.copyfile(root/'tests'/name,trial/'tests'/name)
  for p in (build/'models').glob('*.glb'):
   i=int(p.stem)
   source=(root/('cars'if i<8 else 'road')/'revision06'/p.name)if i in ids else p
   assert source.is_file(),source
   (b/'models'/p.name).symlink_to(source)
  def check(*cmd,env=None):
   return subprocess.check_output(cmd,cwd=b,env=dict(os.environ,**(env or {})),text=True)
  check('node','pack.cjs')
  v0=dimensions(build/'packed/chassis.rs')
  v1=dimensions(b/'packed/chassis.rs')
  assert len(v0)==len(v1) and all(i>=0 and i<len(v0) for i in ids)
  for i in range(len(v0)):
   if i not in ids:assert v0[i]==v1[i]
   assert len(v1[i])==9 and all(0<v<10 for v in v1[i])
  changes={i:dict(before=v0[i],after=v1[i],bytes=(b/f'packed/{i}.glb').stat().st_size) for i in ids}
  contacts=os.getenv('APEX_CONTACT_PROBE')=='1'
  if contacts:
   from contact_probe import inject
   inject(trial)
  check('rustc','-C','opt-level=3','-C','strip=symbols','--target','wasm32-unknown-unknown','--crate-type','cdylib','engine.rs','-o','engine.wasm')
  check('node','test.cjs')
  if 4 in ids and os.getenv('APEX_DECK_PROBE')=='1':
   poses=json.loads(check('node',str(root/'tests/deck_pose.cjs'),str(b)))
   (root/'docs/McQueenPose.json').write_text(json.dumps(poses,indent=1)+'\n')
  if 5 in ids and os.getenv('APEX_TYRE_PROBE')=='1':
   poses=json.loads(check('node',str(root/'tests/wheel_pose.cjs'),str(b),'5',env={'APEX_TYRE_ALL':'0'}))
   (root/'docs/SallyPose.json').write_text(json.dumps(poses,indent=1)+'\n')
   if os.getenv('APEX_TYRE_ALL')=='1':
    check('python',str(root/'tests/sally_support.py'),str(b),env={'APEX_TYRE_ALL':'0'})
  if 6 in ids and os.getenv('APEX_TYRE_PROBE')=='1':
   poses=json.loads(check('node',str(root/'tests/wheel_pose.cjs'),str(b),'6',env={'APEX_TYRE_ALL':'0'}))
   (root/'docs/DocPose.json').write_text(json.dumps(poses,indent=1)+'\n')
   if os.getenv('APEX_TYRE_ALL')=='1':
    check('python',str(root/'tests/doc_steering.py'),'--save')
    check('python',str(root/'tests/sally_support.py'),str(b),'--doc',env={'APEX_TYRE_ALL':'0'})
  if 7 in ids and os.getenv('APEX_TYRE_PROBE')=='1':
   poses=json.loads(check('node',str(root/'tests/wheel_pose.cjs'),str(b),'7',env={'APEX_TYRE_ALL':'0'}))
   (root/'docs/KingPose.json').write_text(json.dumps(poses,indent=1)+'\n')
   if os.getenv('APEX_TYRE_ALL')=='1':
    check('python',str(root/'tests/king_steering.py'),'--save')
    check('python',str(root/'tests/sally_support.py'),str(b),'--king',env={'APEX_TYRE_ALL':'0'})
  cycle=json.loads(check('node','../tests/headers.cjs'))
  handling=check('node','../tests/dynamics.cjs',*map(str,ids))
  sessions=[]
  for kind in [0,1]:
   lap=check('node','../tests/laps.cjs',*map(str,ids),env={'MIXED':str(kind)})
   for row in lap.splitlines():
    m=re.fullmatch(r'(mixed|grid) (\d+) finish (.+) off/sec (\S+) hits (\d+)',row)
    if not m:raise ValueError(row)
    tag,idx,times,off,hits=m.groups()
    secs=list(map(float,times.split()))
    assert len(secs)==8 and all(0<t<200 for t in secs)
    stats=json.loads((trial/'logs'/(tag+idx+'.json')).read_text())
    assert len(stats)==8
    margin=min(s['least'] for s in stats)
    edges=sum(s['edges'] for s in stats)
    sessions.append(dict(grid=tag,id=int(idx),seconds=secs,outside=float(off),hits=int(hits),
                         edgeTicks=edges,leastMarginM=round(margin,4)))
  assert len(sessions)==2*len(ids)
  if contacts:
   for t in sessions:
    probe='probe-%d-%d.json'%(int(t['grid']=='mixed'),t['id'])
    t['contacts']=json.loads((trial/'logs'/probe).read_text())
  data={'candidates':changes,'laps':sessions,'headerSteps':cycle['steps'],'handling':handling.splitlines()[-1]}
  slot.write_text(json.dumps(data,indent=1)+'\n')
  print(len(sessions)*8,'finishes',sum(row['hits']for row in sessions),'far-edge ticks',slot)
if __name__=='__main__':
 run(Path(sys.argv[1]),[int(x)for x in sys.argv[2:]])
