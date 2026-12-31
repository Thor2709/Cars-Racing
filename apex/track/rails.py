"""Locate first roadside barrier from long vertical returns and the spring orthophoto.
This is a centre-of-mass estimate across the visible stack, not the certified crash envelope."""
from field import *
from scipy.ndimage import gaussian_filter,gaussian_filter1d,maximum_filter1d,minimum_filter1d,median_filter
from scipy.interpolate import PchipInterpolator
def measurements(sign):
 offset=np.arange(0.0,91,.25)
 q=p[:,None]+r[:,None]*(sign*(road[:,5:6]+offset))[:,:,None]
 alt=arr('elevation');dtm=terrain()
 relative=alt-dtm
 strength=ramp(relative,.25,.89)*(1+.27*ramp(relative,.94,2.75))
 plus=ramp(arr("hits").astype('f'),1,9)*.131
 a=sample((strength+plus).astype('f'),q)
 h=sample(relative.clip(0,20),q)
 photo=cv2.imread('../../Zandvoort.jpg')
 vis=sample(cv2.cvtColor(photo,cv2.COLOR_BGR2GRAY),q).astype('f')
 shadow=ramp(vis,170,90)
 # Extract local peaks. A dense smooth roof or tree canopy should not swamp a thin run of steel.
 short=gaussian_filter(a,(.64,1.06))
 spread=gaussian_filter(a,(1.,6.4))
 first=np.roll(gaussian_filter(a,(.8,3.52)),8,axis=1)
 jump=(1-np.minimum(first*1.6,1))*.43
 score=short*.75+np.maximum(0,short-spread)*.38+shadow*.25+jump*short
 score[:,0]*=.7
 return np.stack([score,h,shadow],-1).astype('f')
def report(score):
 n,m=score.shape
 w=gaussian_filter1d(score,1.39,axis=0)
 sig=maximum_filter1d(w,10,axis=1)
 match=(w>=sig)&(w>.235)
 return [[float(i/4)for i in np.flatnonzero(row)[:4]] for row in match]
def detect():
 reports=[]
 for sign in (-1,1):
  v=measurements(sign)
  np.save('cache/r%d.npy'%sign,v)
  reports.append(report(v[:,:,0]))
 with open('cache/rails.txt','w')as out:
  for i in range(0,4256,10):
   a,b=[d[round(i/ds)] for d in reports]
   def cols(l):return ' '.join('%g'%round(f,1) for f in l[:3])
   print('%d %s|%s'%(i,cols(a),cols(b)),file=out)
if __name__=="__main__":detect()

