"""Check temporary stands and GA admission extents against the operator's 2026 visitor plan.
This is a diagram. Heights, widths, clearance and final positions come from an independent fit."""
from field import *
import fitz
from scipy.optimize import least_squares
def rot(a):
 return np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]])
class Venue:
 def __init__(self):
  doc=fitz.open('../refs/venue.pdf')
  self.scale=2260/doc[0].rect.width
  self.draw=doc[0].get_drawings()
  x=self.path(170)
  def apply(a,x):
   return (x@rot(a[2]))*a[3]+a[:2]
  def residual(a):
   q=apply(a,x)
   pick=tree.query(q)[1]
   return ((q-p[pick])*r[pick]).sum(1)
  self.params=least_squares(residual,[182,392,0.,1.],loss="soft_l1",f_scale=3.).x
  self.unmap=lambda x:apply(self.params,x)
 def path(self,j):
  pts=[]
  for x in self.draw[j]['items']:
   if x[0]=='l':
    a,b=np.array(x[1]),np.array(x[2]);t=np.linspace(0,1,int(np.linalg.norm(b-a)*self.scale)+2)[:,None]
    pts.append(a+t*(b-a))
   if x[0]=='c':
    a,b,c,d=np.array(x[1:])
    t=np.linspace(0,1,int((np.linalg.norm(a-b)+np.linalg.norm(b-c)+np.linalg.norm(c-d))*self.scale)+3)[:,None]
    u=1-t
    pts.append(a*u**3+3*b*t*u*u+3*c*t*t*u+d*t**3)
  return np.concatenate(pts)*self.scale-np.array([1120,176])
 def poly(self,j):return self.unmap(self.path(j))
 def inspect(self):
  print('registration',self.params,np.percentile(tree.query(self.poly(170))[0],[50,80,95,100]))
  for k in [214,215,217,219,221,224,226,228,230,232,234,236,238,240,243,245]:
   c=np.array([x[1] for x in self.draw[k]['items']])
   a=self.unmap(c*self.scale-np.array([1120,176]))
   t,x=station(a.mean(0))
   print('Block',k,'station',round((float(t)+380)%L-380,1),'offset',round(float(x),1),'extent',np.linalg.norm(np.diff(a,axis=0),axis=1).round(1),'east,south',a.mean(0).round(1))
  q=self.poly(383)
  t,x=station(q)
  for j in np.arange(412,2450,100):
   k=np.argmin(abs(t-j))
   print('%4d %4d %5.1f'%(j,t[k],x[k]))
  q=self.poly(384)
  t,x=station(q)
  print('GA2',t.min(),t.max(),x.min(),x.max(),q.min(0),q.max(0))
if __name__=='__main__':Venue().inspect()

