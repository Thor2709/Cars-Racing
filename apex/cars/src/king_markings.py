"""Body and graphic measurements from the exported, fully posed mesh."""
import numpy as np,json,struct
from pathlib import Path
from king_measure import project,read

class Markings:
 def __init__(self,p):
  b=p.read_bytes();m=struct.unpack('<I',b[12:16])[0]
  self.d=d=json.loads(b[20:20+m]);data=memoryview(b)[28+m:]
  def a(key):
   spec=d['accessors'][key]
   buf=d['bufferViews'][spec['bufferView']];k=buf.get('byteOffset',0)
   return np.frombuffer(data[k:k+buf['byteLength']],dtype={5123:'<u2',5125:'<u4',5126:'<f4'}[spec['componentType']]).reshape(spec['count'],-1)
  self.parts={}
  for c in d['meshes'][0]['primitives']:
   s=d['materials'][c['material']]['name']
   f=a(c['indices']).reshape(-1,3);t=a(c['attributes']['TEXCOORD_0'])
   v=a(c['attributes']['POSITION'])*[-1,1,-1]
   self.parts[s]=v[f],t[f].astype(float)
 def point(self,name,near,u,w):
  v,t=self.parts[name]
  mask=(np.linalg.norm(v.mean(1)-near,axis=1)<1.42)
  v=v[mask];t=t[mask]
  g=np.stack([t[:,1]-t[:,0],t[:,2]-t[:,0]],2)
  ok=abs(np.linalg.det(g))>1.e-10
  a,b=(np.linalg.inv(g[ok])@([u,w]-t[ok,0])[:,:,None]).reshape(-1,2).T
  h=np.c_[1.-a-b,a,b];hit=h.min(1)>-1e-6
  if not hit.any():raise ValueError((name,near,u,w))
  pts=(v[ok][hit]*h[hit,:,None]).sum(1)
  return pts[np.argmin(np.linalg.norm(pts-near,axis=1))]

# Corresponding corner and tangent samples on the white ink, independent
# of its black shadow. Coordinates are before the respective SVG transforms.
old=[[48,0],[76,0],[0,64],[6,80],[51,105],[76,105],[87,60],[51,22],[23,60],[51,60],[89,10],[124,0],[158,26],[142,49],[124,106],[86,97],[93,79],[106,62],[106,43]]
new=[[327,12],[507,12],[22,292],[77,390],[187,538],[333,538],[481,300],[326,114],[120,300],[259,300],[553,68],[777,4],[938,143],[847,265],[669,549],[449,492],[504,409],[573,307],[609,211]]
marks=['cap4','right4','heel4','bar4','foot4','base4','arm4','eye4','left4','inside4','start3','cap3','right3','cut3','base3','heel3','open3','bar3','arm3']

def door_uv(after):
 if after:return (np.array(new)+[53,22])/[1072,616]
 return (np.array(old)@np.array([[1.,0.],[-np.tan(np.deg2rad(16)),1.]])+[38,6])/[210,124]

def detail(obj,after):
 points={}
 for s in [-1,1]:
  key='L'if s<0 else 'R'
  for k,(u,w)in zip(marks,door_uv(after)):
   points[k+key]=obj.point('Race number',[s,.58,.168],u,w)
  points['nose'+key]=obj.point('Nose forty-three',[s*.56,.71,2.312],.48,.48)
  points['back'+key]=obj.point('Rear forty-three',[s*.67,.89,-2.408],.48,.48)
  for letter,u in zip('DINOCX',[.09,.214,.345,.536,.718,.899]):
   points['letter'+letter+key]=obj.point('Dinoco lettering',[s,1.,-1.639],u,.49)
 return points

def score(before,after):
 obs=read('king06.json');cams=read('king06-camera.json')
 models=[detail(Markings(p),i)for i,p in enumerate([before,after])]
 rows=[];groups={}
 for k,v in obs.items():
  for mark,target in v.get('test',{}).items():
   uv=project([m[mark]for m in models],cams[k]['camera'])-v['offset']
   error=np.linalg.norm(uv-target,axis=1)
   group=({'stand':'Press','bank':'Banking','flash':'Promo 053','finish':'Finish','low':'Confetti','over':'Plan','exit':'Fuel side','tail':'Rear','speed':'Outer side'}.get(k)
    or ('Door 4' if '4' in mark else 'Door 3'))
   groups.setdefault(group,[]).append(error)
   rows.append(dict(camera=k,group=group,mark=mark,target=target,projected=uv.round(2).tolist(),errorPx=error.round(2).tolist()))
 scores=[]
 for k,data in groups.items():
  a=np.asarray(data)
  scores.append(dict(feature=k,count=len(a),nearer=int(sum(a[:,1]<a[:,0])),medianPx=np.median(a,axis=0).round(3).tolist()))
 return dict(views=rows,scores=scores)
if __name__=='__main__':
 import sys
 src=Path(sys.argv[1]if len(sys.argv)>1 else 'revision06')
 result=score(Path('output/The King.glb'),src/'The King.glb')
 for s in result['scores']:print(s)
