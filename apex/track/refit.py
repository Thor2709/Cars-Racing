from edges import *
from scipy.signal import savgol_filter as poly
from scipy.interpolate import CubicSpline
def smooth(v,n=41):
 return poly(v,n,3,axis=0,mode="wrap")
def arclength(p):
 return np.r_[0,np.linalg.norm(np.roll(p,-1,0)-p,axis=1).cumsum()]
def constant(p,n):
 s=arclength(p)
 return CubicSpline(s,np.vstack([p,p[0]]),bc_type='periodic')(np.arange(n)*s[-1]/n)
def refit(p,a):
 c,r=pathline(p,(np.arange(len(a))+.4167)/len(a))
 mid=c+r*a.mean(1)[:,None]
 return constant(smooth(constant(smooth(mid,35),len(a)),41),len(a))
def refine(p,img):
 pic=ribbon(img,p,np.arange(49152)/49152,np.arange(-320,320)*.08)
 sc=scores(pic)
 # Second iteration rejects unrelated markings further than a car's width from the new edge.
 d=(np.arange(462)+122-320)*.08
 penalty=np.maximum(abs(d[None,:]-np.array([[-6],[6]]))-1.61,0)**2*.16
 sc-=penalty.ravel()
 sc.tofile('cache/edges2.f32')
 subprocess.check_call(['cache/lines','2'])
 xy=np.fromfile('cache/pair2.bin','i').reshape(-1,2)
 a=(xy-320)*.08
 np.save('cache/fitted2.npy',a)
 np.save('cache/unroll2.npy',pic)
 print('width',np.percentile(a[:,1]-a[:,0],[0,1,5,25,50,75,90,99,100]),'centres',np.percentile(a.mean(1),[0,10,50,90,100]))
 chart('iteration',pic[:,160:480],np.repeat(a,6,axis=0).T,step=4,width=1536,scale=1/.32)
 return refit(p,a)
if __name__=='__main__':
 _,p=approx()
 z=refit(p,np.load("cache/fitted.npy"))
 print('pass 1',arclength(z)[-1],flush=True);np.save('cache/line1.npy',z)
 img=aerial()
 z=refine(z,img)
 print('pass 2',arclength(z)[-1],flush=True);np.save('cache/line2.npy',z)

