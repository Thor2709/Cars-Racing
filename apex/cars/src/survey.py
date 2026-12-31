from shape import *
from scipy.spatial.transform import Rotation
def raw(i,p=None):
 if p is None:p=json.load(open(f'fit/{i}.json'))['p']
 for m,w,v,n,uv,f in items(i):
  if i==5 and w:
   U=v-v.mean(0);axis=np.linalg.eigh(U.T@U)[1][:,0]
   A=Rotation.from_euler("y",np.arctan2(axis[2],axis[0])).as_matrix()
   mid=(v.max(0)+v.min(0))/2
   v=(v-mid)@A.T+mid;n=n@A.T
  v=morph(i,v,w,p)
  yield m,w,v,n,uv,f
def chunks(v,f):
 _,idx=np.unique(v.round(4),axis=0,return_inverse=True);t=idx[f]
 num,labels=connected_components(coo_matrix((np.ones(f.size),(t.flatten(),t[:,[1,2,0]].flatten())),shape=(idx.max()+1,)*2),directed=False)
 for k in range(num):
  faces=np.flatnonzero(labels[t[:,0]]==k)
  yield k,faces,np.unique(f[faces])
def fmt(v):return ' '.join('%6.3f'%a for a in v)
if __name__=='__main__':
 for i in range(8):
  with open(f'tmp/chunks{i}','w') as out:
   for m,w,v,n,uv,f in raw(i):
    if w>2:continue
    print(i,m,w,fmt(v.min(0)),fmt(v.max(0)),len(f))
    for k,faces,j in chunks(v,f):
     X=v[j];le=X.min(0);hi=X.max(0)
     print(f'{m}/{w} {k:3d} {len(faces):4d}',fmt((le+hi)*.5),'|',fmt(hi-le),'|',fmt(uv[j].mean(0)),file=out)
