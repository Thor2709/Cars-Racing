"""Project the actual steering mesh onto the driver's view of the dials.
One unit in the score approximates 1 mm on the gauge face. The independent
in-engine test also checks the remaining geometry and the middle windscreen.
"""
from audit import *
import cv2
radii={8:(53.9,53.9),9:(44.9,53.9),10:(57.9,57.9),11:(56.9,56.9),12:(61.9,61.9),13:(59,59),14:(61,61)}
def prepare(stage,slot):
 doc,att=decode(root/stage/f'{slot}.glb')
 nodes={q['name']:q for q in doc['nodes']}
 actual=lambda n:np.asarray(nodes[n]['translation'])*1000.
 data=nodes['Shell']['extras']['rig']['cockpit']
 eye=np.asarray(data['eye'])*1000.
 centres=np.stack((actual('SpeedHand'),actual('TachHand')))
 normal=np.asarray(data['needleAxis'])
 basis=np.array([[1.,0.,0.],np.cross(normal,[1.,0.,0.])])
 origin=centres.mean(0)
 def project(v):
  w=v-eye
  r=w*((origin-eye)@normal/(w@normal))[:,None]+eye-origin
  return r@basis.T
 face=project(centres)
 wheel=actual('Steering')
 pts=[];tri=[];shift=0
 for node,m,v,n,f in batches(doc,att):
  if node=='Steering':
   pts.append(v)
   tri.append(f+shift);shift+=len(v)
 points=np.vstack(pts)
 triangles=np.vstack(tri)
 angles=np.linspace(0.,2.*np.pi,73)[:-1];arc=np.stack((np.sin(angles),np.cos(angles)),1)
 def test(up=0.,back=0.,span=0.,scale=1.,res=1.,tick=.855):
  pix=np.array([248,151.])*res
  image=np.zeros((int(286*res),int(496*res)),np.uint8)
  vertex=np.rint(project(points+[0,up,back])*res+pix).astype('i')
  # fillPoly with multiple overlapping contours uses an even-odd rule.
  # Overdraw each triangle separately including the edges.
  for t in vertex[triangles]:cv2.fillConvexPoly(image,t,255)
  space=(cv2.distanceTransform(255-image,cv2.DIST_L2,5)-cv2.distanceTransform(image,cv2.DIST_L2,5))/res
  values=[]
  for j,c in enumerate(face):
   center=c+[(-1 if j==0 else 1)*span,0.]
   samples=arc*(radii[slot][j]*scale*tick)+center
   x,y=np.rint(samples*res+pix).astype('i').T
   v=space[y,x];values.append(v)
  a=np.stack(values)
  return [int((a<=0).sum()),round(float(a.min()),2),round(float(np.minimum(a,1.).mean()),2),[int(row.argmin()*5)for row in a]]
 return test
if __name__=='__main__':
 for i in [int(k)for k in sys.argv[2:] if k.isdigit()]or range(8,15):
  check=prepare(sys.argv[1],i)
  print(i,check(res=2),flush=True)
  if '--scan'in sys.argv:
   for span,scale in [(0,1),(-6,.966)] if i==13 else [(0,1)]:
    results=[(check(u,b,span,scale),u,b)for b in range(-40,81,10)for u in range(-30,41,3)]
    hits=sorted(results,key=lambda h:(-h[0][1],-h[0][2],abs(h[1])+abs(h[2])))
    print(i,span,scale,hits[:4],flush=True)

