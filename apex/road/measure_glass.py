"""Back-project photographed glass corners to the side-window surface.
These are estimates with perspective and depth uncertainty. Use the side
elevation and the opposite view to resolve inconsistent and hidden corners.
"""
from body import Body
from checkview import *
from scipy.optimize import least_squares
def image(b,points,c):
 xy=points.reshape(-1,3)
 return project((xy[:,::-1]-[0.,0.,b.axis])*[-.001,.001,-.001],c)
def inverse(b,c,points,side):
 target=np.array(points)
 sign=np.sign(c[0])
 def curve(uv):
  if side:return b.pane_side(uv[0],uv[1],sign)
  return b.roof_skin(uv[0],uv[1])
 def residual(uv):
  return (image(b,curve(uv.reshape(2,-1)),c)-target).ravel()
 if side:
  origin=np.tile([[b.axis],[1040]],(1,len(target)))
  bounds=np.repeat([[b.roofStart,715.],[b.roofEnd,b.H]],len(target),axis=1)
 else:
  forward=abs(c[0])<90
  origin=np.tile([[b.wind[:2].mean() if forward else b.wind[2:].mean()],[0.]],(1,len(target)))
  bounds=np.repeat([[b.roofStart if forward else b.axis,-1.],[b.axis+90 if forward else b.roofEnd,1.]],len(target),axis=1)
 fit=least_squares(residual,origin.ravel(),bounds=tuple(bounds),max_nfev=80,ftol=.00001)
 uv=fit.x.reshape(2,-1)
 return uv.T,np.linalg.norm(residual(fit.x).reshape(-1,2),axis=1)
if __name__=='__main__':
 cams=json.loads(lenses.read_text())
 for i in list(map(int,sys.argv[1:])) or range(8,15):
  c=cams[i-8]['sampleCamera']
  b=Body(i)
  print(i,'curves',b.wind.round(),b.rail0,b.rail1,'limits',round(b.roofStart),round(b.roofEnd),flush=True)
  ob=items[i-8]
  for q,raw in zip(ob['glass'],b.windows):
   uv,d=inverse(b,c,q,True)
   print(' old',raw.round().astype(int).tolist())
   print(' new',uv.round().astype(int).tolist(),round(d.mean(),2))
  uv,d=inverse(b,c,ob['screen'],False)
  print(' wind',np.rint(uv*[1,100]).astype(int).tolist(),round(d.mean(),2))

