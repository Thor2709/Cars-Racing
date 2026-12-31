"""Triangulate nearby 3DBAG LoD 2.2 structures. Two main track buildings use hand-modelled replacements."""
from bag import *
import mapbox_earcut as earcut,struct
def polygon(rings):
 verts=np.concatenate(rings,axis=0)
 a=rings[0];norm=np.cross(a-a[0],np.roll(a,-1,axis=0)-a[0]).sum(0)
 if np.linalg.norm(norm)<.001:return None
 norm=normalize(norm)
 forward=normalize(a[1]-a[0])
 uv=np.stack([(verts-a[0])@forward,(verts-a[0])@np.cross(norm,forward)],1)
 ends=np.cumsum(list(map(len,rings))).astype('uint32')
 faces=earcut.triangulate_float64(uv,ends).reshape(-1,3)
 return verts,faces,norm
def make():
 objects=load();tiles={}
 cnt=0
 for k,d in objects.items():
  if k in ('004757-0','001448-0'):continue
  q=d["mid"]
  if tree.query(q[::2])[0]>465:continue
  cols=[];indices=[];n=0;cnt+=1
  for rings,mat in d["faces"]:
   if mat=="GroundSurface":continue
   out=polygon(rings)
   if out is None:continue
   v,f,norm=out
   if not len(f):continue
   take,f0=np.unique(f.ravel(),return_inverse=True)
   v=v[take].copy()
   bot=d['v'][:,1].min()
   if mat=="WallSurface":v[v[:,1]<bot+.05,1]-=.65
   h=0 if mat=="RoofSurface" else 1+int(d['area']>460)
   if abs(d["x"])<94:h+=3
   c=int(k[:6])%37
   cols.append(np.column_stack([v,np.broadcast_to(norm,v.shape),np.full(len(v),h),np.full(len(v),c)]))
   indices.append(f0+n)
   n+=len(v)
  if not cols:continue
  tile=tuple(np.floor(q[::2]/128).astype('i'))
  tiles.setdefault(tile,[]).append((np.concatenate(cols),np.concatenate(indices)))
 dest=[]
 for (x,z),parts in tiles.items():
  shift=np.array([128*x-62,0,128*z-62])
  delta=np.cumsum([0]+[len(a) for a,f in parts])
  f=np.concatenate([b+delta[i] for i,(a,b) in enumerate(parts)]).astype('<u2')
  a=np.concatenate([v for v,f0 in parts])
  qp=np.rint((a[:,:3]-shift)*[250,2000,250])
  assert qp.min()>=0 and qp.max()<65536,(x,z,qp.min(),qp.max())
  u=np.zeros((len(a),12),'u1');u[:,:6]=qp.astype('<u2').view('u1')
  u[:,6:9]=np.rint(a[:,3:6]*127).astype('i1').view('u1')
  u[:,9:11]=a[:,6:].astype('u1')
  dest += [struct.pack('<iiII',int(shift[0]),int(shift[2]),len(u),len(f)),u.tobytes(),f.tobytes()]
 Path('cache/city.bin').write_bytes(b''.join(dest))
 print(cnt,'structures across',len(tiles),'tiles')
if __name__=='__main__':make()

