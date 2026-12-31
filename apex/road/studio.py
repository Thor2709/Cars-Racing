"""Camera-matched stills and native orbit and detail views.
One lens table serves both meshes. Run from the road directory.
"""
from audit import *
import os,time,math
os.chdir(root.parent/'cars')
sys.path.insert(0,str(root.parent/'cars/src'))
from proof import load,draw,project3,W,H
def capture(i,stage,review=False):
 start=time.time()
 meta=json.loads((root/'matches'/f'{i}.json').read_text())
 b=Trace(i)
 out=(root.parent/'show'/'real'/str(i) if review else root.parent/'dev'/'coach'/str(i))
 out.mkdir(exist_ok=True,parents=True)
 ar=[]
 for kind in ['first',stage]:
  os.environ['COACHWORK']=str(root/kind/f'{i}.glb')
  ar.append(load(i,True))
 geo=np.vstack([a[2][::2] for a in ar])
 cameras={}
 def angle(yaw,el,margin=.904,dist=12.7):
  base=[yaw,el,0,dist];p=project3(geo,[*base,1,0,0])
  s=min(np.array([500,300])/np.ptp(p,0))*margin
  return [*base,s,*([250,150]-(p.max(0)+p.min(0))*s*.5)]
 def detail(yaw,el,focus,span):
  base=[yaw,el,0,11.4,500./span]
  q=project3(np.array([focus]),[*base,0,0])[0]
  return [*base,*([250,150]-q)]
 def save(key,c):
  cameras[key]=c
  for label,(obj,res,points) in zip(['Original','Current'],ar):
   d=out/label;d.mkdir(exist_ok=True)
   dest=d/f'{key}.jpg'
   if dest.exists() and review:continue
   img=draw(obj,c,True)
   tmp=d/f'{key}.pending.jpg'
   img.save(tmp,quality=95,subsampling=0)
   os.replace(tmp,dest)
 save('Photo',meta['camera'])
 if review:
  assert W==3840 and H==2304
  for a in range(0,360,15):
   save(f'Orbit-{a:03d}',angle(a,7))
   if a%30==0:
    s=math.sin(a*np.pi/180)
    z=math.cos(a*np.pi/180)
    ax=b.spec['dimensions'][3]*.0005
    r=float(b.rad[int(z<0)])*.001
    end=(b.axis if z>0 else b.axis-b.L)*.001
    x=-np.sign(s)*b.W*.000445
    if a in (0,180):
     c=detail(a,4,[0,.585 if z>0 else .627,end*.919],b.W*.00227*.56)
    elif a in (30,330,150,210):
     c=detail(a,10,[x*.714,.633,end*.896],1.856)
    elif a in (60,300,120,240):
     c=detail(a,7,[x,r+.081,np.sign(z)*ax],1.749)
    else:
     c=detail(a,3,[x,.764,ax*.098],2.219)
    save(f'Detail-{a:03d}',c)
  for key,az,alt in [('Roof',90,89.99),('Nose',0,3),('Tail',180,2),('Profile',90,0),('Reverse',270,0),('Front',-39,13),('Rear',138,16),('Top',-50,47)]:
   save(key,angle(az,alt,.921,43 if key in ('Profile','Reverse','Roof') else 10.95))
  save('Hub',detail(-85,5,[b.W*.000479,b.rad[0]*.001,b.spec['dimensions'][3]*.0005],1.42))
  save('Bonnet',detail(-22,45,[0,.738,b.axis*.000702],2.345))
  save('Deck',detail(158,28,[0,.833,(b.axis-b.L)*.000818],2.21))
  assert len(cameras)==48
 (out/'lens.json').write_text(json.dumps(cameras,indent=2)+'\n')
 for _,res,_ in ar:
  for r in res:r.release()
 print(i,stage,len(cameras)*2,W,H,round(time.time()-start,2),flush=True)
if __name__=='__main__':
 for i in sys.argv[2:] or range(8,15):
  capture(int(i),sys.argv[1],os.getenv('REVIEW')=='1')

