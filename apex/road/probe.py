"""Inspect the triangles hit by an image coordinate of a fixed study.
Usage: python probe.py draft 12 Oblique 800 410,254 462,253
"""
from progression import *
def hits(stage,i,key,width,taps):
 d,att=decode(root/stage/f'{i}.glb')
 cam=angles(i)[key];yaw,pitch,roll=np.deg2rad(cam[:3])
 result=[[]for q in taps]
 for name,m,v,n,f in batches(d,att):
  points=v*[-.001,.001,-.001];screen=project(points,cam)*(width/500.)
  depth=((points[:,2]*np.cos(yaw)-points[:,0]*np.sin(yaw))*np.cos(pitch)+(points[:,1]-.85)*np.sin(pitch))
  a,b,c=screen[f].transpose(1,0,2)
  def cross(a,b):return a[:,0]*b[:,1]-a[:,1]*b[:,0]
  area=cross(b-a,c-a);good=np.abs(area)>.000001
  area[~good]=1
  for p,t in enumerate(taps):
   u=cross(t-a,c-a)/area;w=cross(b-a,t-a)/area
   ix=np.where(good&(u>=0)&(w>=0)&(u+w<=1))[0]
   for k in ix:
    bary=np.asarray([1.-u[k]-w[k],u[k],w[k]])/(cam[3]-depth[f[k]])
    bary/=bary.sum()
    h=bary@v[f[k]];normal=bary@n[f[k]]
    result[p].append((-float(bary@depth[f[k]]),name,m,k,np.rint(h).astype(int).tolist(),np.round(normal,2).tolist(),np.ptp(v[f[k]],0).round().astype(int).tolist()))
 for t,items in zip(taps,result):
  print(t,[(q[1],q[2],int(q[3]),*q[4:])for q in sorted(items)[:int(os.getenv('HITS',1))]])
if __name__=='__main__':
 hits(sys.argv[1],int(sys.argv[2]),sys.argv[3],float(sys.argv[4]),[list(map(float,s.split(','))) for s in sys.argv[5:]])
