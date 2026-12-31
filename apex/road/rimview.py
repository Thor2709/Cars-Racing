"""Isolate one unscaled front and rear corner. Use the same two close-up
lenses in production views, looking outboard with steering centred.
"""
from forms import *
from running import Rolling
from transfer import prepare
from glb import export
from match import project
import sys,os,json
def hub_lens(b,j,side,yaw=90.,pitch=1.,margin=.934,dist=15):
 a=side*yaw
 c=[a,pitch,0.,dist,1000.,0.,0.]
 Z=(b.axis-b.axles[j])*.001;X=-(.5*b.track[j]+b.tyres[j][0]*.426)*side*.001
 centre=np.array([X,b.rad[j]*.001,Z])
 point=project(np.array([centre]),c)[0]
 top=project(np.array([centre+[0.,b.rad[j]*.001,0]]),c)[0]
 s=150.*margin/abs(top[1]-point[1])
 return [*c[:4],c[4]*s,*(np.array([250.,150.])-point*s)]
def test(i,dst,full=False):
 b=Forms(i,1+int(full));prepare(b);b.rolling={}
 for j,k in [(1,'FR'),(3,'RR')]:Rolling(b,j,k).build()
 f=dst/(str(i)+'.glb');export(b,f)
 before=Path.cwd()
 try:
  os.chdir(root.parent/'cars')
  sys.path.insert(0,str(root.parent/'cars/src'))
  os.environ['COACHWORK']=str(f)
  from proof import load,draw
  obj,res,pts=load(i,True)
  for j,name in enumerate(('front','rear')):
   c=hub_lens(b,j,1,90. if j==0 else 106.,0 if j==0 else 6.2)
   draw(obj,c,False).save(dst/(str(i)+'-'+name+'.jpg'),quality=96,subsampling=0)
  for r in res:r.release()
 finally:os.chdir(before)
from pathlib import Path
if __name__=='__main__':
 dest=root.parent/'dev/road05'/sys.argv[1]
 dest.mkdir(exist_ok=True,parents=True)
 for slot in map(int,sys.argv[2:]):test(slot,dest,bool(os.getenv('FULL')))

