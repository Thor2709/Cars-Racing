"""Estimate symmetric lamp coordinates before rebuilding the housing.
The camera masks are evidence. Resolve depth and partial occlusions using
the side elevation and other views. This script never modifies a mesh.
"""
from lightcheck import *
from scipy.optimize import least_squares
def suggest(slot,stage='draft'):
 marks=json.loads((root/'lamps.json').read_text())[slot-8]
 rig=lamps(slot,stage)
 cams=camera_pair(slot)
 b=Trace(slot)
 for key in ['lamps','stops']:
  side=key=='lamps'
  views=[(c,np.array(marks[k]))for k,c in zip(('primary','oblique'),cams) if (abs(c[0])<90)==side]
  if not views:continue
  sets=rig[key]
  radii=sorted(np.unique(np.round(abs(sets[:,0])*1000,0)))
  members=[sets[np.argmin(abs(sets[:,0]-.001*u))]for u in radii]
  nominal=np.array([[p[2]*-1000+b.axis,p[1]*1000,-p[0]*1000]for p in members])
  def errors(v,prior=True):
   p=v.reshape(-1,3)
   world=(p[:,::-1]-[0.,0.,b.axis])*[.001,.001,-.001]
   world=np.vstack([world,world*[-1.,1.,1.]])
   values=[]
   for c,goal in views:
    px=project(world,c)
    order=np.argsort(px[:,0])
    if len(goal)==1:order=[np.argmin(world[:,0])]
    values.extend((px[order]-goal).ravel())
   if prior:values.extend(((p-nominal)*[.065,.033,.047]).ravel())
   return np.array(values)
  w=least_squares(errors,nominal.ravel(),max_nfev=35)
  print(slot,key,nominal.round().astype(int).tolist(),'guide',w.x.reshape(-1,3).round().astype(int).tolist(),np.rint(errors(w.x,False)).astype(int).tolist(),flush=True)
if __name__=='__main__':
 for i in list(map(int,sys.argv[1:]))or range(8,15):suggest(i)

