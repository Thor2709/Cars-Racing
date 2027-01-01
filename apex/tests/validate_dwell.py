"""Numerical crosscheck of the JavaScript dynamic steering test.
Usage: python validate_dwell.py dwell.json verification.json
Requires SciPy and NumPy. Uses only logged vehicle states.
"""
import json,sys
import numpy as np
from scipy.signal import butter,sosfiltfilt
from scipy.integrate import trapezoid
def check(filename):
 data=json.load(open(filename))
 hz=data["hz"]
 sos=butter(6,6,output="sos",fs=hz)
 stats={'r':0.,'accel':0.,'disp':0.,'one':0.,'late':0.}
 n=0;ends=0;seen=0;worst=0;cross=0
 for car in data["groups"]:
  pairs={}
  for q in car['seq']:
   seen+=1
   if q["slip"]>=30:ends+=1
   if q['slip']>=30 and q['meet']:cross+=1
   k=q['amp'],q['aids']
   if q['sign']==1:pairs[k]=q
   else:
    o=pairs[k]
    worst=max(worst,abs(o['disp']-q['disp']))
   if not q.get('trace'):continue
   n+=1
   a=np.array(q['trace']).T
   t=a[0];u=a[1];step=np.arange(len(t))/hz-1.5
   assert np.max(abs(step-t))<.00001
   f=sosfiltfilt(sos,a[2:4],padtype='even',padlen=90)
   f-=f[:,int(.36*hz):int(1.36*hz)].mean(axis=1,keepdims=True)
   for x,y,key in zip(f,a[4:6],['r','accel']):
    stats[key]=max(stats[key],float(np.max(abs(x-y))))
   begin=q['bos'];stop=q['cos']
   time=np.r_[begin,step[(step>begin)&(step<begin+1.07)],begin+1.07]
   # Independent sampling of the integration grid.
   disp=trapezoid(np.interp(time,step,f[1])*(begin+1.07-time),time)
   stats['disp']=max(stats['disp'],float(abs(disp-q['disp'])))
   for dt,z,key in [(1.,'yaw1','one'),(1.75,'yaw175','late')]:
    stats[key]=max(stats[key],float(abs(np.interp(stop+dt,step,f[0])-q[z])))
 assert stats['r']<.0001 and stats['accel']<.0001
 assert stats['one']<.002 and stats['late']<.002 and stats['disp']<.003
 return dict(sha256=data['sha256'],total=seen,curves=n,maxDisagreement=stats,largestMirroredDisplacementDifferenceM=worst,largeSlides=ends,yawPassWithLargeSlide=cross)
if __name__=='__main__':
 result=check(sys.argv[1]);print(result)
 if len(sys.argv)>2:open(sys.argv[2],'w').write(json.dumps(result,indent=2)+'\n')
