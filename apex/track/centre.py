"""Reconcile both edge traces with the tarred track, not the pit exit or the chicane escape lane."""
from refit import *
from scipy.spatial import cKDTree
from scipy.interpolate import PchipInterpolator
def fair(x,b):
 # zero second moment, so smoothing a tight radius does not move its centreline inwards
 return 2*along(x,b)-along(x,b*np.sqrt(2))
def centre():
 base=np.load("cache/line1.npy");edges=np.load("cache/fitted2.npy");N=len(base)
 u=np.arange(N)*6+2.5
 start,normal=pathline(base,u/49152)
 # Tarzan. Marking and kerb to the outside of the pit-exit median.
 t1=np.array([[3720,0],[3885,0],[3990,1.06],[4090,1.54],[4250,2.1],[4390,2.77],[4550,2.86],[4725,2.45],[4870,1.15],[5070,0],[5240,0]])
 edges[:,1]-=np.interp(u,*t1.T)
 center=start+normal*edges.mean(1)[:,None]
 width=np.diff(edges,axis=1).ravel()
 def image2rd(a):return (np.asarray(a)-[470,357])*157/940+[521,1043]
 # Hans Ernst chicane. Local observations in the 8 cm image reprojected in check.py.
 # The short road through the escape lane cuts straight across both edge traces.
 p=np.array([[35640,845,348,15.15],[35735,801,371,15.2],[35830,757,393,15.1],
 [35938,706,421,15.15],[36006,672,438,15.1],[36062,643,452,15.15],
 [36110,616,459,15.1],[36151,592,458,15.07],[36192,566,450,15.03],
 [36230,541,434,14.82],[36274,522,414,14.54],[36308,506,390,14.52],
 [36352,484,351,14.6],[36408,458,306,14.7],[36486,431,270,14.67],
 [36579,391,240,14.58],[36690,339,219,14.47],[36796,286,215,14.14],
 [36893,238,223,13.95],[36990,194,241,13.59],[37084,153,268,13.16],
 [37176,119,310,12.54],[37265,96,353,11.78],[37348,88,408,11.06],
 [37443,89,466,10.4],[37550,96,521,10.25],[37728,104,533,10.15]])
 # Chord-length parameterization is essential at this tight hairpin.
 j0,j1=35640//6,37728//6
 inner=image2rd(p[1:-3,1:3])
 left=center[j0-1];right=center[j1]
 ii=np.vstack((left,inner,right))
 a=arclength(ii)[:-1]
 nodes=np.linspace(0,a[-1],j1-j0+2)[1:-1]
 center[j0:j1]=CubicSpline(a,ii)(nodes)
 width[j0:j1]=np.interp(nodes,a,np.r_[width[j0-1],p[1:-3,3],width[j1]])
 # Smooth in metric arc length after station realignment.
 s=arclength(center)
 p=constant(center,N)
 g=fair(p,6.7)
 width=np.interp(np.arange(N)*s[-1]/N,s[:-1],width)
 width=fair(width,6.6)
 s=arclength(g)
 # Reference is the white vertical start line, control line 55.8 m before.
 ref=pathline(base,np.array([982/49152]))[0][0]
 check=pathline(base,np.array([337/49152]))[0][0]
 R=CubicSpline(s,np.vstack([g,g[0]]),bc_type='periodic')
 def closest(point):
  h=np.argmin(np.linalg.norm(g-point,axis=1))
  t=s[h]+np.linspace(-.56,.56,279)
  return t[np.argmin(np.linalg.norm(R(t)-point,axis=1))]
 s0=closest(ref);s1=closest(check)
 print('flat lap',s[-1],'s0',s0,'control line delta',s1-s0,'start',R(s0))
 stations=np.arange(N)*s[-1]/N+s0
 D=R(stations);hw=np.interp(stations,s[:-1],width/2,period=s[-1])
 print('road width',np.percentile(hw*2,[0,1,5,50,95,99,100]))
 np.savez('cache/centre.npz',p=D,half=hw,arc=s[-1],start=s0,finish=s1-s0)
 return D,hw
if __name__=='__main__':
 p,w=centre()
 from check import compare
 img=aerial()
 compare(img,p,np.stack([-w,w],1),[('T11',521,1043,157),('T01',550,559,151),('T07',1193,925,154),('T03',459,899,162)])
 local_u=np.arange(-320,320)*.08
 pic=ribbon(img,p,np.arange(49152)/49152,local_u)
 np.save('cache/survey.npy',pic)
 chart('limits',pic,np.repeat(np.array([-w,w]),6,axis=1),step=8,width=1536,scale=1/.64)

