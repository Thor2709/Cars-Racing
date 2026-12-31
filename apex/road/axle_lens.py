"""Camera with hard wheel-centre constraints and known horizontal field.
The two hub rays remove four degrees of freedom. Solve roll, depth and
the two-dimensional aim exactly at each trial yaw and elevation. Avoid
fitting any body landmark beyond the external silhouette. Units are m, px.
"""
import math
import numpy as np
from scipy.optimize import least_squares

def solve(centres,hubs,yaw,pitch,f,principal):
 # A and B are the hub coordinates before roll. A fixed pair of rays
 # satisfies f R (B-A) = (b-a)*distance - (b*Zb - a*Za), in image axes.
 a,b=map(math.radians,[yaw,pitch]);cs,sn=math.cos(a),math.sin(a)
 x,y,z=np.asarray(centres,float).T
 Y=y-.85
 X,Z=x*cs+z*sn,z*cs-x*sn
 c,s=math.cos(b),math.sin(b)
 V,W=Z*s-Y*c,Z*c+Y*s
 h=np.array(hubs,float)-principal
 delta=h[1]-h[0];d2=float(delta@delta)
 if d2<1.e-8 or f<=0:raise ValueError('Distinct wheel observations and positive focal length required')
 shift=h[1]*W[1]-h[0]*W[0]
 dx,dy=X[1]-X[0],V[1]-V[0]
 parallel=float(shift@delta)/d2
 normal=shift-parallel*delta
 square=(f*f*(dx*dx+dy*dy)-float(normal@normal))/d2
 if square<=1.e-8:raise ValueError('Ray separation is inconsistent with the assumed pose')
 D=parallel+math.sqrt(square)
 if D<=max(.15,W.max()):raise ValueError('Wheel centre behind lens')
 residual=delta*D-shift
 r=math.atan2(dx*residual[1]-dy*residual[0],dx*residual[0]+dy*residual[1])
 C,S=math.cos(r),math.sin(r)
 aim=principal+(h[0]*(D-W[0])-f*np.array([X[0]*C-V[0]*S,X[0]*S+V[0]*C]))/D
 return np.array([yaw,pitch,math.degrees(r),D,f/D,*aim,*principal])

def calibrate_wheels(ob,shapes):
 from newview import ConvexHull,eye_height,project
 meta=ob['optics']
 f=meta['focalMm']*ob['width']/meta['sensorWidthMm']*meta.get('crop',1.)
 pupil=np.array(meta.get('principal',[ob['width']*.5,ob['height']*.5]))
 yaw,pitch=ob['yaw'],ob['pitch']
 centres=shapes[0].centres(yaw)
 for sh in shapes[1:]:np.testing.assert_allclose(sh.centres(yaw),centres,atol=1e-7)
 hubs=np.asarray(ob['hubs'])
 angle=np.linspace(0,2*np.pi,60,endpoint=False)
 ray=np.stack([np.cos(angle),np.sin(angle)])
 def support(v):return (v@ray).max(0)
 target=support(np.asarray(ob['perimeter'],float))
 cloud=[]
 for sh in shapes:
  if not hasattr(sh,'hull_for_wheels'):sh.hull_for_wheels=sh.p[::3][ConvexHull(sh.p[::3]).vertices]
  cloud.append(sh.hull_for_wheels)
 clearance=max(np.linalg.norm(q-[0.,.85,0.],axis=1).max()for q in cloud)+.10
 def camera(x):return solve(centres,hubs,*x,f,pupil)
 def cost(x):
  try:c=camera(x)
  except ValueError:return np.full(len(target)+5,400.)
  if c[3]<=clearance:return np.full(len(target)+5,100.+(clearance-c[3])*99.)
  ext=np.mean([support(project(q,c))for q in cloud],axis=0)
  height=eye_height(c)
  return np.r_[ext-target,.8*(x[0]-yaw),.55*(x[1]-pitch),c[2]*3,
        200*min(height-.1,0.),200*max(height-3.8,0.)]
 width=13 if abs(abs(yaw)-90)<10 else 20
 lo=[yaw-width,-15];hi=[yaw+width,32]
 # A low or foreshortened profile can generate multiple local minima.
 starts=[(yaw+u*width,pitch+v) for u,v in [(0,0),(.45,3),(-.45,-3),(-.6,6),(.6,-4)]]
 fits=[least_squares(cost,np.clip(x,lo,hi),bounds=(lo,hi),loss='soft_l1',f_scale=4,max_nfev=90) for x in starts]
 fit=min((opt for opt in fits if opt.success),key=lambda trial:trial.cost)
 cam=camera(fit.x)
 residual=np.linalg.norm(project(centres,cam)-hubs,axis=1)
 if not (residual.max()<1e-6 and cam[3]>clearance and abs(cam[2])<10):raise ValueError((ob['ref'],cam,residual))
 return dict(ref=ob['ref'],pose='fixed',camera=cam.tolist(),hubErrorPx=np.round(residual,7).tolist(),optics=meta,
             focalPixels=f,eyeHeightM=float(eye_height(cam)),rimTargets=hubs.tolist(),anchors=centres.tolist(),
             method='Two wheel centres fixed by projection. Yaw and elevation fitted to silhouette. Camera uncertainty remains.')

