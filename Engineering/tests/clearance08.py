"""Verify every front-tyre tick for the same body samples as sally_steering."""
from pathlib import Path
import json,struct,subprocess,tempfile,os
app=Path(__file__).resolve().parents[1]
text=lambda p:json.loads(p.read_text())
import sys
slot=7
build=app/'build'
tmp=tempfile.TemporaryDirectory()
m=Path(tmp.name)/'King.glb'
subprocess.run(['node',str(app/'tests/read-mesh.cjs'),str(build/'packed/7.glb'),str(m)],check=True)
with m.open('rb')as f:
 f.seek(12);k,_=struct.unpack('<II',f.read(8));g=json.loads(f.read(k))
nv={n['name']:n['translation']for n in g['nodes']}
check=text(Path(sys.argv[1]))
ref=check['poses']
margins=check['result']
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
 from sally_steering import scan
 loads=[]
 for replay in data['poses']:
  mixed=replay['mixed']
  ticks=sorted(set(k for x in summary if x['mixed']==mixed for k in x['inconclusive']))
  if ticks:loads.append(dict(mixed=mixed,all=len(replay['rows']),frames=[[k,*replay['rows'][k]]for k in ticks]))
 direct=scan(m,races=loads,slot=7)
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
outpath=Path(sys.argv[2])
outpath.write_text(json.dumps(summary,indent=1)+'\n')
assert all(not x['inconclusive']for x in summary)
