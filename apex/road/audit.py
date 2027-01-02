"""Read final glTF vertices back and check dimensions across the rendered mesh.
No authoring measurements are substituted for the resulting mesh dimensions.
"""
from pathlib import Path
from traces import *
import sys,json
def decode(path):
 data=path.read_bytes();n=int.from_bytes(data[12:16],'little')
 d=json.loads(data[20:n+20]);base=28+n
 def att(index):
  a=d['accessors'][index];v=d['bufferViews'][a['bufferView']]
  typ={5121:'u1',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']]
  shape={'VEC3':3,'VEC2':2,'VEC4':4,'SCALAR':1}[a['type']]
  return np.frombuffer(data,typ,count=a['count']*shape,offset=base+v['byteOffset']).reshape(-1,shape)
 return d,att
def batches(d,att):
 for i,node in enumerate(d['nodes']):
  if 'mesh' not in node:continue
  for p in d['meshes'][node['mesh']]['primitives']:
   m=d['materials'][p['material']]['name']
   a=p['attributes'];v=(att(a['POSITION'])+np.array(node['translation']))*1000.
   f=att(p['indices']).reshape(-1,3);n=att(a['NORMAL'])
   assert len(n)==len(v) and f.max()<len(v)
   assert np.isfinite(v).all()and np.isfinite(n).all()
   assert np.max(abs(1.-np.linalg.norm(n,axis=1)))<.006,(i,m)
   yield node['name'],m,v,n,f
def road_spec(slot):
 # Estates have separate specifications and do not use the coupé loft.
 if slot==15:
  from estate_p2 import P2
  return P2()
 if slot==16:
  from estate_vf import VF
  return VF()
 return Trace(slot)
def metrics(slot,folder='draft'):
 b=road_spec(slot)
 d,att=decode(root/folder/f'{slot}.glb')
 dim=b.spec['dimensions']
 globs=list(batches(d,att))
 nodes={x['name']:np.array(x['translation'])*1000. for x in d['nodes']}
 get=lambda k:nodes[k]
 tyres=[np.max(np.vstack([p for node,mat,p,n,f in globs if node==k])[:,1])-get(k)[1] for k in ('FL','FR','RL','RR')]
 total=np.vstack([v for node,mat,v,n,f in globs])
 main=np.vstack([v for node,mat,v,n,f in globs if node not in ('Mirrors','Aerial') and not (slot>=15 and node=='Fittings')])
 skin=np.vstack([v for node,mat,v,n,f in globs if node in ('Shell','PodL','PodR')])
 paint=np.vstack([v for node,mat,v,n,f in globs if node=='Shell' and mat=='Pearl base and lacquer'])
 # Exclude mirrors if they were grouped into the older single body primitive.
 edges=main[main[:,1]<b.H*.61]
 span=np.ptp(main,axis=0)
 computed=[span[2],np.ptp(skin[:,0]),main[:,1].max(),get('RL')[2]-get('FL')[2],get('FL')[2]-main[:,2].min(),get('FR')[0]-get('FL')[0],get('RR')[0]-get('RL')[0]]
 dif=np.round(np.array(computed)-dim,3)
 counts=[sum(len(a[-1]) for a in globs),sum(len(a[2]) for a in globs)]
 if __name__=='__main__':
  print(slot,'errors mm',np.around(dif,1),'lower envelope incl sidewalls, delta',round(np.ptp(edges[:,0])-b.W,2),'centre',round(main[:,2].min()+b.axis,1),round(main[:,2].max()+b.axis-b.L,1),'ground',total[:,1].min().round(3),'radius',np.round(np.array(tyres)-b.rad.repeat(2),1))
 return dict(id=slot,spec_mm=dim,mesh_mm=np.round(computed,3).tolist(),error_mm=dif.tolist(),with_handles_mm=round(np.ptp(np.vstack([v for node,mat,v,n,f in globs if node in ('Shell','PodL','PodR','Fittings')])[:,0]),3),with_tyres_mm=round(span[0],3),with_mirrors_mm=round(np.ptp(total[:,0]),3),ground_mm=round(total[:,1].min(),4),tyre_radius_mm=np.round(tyres,2).tolist(),triangles=counts[0],vertices=counts[1])
if __name__=='__main__':
 for slot in list(map(int,sys.argv[2:])) or range(8,15):metrics(slot,sys.argv[1] if len(sys.argv)>1 else 'draft')

