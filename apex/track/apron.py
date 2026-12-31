"""Export the first rail intersection, ground material and collision heights for the run-offs.
Coarse far samples are intended for off-track recovery. They are not replacement survey data."""
from safety import *
from scipy.interpolate import LinearNDInterpolator
from scipy.ndimage import minimum_filter1d
import shapely as sh
M=np.array([.117,.35,.7,1.1,1.55,2.1,2.8,3.6,4.5,5.6,6.9,8.5,10.3,12.5,15.,18.,21.,24.5,28.,32.,36.,41.,47.,54.,60.])
def limit(sign):
 targets=[]
 for k in [-1,1]:
  q,d=wall(k)
  targets.append(sh.linestrings(np.stack([q,np.roll(q,1,0)],1)))
 lane=marks2=np.array([[189,7.07],[243,7.14],[252,7.43],[269,8.56],[292,9.89],[306,10.03],[317,9.08],[323,8.29]])
 t=np.arange(189,324);q=point(t,np.interp(t,*lane.T))
 targets.append(sh.linestrings(np.stack([q[:-1],q[1:]],1)))
 lines=np.concatenate(targets)
 test=sh.linestrings(np.stack([p,p+sign*r*68.],1))
 i,j=sh.STRtree(lines).query(test,predicate='intersects')
 xz=sh.get_coordinates(sh.intersection(test[i],lines[j]))
 length=np.linalg.norm(xz-p[i],axis=1)
 clearance=np.full(len(p),54.)
 np.minimum.at(clearance,i,length)
 # Limit extrapolation only on the inside of curves, before curvilinear coordinates fold over.
 safe=np.minimum(clearance,.66/np.maximum(0.001,sign*road[:,4]))
 near=minimum_filter1d(safe,size=5,mode='wrap')
 smooth=gaussian_filter1d(near,1.15,mode='wrap')
 edge=np.minimum.reduce([safe,near+.171,smooth])-.148
 assert np.min(edge)>3.92
 print('Wall reach',sign,'measured min/median/max',np.round(np.percentile(clearance,[0,50,100]),3),'guard minima',edge.min())
 return edge
def main():
 mesh=np.load('cache/land.npz')
 v=mesh['v'];tin=LinearNDInterpolator(v[:,::2],v[:,1])
 records=np.zeros((N,2,2+3*len(M)),np.uint8)
 field=arr('field')
 for j,sign in enumerate([-1,1]):
  pos=sign*(road[:,5:6]+M[None,:])
  q=p[:,None]+r[:,None]*pos[:,:,None]
  y=tin(q)
  assert np.isfinite(y).all()
  cls=sample(field,q)
  d=limit(sign)
  grass=cls[:,:,0]
  sand=cls[:,:,1]
  material=np.where(grass>.45,1,np.where(sand>.53,2,0))
  # Strip out the highlights off the white line and orange kerbs.
  material[M[None,:]<(road[:,9+j,None]+.22)]=0
  if sign>0:
   pit=inside_zone(s,[(3901,451)])
   material[pit,:8]=0
  y=np.rint(1000*y).clip(0,65535).astype('<u2')
  records[:,j,:2]=np.rint(1000*d[:,None]).astype('<u2').view('u1')
  vals=records[:,j,2:].reshape(N,len(M),3)
  vals[:,:,:2]=y[:,:,None].view('u1')
  vals[:,:,2]=material
  print('Material grid count',np.bincount(material.ravel()))
 Path('../build/env/runoff.bin').write_bytes(records.tobytes())
 Path('../build/env/runoff.rs').write_text('const BREAKS:[f32;'+str(len(M))+']='+repr(M.tolist())+';\n')
if __name__=='__main__':main()

