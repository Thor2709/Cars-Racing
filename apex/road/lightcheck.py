"""Project the actual in-game beam and brake-light positions in both reference views.
These are the centres of optical elements, not painted bounding boxes. They do
not measure the full housing, lens curvature, light response or correctness of
the camera fit. All measurements are in pixels at 800 reference pixels across.
"""
from checkview import *
def camera_pair(i):
 p=json.loads((root/'matches'/f'{i}.json').read_text())
 q=json.loads(lenses.read_text())[i-8]
 cams=[p['sampleCamera'],q['sampleCamera']]
 return np.array(cams,dtype='d')
def lamps(i,stage):
 d,att=decode(root/stage/f'{i}.glb')
 rig=next(k['extras']['rig'] for k in d['nodes'] if k['name']=='Shell')
 return {k:np.float64(rig[k])[:,:3]*[-1,1,-1]for k in ['lamps','stops']}
def evaluate(i,stage):
 marks=json.loads((root/'lamps.json').read_text())[i-8]
 lights=lamps(i,stage)
 results=[];errors=[]
 for key,c in zip(('primary','oblique'),camera_pair(i)):
  front=abs(c[0])<90
  target=np.float64(marks[key])
  points=lights['lamps' if front else 'stops']
  pix=project(points,c)
  order=np.argsort(pix[:,0])
  if i==13 and front:order=[np.argmin(points[:,0])]
  assert len(order)==len(target)
  est=pix[order]
  dist=np.linalg.norm(est-target,axis=1)
  errors.extend(dist)
  results.append(dict(photo=key,unit='pixels at 800 px across',front=bool(front),reference=target.tolist(),mesh=est.round(2).tolist(),error=dist.round(2).tolist(),offset=(est-target).round(2).tolist()))
 return dict(slot=i,stage=stage,views=results,mean=float(np.round(np.mean(errors),2)),worst=float(np.round(max(errors),2)))
if __name__=='__main__':
 stage,name=sys.argv[1:3]
 for i in list(map(int,sys.argv[3:]))or range(8,15):
  dst=root.parent/'dev/road05'/name/str(i)
  dst.mkdir(exist_ok=True,parents=True)
  r=evaluate(i,stage)
  (dst/'lights.json').write_text(json.dumps(r,indent=1)+'\n')
  print(i,r['mean'],r['worst'],*[q['offset']for q in r['views']],flush=True)

