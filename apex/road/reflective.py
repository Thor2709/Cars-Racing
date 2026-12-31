"""Use the real lamp programs in an isolated optical comparison. Generate
the uniforms using tests/spill.cjs first. The previous and current local
reflection pass see identical materials, lens, emitter state, grey softboxes
and camera. World lights, including the scene's brake point, are excluded.
Run from road/ as python reflective.py ../dev/road05/glowBench 8 9 ... 14
"""
from pathlib import Path
import os,sys,json,numpy as np
top=Path(__file__).resolve().parents[1]
dst=Path(sys.argv[1]).resolve()
states=json.loads((dst/'samples.json').read_text())
os.chdir(top/'cars')
sys.path.insert(0,str(top/'cars/src'))
os.environ['OPTICS_STUDIO']=str(dst)
from proof import load,draw,project3,prog
matrix=np.diag([-1.,1.,-1.,1.]).astype('f').tobytes()
for key in ('shellSpace','lensSpace'):prog[key].write(matrix)
def framing(yaw,elev,focus,span,dist):
 base=[yaw,elev,0,dist,500./span]
 xy=project3(np.array(focus)[None,:],[*base,0,0])[0]
 return [*base,*([250.,150.]-xy)]
def frameall(yaw,elev,vertices):
 cam=[yaw,elev,0,11.862]
 xy=project3(vertices,[*cam,1,0,0])
 scale=.896*min(np.array([500,300])/np.ptp(xy,axis=0))
 return [*cam,scale,*([250,150]-.5*scale*(xy.max(0)+xy.min(0)))]
for id in map(int,sys.argv[2:]):
 target=dst/str(id)
 target.mkdir(exist_ok=True)
 mesh=top/'build/models'/f'{id}.glb'
 os.environ['COACHWORK']=str(mesh)
 with mesh.open('rb')as f:
  h=f.read(20)
  desc=json.loads(f.read(int.from_bytes(h[12:16],'little')))
 rig=next(n['extras']['rig'] for n in desc['nodes']if n['name']=='Shell')
 lamps={}
 obj,res,v=load(id,True,lamps)
 def focus(key):
  p=np.array(rig[key][0][:3])*[-1.,1.,-1.]
  p[0]=-abs(p[0])
  if key=='stops' and id>=12:p[0]=[-.55,-.627,-.655][id-12]
  if key=='lamps' and id in (8,11):p[1]-=.122
  return p
 head=framing(26,10,focus('lamps'),1.24 if id in(8,11)else 1.107,7.53)
 tail=framing(152,8,focus('stops'),1.096,7.51)
 for key,mode,cam in [('brake','stop',tail),('beam','high',head),('reverse','reverse',tail),
       ('front','high',frameall(40,10,v)),('side','high',frameall(90,5,v)),('rear','stop',frameall(144,10,v))]:
  st=states[str(id)][mode]
  for name,val in st['emission'].items():
   for q in lamps.get(name,[]):q[:]=np.array(val)*.57
  for version in ['before','after']:
   prog['newOptics'].value=int(version=='after')
   for name,val in st[version].items():
    if name.endswith('Count'):prog[name].value=int(val)
    else:prog[name].write(np.array(val,dtype='f').tobytes())
   dstfile=target/(version+'-'+key+'.jpg')
   tmp=dstfile.with_suffix('.temp')
   draw(obj,cam,True).save(tmp,format='JPEG',subsampling=0,quality=96)
   tmp.rename(dstfile)
  print(id,key,flush=True)
 for r in res:r.release()
