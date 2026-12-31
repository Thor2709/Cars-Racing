"""Register the FIA circuit diagram to the laser centreline. A station inferred from
a schematic marker is a design anchor for the event, never an as-built measurement."""
import fitz
from field import *
import json
from scipy.optimize import least_squares
def curve(pdf):
 # Read triangles comprising the light-grey strip of track. Adjacent opposite edges
 # are 4.56pt apart, projected from the two sides of CAD's ribbon.
 tris=[]
 for v in pdf.get_drawings():
  if v['fill'] and abs(v['fill'][0]-.8629)<.0008 and len(v['items'])==2:
   a,b=v['items']
   if a[0]=='l' and b[0]=='l':tris.append(np.array([a[1],a[2],b[2]]))
 tri=np.stack(tris)
 xyz=np.concatenate([tri,np.roll(tri,1,axis=1)],-1).reshape(-1,4)
 d=np.linalg.norm(xyz[:,:2]-xyz[:,2:],axis=1)
 ok=(d>4.48)&(d<4.71)
 q=xyz[ok]
 return (q[:,:2]+q[:,2:])*.5
def rot(a):
 return np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]])
def solve(pth):
 off=p[0]
 dst=cKDTree(pth)
 def loss(v):
  xy=((pth-v[:2])@rot(-v[2]))/v[3]+off
  d,idx=tree.query(xy)
  q=p[idx]
  dist=np.sum((xy-q)*r[idx],1)
  return dist
 v=least_squares(loss,[124.,429.8,-.033,.494],max_nfev=90,loss='soft_l1',f_scale=4.).x
 print('Tie centre, rotation and scale',v,'residuals',np.percentile(np.abs(loss(v)),[50,90,99,100]))
 def map(paper):return (paper-v[:2])@rot(-v[2])/v[3]+off
 return map
def read():
 doc=fitz.open('../refs/circuits.pdf')
 pdf=doc[1]
 c=curve(pdf)
 f=solve(c)
 words=pdf.get_text('words')
 markers={}
 for u in words:
  key=u[4]
  if key[0]=='M' and key[1].isdigit() and key!='M22':
   markers[key]=(np.array(u[:2])+u[2:4])*.5
 a=words.index(next(v for v in words if v[4]=='18'))
 for u in words[a:a+17]:
  if u[4].isdigit():
   markers['L'+u[4]]=(np.array(u[:2])+u[2:4])*.5
 markers.update({'L9':[558,474.8],'A1':[433.6,483],'A2':[131.2,696.2],'D1':[473.1,523.8],'D2':[163.4,551.4],'S1':[438.2,430.0],'S2':[280.36,505.93],'speed':[162.1,329.69]})
 for name,pos in sorted(markers.items(),key=lambda kv:float(station(f(np.array(kv[1])))[0])):
  q=f(np.array(pos))
  t,x=station(q)
  print('%6s %6.1f %+5.1f'%(name,t,x))
 a=np.array([*markers.values()])
 return markers
if __name__=='__main__':read()

