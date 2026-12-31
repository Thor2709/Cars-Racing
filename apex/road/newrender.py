"""Render fresh-camera comparisons from real meshes, never photographic pixels.
Run from road/ with PX=1600 and the two GLB folders available.
"""
from pathlib import Path
import os,json,sys,numpy as np,time
root=Path(__file__).resolve().parent
os.chdir(root.parent/'cars')
sys.path.insert(0,str(root.parent/'cars/src'))
from proof import draw,load,W,H
from argparse import ArgumentParser
parser=ArgumentParser()
parser.add_argument('--left',default='../dev/coach04/output')
parser.add_argument('--right',default='output')
parser.add_argument('--target',default='../dev/road05/assessment')
parser.add_argument('--study',default='assessment')
parser.add_argument('ids',nargs='*',type=int)
args=parser.parse_args()
if Path(args.study).name!=args.study:parser.error('Expected a study name')
lenses=json.loads((root/(args.study+'-lenses.json')).read_text())
obs=json.loads((root/(args.study+'.json')).read_text())
for ob in obs:
 i=ob['slot']
 if args.ids and i not in args.ids:continue
 data=lenses[str(i)];c=data['camera']
 assert data['ref']==ob['ref'] and data.get('pose','fixed')==ob.get('headlamps','fixed')
 target=(root/args.target/str(i)).resolve()
 target.mkdir(exist_ok=True,parents=True)
 os.environ['PODS_DOWN']='1'if ob.get('headlamps')=='closed'else '0'
 def framing(poly,pad):
  p=np.array(poly)
  center=(p.min(0)+p.max(0))*.5
  scale=min(np.array([500.,300.])/np.ptp(p,axis=0))*pad
  points=np.asarray(c[5:]).reshape(-1,2)
  return [*c[:4],c[4]*scale,*([250,150]+(points-center)*scale).ravel()]
 lens=framing(ob['perimeter'],.906)
 pane='screen' if 'end' in ob else 'glass'
 glass=framing(ob['screen'] if pane=='screen'else [pt for loop in ob['glass']for pt in loop],.7)
 (target/'framing.json').write_text(json.dumps({'car':lens,pane:glass},indent=1)+'\n')
 for stage,tag in zip((args.left,args.right),('before','after')):
  if stage=='-':continue
  t=time.monotonic()
  os.environ['COACHWORK']=str(root/stage/f'{i}.glb')
  model,res,pts=load(i,True)
  for name,camera in [('car',lens),(pane,glass)]:
   view=draw(model,camera,True)
   dest=target/(tag+'-'+name+'.jpg')
   tmp=dest.with_suffix('.building.jpg')
   view.save(tmp,quality=95,subsampling=0)
   tmp.replace(dest)
  for r in res:r.release()
  del model,pts,res
  print(i,tag,W,H,round(time.monotonic()-t,2),flush=True)

