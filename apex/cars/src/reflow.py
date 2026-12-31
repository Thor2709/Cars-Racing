"""Repair the ventral nose around the old opening with a continuous, paint-carrying patch."""
from form import *
from scipy.spatial import Delaunay
def extract(item,debug=False):
 m,w,v,n,t,f=item
 x,y,z=v[f].mean(1).T
 u,b=t[f].mean(1).T
 # Keep the original rolled leading edge. Retire the mouth cavity and its black flat cards.
 region=(abs(x-.021)<.666)&(y<.529)&(y>.233)&(z>2.028)&(u>.209)&(u<.452)&(b<-.839)
 hide=(u>.608)&(y<.597)&(z>2.178)&(abs(x)<.611)
 def borders(f):
  a=f[:,[0,1,1,2,2,0]].reshape(-1,2)
  a.sort(1)
  a,c=np.unique(a,axis=0,return_counts=True)
  return a[c==1]
 bd=borders(f[region])
 from scipy.sparse import coo_matrix
 from scipy.sparse.csgraph import connected_components
 G=coo_matrix((np.ones(len(bd)),bd.T),shape=(len(v),len(v)))
 count,comp=connected_components(G,directed=False)
 sets=np.unique(comp[bd[:,0]],return_counts=True)
 for l in np.argsort(-sets[1])[:8]:
  I=np.flatnonzero(comp==sets[0][l])
  if debug:print(len(I),fmt(v[I].min(0)),fmt(v[I].max(0)),fmt(t[I].min(0)),fmt(t[I].max(0)))
 I=np.flatnonzero(comp==sets[0][np.argmax(sets[1])])
 e=bd[np.isin(bd[:,0],I)]
 ix,cnt=np.unique(e,return_counts=True)
 if debug:print("outline",len(I),'corners',ix[cnt!=2],fmt(t[ix[cnt!=2]].reshape(-1)))
 if debug:
  a=np.zeros((630,1600,3),np.uint8)+29
  for j,k in bd:
   p=(v[[j,k],:2]-[0,.35])*[990,-1360]+[790,315]
   cv2.line(a,*p.astype(int),[80,187,247],1,cv2.LINE_AA)
  cv2.imwrite('tmp/bd.jpg',a)
 return I,e,region|hide
if __name__=='__main__':
 from sculpt import sculpt
 item=next(t for t in sculpt(7,1024) if t[0]==1)
 extract(item,True)

