from form import *
from sculpt import sculpt
import sys
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
def split(v,f):
 i,j,k=f.T
 G=csr_matrix((np.ones(3*len(i)),(np.r_[i,j,k],np.r_[j,k,i])),shape=(len(v),len(v)))
 _,c=connected_components(G,directed=False)
 a,count=np.unique(c[i],return_counts=True)
 return [c[i]==k for k in a[np.argsort(-count)]]
if __name__=='__main__':
 for i in map(int,sys.argv[1:]):
  m,w,v,n,t,f=next(item for item in sculpt(i,1024)if item[0]==[3,3,3,0,0,0,0,1][i]and item[1]==0)
  np.set_printoptions(suppress=True,precision=3)
  x,y,z=v[f].mean(1).T
  mask=((abs(x)<.612)&(z>[1.96,1.664,1.74,1.8,2,1.66][i])&(y<[.533,.735,.712,.67,.8,.579][i])&(y>[.15,.26,.21,.227,.31,.257][i]))
  sides=split(v,f[mask])
  print(i)
  for j,k in enumerate(sides[:12]):
   jx=np.unique(f[mask][k])
   q=v[jx];a=t[jx]
   print(len(jx),fmt(q.min(0)),fmt(q.max(0)),fmt(a.min(0)),fmt(a.max(0)))
  s=Surface(v,f,2,1,box=(-.88,.1,1.76,.654))
  for H in np.arange(.2,.75,.065):
   print('%.2f'%H,s.sample(np.arange(0,.8,.1),H))

