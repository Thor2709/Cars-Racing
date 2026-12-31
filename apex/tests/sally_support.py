"""Verify every front-tyre tick for the same body samples as sally_steering."""
from pathlib import Path
import json,struct,subprocess,tempfile,os
app=Path(__file__).resolve().parents[1]
text=lambda p:json.loads(p.read_text())
import sys
slot=7 if '--king' in sys.argv else 6 if '--doc' in sys.argv else 5
study='King' if slot==7 else 'Doc' if slot==6 else 'Sally'
m=app/f'cars/revision06/{slot}.glb'
with m.open('rb')as f:
 f.seek(12);k,_=struct.unpack('<II',f.read(8));g=json.loads(f.read(k))
nv={n['name']:n['translation']for n in g['nodes']}
ref=text(app/f'docs/{study}Pose.json')
margins=text(app/f'docs/{study}Steering.json')['race']
# Use a candidate build where present. The nominal chassis and drive
# parameters for the test car are the same as those in 05. Image-only extents
# can affect the mixed lap, so compare ticks and witness poses exactly.
build=next((Path(v).resolve() for v in sys.argv[1:] if not v.startswith('--')),app/'build')
data=json.loads(subprocess.check_output(['node',str(app/'tests/wheel_pose.cjs'),str(build),str(slot)],env=dict(os.environ,APEX_TYRE_ALL='1')))
summary=[]
with tempfile.TemporaryDirectory()as temp:
 exe=Path(temp)/'margin'
 subprocess.check_call(['rustc','-O',*(['--cfg','wide_stock']if slot==7 else []),str(app/'tests/wheel_support.rs'),'-o',str(exe)])
 for replay,base in zip(data['poses'],ref['poses']):
  rows=replay['rows'];mixed=replay['mixed']
  assert len(rows)==base['all']
  assert all(rows[x[0]]==x[1:]for x in base['frames'])
  for node in margins:
   index=4 if node.endswith('FR') else 8
   traj=margins[node]['poses'][mixed]['supportsMM']
   buf=[' '.join(map(str,nv[node])),str(len(traj))]
   buf.extend(f'{i} {margin}'for i,margin in traj)
   buf.extend(' '.join(map(str,t[:4]+t[index:index+4]))for t in rows)
   a,b,c=subprocess.check_output([str(exe)],input='\n'.join(buf),text=True).split(' ',2)
   left=json.loads(c)
   out=dict(wheel=node,mixed=mixed,ticks=int(a),witnesses=len(traj),lowerBoundMM=float(b),inconclusive=left)
   print(node,mixed,a,b,len(left),flush=True)
   summary.append(out)
# Resolve every inconclusive tick against the geometric envelope directly.
if any(x['inconclusive']for x in summary):
 if slot==7:from king_steering import scan
 elif slot==6:from doc_steering import scan
 else:from sally_steering import scan
 loads=[]
 for replay in data['poses']:
  mixed=replay['mixed']
  ticks=sorted(set(k for x in summary if x['mixed']==mixed for k in x['inconclusive']))
  if ticks:loads.append(dict(mixed=mixed,all=len(replay['rows']),frames=[[k,*replay['rows'][k]]for k in ticks]))
 direct=scan(m,races=loads)
 for item in summary:
  unresolved=item['inconclusive']
  original=item.pop('lowerBoundMM')
  item['directRetests']=len(unresolved)
  if not unresolved:
   item['lowerBoundMM']=original
   continue
  probe=next(p for p in direct[item['wheel']]['poses'] if p['mixed']==item['mixed'])
  result=dict(probe['supportsMM'])
  item['retestMM']=[[k,result[k]]for k in unresolved]
  item['minRetestMM']=min(result[k]for k in unresolved)
  item['inconclusive']=[k for k in unresolved if result[k]<=.01]
  print('Rechecked',item['wheel'],item['mixed'],item['minRetestMM'],len(item['inconclusive']))
outpath=app/f'docs/{study}Coverage.json'
outpath.write_text(json.dumps(summary,indent=1)+'\n')
assert all(not x['inconclusive']for x in summary)
