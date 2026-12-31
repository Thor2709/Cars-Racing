"""Check surface cuts under the locked lens before the slower export check.
Works directly in panel coordinates. Keep this estimate separate from the
final raster test on triangles. The two disagree around rolled glass.
"""
from measure_glass import *
import upper
from scipy.optimize import minimize
def check(slot,adjust=False):
 b=Body(slot)
 c=json.loads(lenses.read_text())[slot-8]['sampleCamera']
 ob=items[slot-8];q=np.array(ob['screen'])
 first=abs(c[0])<90
 current=np.asarray(upper.openings[slot][int(not first)])
 sample=Image.new('L',(3200,2800))
 from PIL import ImageDraw
 ImageDraw.Draw(sample).polygon([tuple(t) for t in np.rint(q*4).astype(int)],1)
 yy,xx=np.where(np.asarray(sample))
 off=np.array([np.min(xx),np.min(yy)])-195;bound=np.array([np.max(xx),np.max(yy)])+195
 target=np.asarray(sample)[max(0,off[1]):bound[1],max(0,off[0]):bound[0]].copy()
 off=np.maximum(off,0)
 def area(u,show=False):
  x,v=upper.screen(u).T
  path=image(b,b.roof_skin(x,v/600.,-2.7),c)
  pix=np.int32(np.rint(path*4)-off)
  mask=np.zeros_like(target)
  cv2.fillPoly(mask,[pix],1)
  score=float(np.sum(target&mask)/np.sum(target|mask))
  if show:
   pts=np.array([0,len(path)//4,len(path)//2,3*len(path)//4])
   print(slot,'projected',round(score,3),np.round(u,3).tolist(),np.round(path[pts],1).tolist(),flush=True)
  return score
 area(current,True)
 if not adjust:return
 r=np.array([95,113,.12,.12,65.,65.,38.])
 lo=np.maximum([b.roofStart+14,current[1]-118,.597,.597,-18,-120,22],current-r*1.18)
 hi=np.minimum([current[0]+118,b.roofEnd-14,.987,.982,124,37,144],current+r*1.18)
 def score(x):
  u=current+x*r
  return 1.-area(u)+.003*np.dot(x,x)+.3*max(0.,abs(u[2]-u[3])-.106)**2
 ret=minimize(score,np.clip(np.zeros(7),(lo-current)/r,(hi-current)/r),bounds=list(zip((lo-current)/r,(hi-current)/r)),method='Powell',options=dict(xtol=.014,ftol=.00044,maxiter=6))
 area(current+ret.x*r,True)
if __name__=='__main__':
 for slot in list(map(int,[k for k in sys.argv[1:] if k.isdigit()])) or range(8,15):
  check(slot,'--compare' in sys.argv)

