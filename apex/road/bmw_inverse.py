"""Where the hand-marked points intersect the current side skin.
These are an inverse projection with an assumed camera and assumed
curvature, never measurements in millimetres of a physical vehicle.
"""
from newview import *
from body import Body
def solve(b,tag,cam,trace):
 side=np.sign(cam[0])
 def predict(t):
  pts=b.pane_side(*t.T,side,-5.2)
  return project((pts-b.origins['Shell'])[:,[2,1,0]]*[-.001,.001,-.001],cam)
 n=list(map(len,trace))
 obs=np.float64(sum(trace,[]))
 t=np.tile([2800.,1160.],(len(obs),1))
 for _ in range(9):
  img=predict(t)
  jac=np.stack([predict(t+o)-img for o in np.eye(2)],2)
  t+=np.linalg.solve(jac,(obs-img)[...,None])[...,0]
 assert np.max(np.abs(predict(t)-obs))<1.e-5
 return [r.round(2).tolist() for r in np.split(t,np.cumsum(n)[:-1])]
def main():
 b=Body(14,2)
 result=[]
 for k in 'abepqrs':
  tag='bm'+k
  ob,=json.loads((root/(tag+'.json')).read_text())
  cam=json.loads((root/(tag+'-lenses.json')).read_text())['14']['camera']
  g=solve(b,tag,cam,ob['glass'])
  print(tag,*[np.int32(p).tolist() for p in g])
  result.append(dict(study=tag,photo=ob['ref'],points=g))
 data=dict(note='Conditional crossing points on the 05 side surface in mm from front bumper and ground. Original vertex order. Includes perspective and tracing uncertainty. Use for estimating where panels intersect, never as a physical survey.',views=result)
 (root.parent/'docs/BMWIntersections.json').write_text(json.dumps(data,indent=1)+'\n')
if __name__=='__main__':main()
