"""Compare the projected outer sidewall edge against the three marked views under rack movement."""
from doc_measure import *
sys.path.insert(0,str(root.parent/'tests'))
from doc_steering import rig
import struct
def read_bead(file,key):
 raw=file.read_bytes()
 n=struct.unpack('<I',raw[12:16])[0]
 j=json.loads(raw[20:20+n])
 data=memoryview(raw)[28+n:]
 node=next(q for q in j['nodes']if q['name']==key)
 part=next(p for p in j['meshes'][node['mesh']]['primitives']if j['materials'][p['material']]['name']=='Moulded sidewall')
 def attr(tag):
  a=j['accessors'][part['attributes'][tag]];v=j['bufferViews'][a['bufferView']]
  u=v.get('byteOffset',0)
  return np.frombuffer(data[u:u+v['byteLength']],'<f4').reshape(a['count'],-1)
 return attr('POSITION')[attr('TEXCOORD_0')[:,1]<.001],np.array(node['translation'])
def scan():
 configurations=rig()
 records={}
 for name in ['park','dirt','race']:
  k=int(name=='race')
  o=read('doc06.json')[name]
  target=o['wheel'];c=read('doc06-camera.json')[name]['camera']
  versions={}
  for base,f in [('before','output/Doc Hudson.glb'),('candidate','revision06/Doc Hudson.glb')]:
   v,p=read_bead(root/f,['FR','FL'][k]);x,y,z=v.T
   curves=[]
   for i,(u,t,camber,shift) in enumerate(configurations[k]):
    a=np.cos(camber)*x-np.sin(camber)*y
    b=np.sin(camber)*x+np.cos(camber)*y
    q=np.stack([a*np.cos(t)-z*np.sin(t)+shift,b,a*np.sin(t)+z*np.cos(t)],1)
    xy=project((q+p)*[-1,1,-1],c)-o['offset']
    rect=np.r_[.5*(xy.min(0)+xy.max(0)),np.ptp(xy,axis=0)]
    d=rect-target
    A,B=np.deg2rad(c[:2]);axis=(-1 if k else 1)*np.array([np.cos(t)*np.cos(camber),np.sin(camber),np.sin(t)*np.cos(camber)])
    view=c[3]*np.array([np.sin(A)*np.cos(B),np.sin(B),-np.cos(A)*np.cos(B)])+[0,.85,0]-p
    visible=float(view@axis)>0.
    curves.append(dict(frontFacing=visible,index=i,steering=u,turnDeg=round(np.rad2deg(t),2),measured=rect.round(3).tolist(),error=d.round(3).tolist(),maePx=round(float(abs(d).mean()),3)))
   versions[base]=curves
  best=min((q for q in versions['candidate']if q['frontFacing']),key=lambda q:abs(q['error'][2])+.125*abs(q['error'][0]))
  idx=best['index']
  records[name]=dict(target=target,straight=versions['candidate'][20],selected=best,sameTurnBefore=versions['before'][idx],rack=[q[idx]for q in configurations])
  print(name,records[name]['straight']['maePx'],best)
 return records
if __name__=='__main__':
 result=scan()
 (root.parent/'docs/DocTurn.json').write_text(json.dumps(result,indent=1)+'\n')
