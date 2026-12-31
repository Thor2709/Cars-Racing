"""Register all three real exports at a common perspective for inspection at any scale."""
from proof import *
import gc
from detail_angles import specials

def main(i):
 timer=time.time()
 scene=Path(os.getenv("DST","../show/full"),str(i))
 scene.mkdir(parents=True,exist_ok=True)
 os.environ.setdefault("GLOW",".17" if i<=3 else ".02")
 os.environ.setdefault("WING","0")
 modes={'Original':-1,'Workshop':0,'Current':1}
 geo={}
 # Original scale and global frame are recovered from the input node matrices
 # in fit/geo{n}.json. Neither its silhouette nor its atlas has been reworked.
 setlist={}
 for name,version in modes.items():
  model,resources,shape=load(i,version)
  setlist[name]=model,resources
  # Cameras fit the joint bounding silhouette, with an identical crop each time.
  geo[name]=shape
 verts=np.vstack(list(geo.values()))
 angles={}
 def frame(yaw,el,margin=.903):
  a=[yaw,el,0.,13.7]
  p=project3(verts,[*a,1.,0.,0.])
  s=min(np.array([500,300])/np.ptp(p,0))*margin
  return [*a,s,*([250,150]-(p.max(0)+p.min(0))*s/2)]
 def tight(yaw,el,width,x,y,z,d=10.7):
  # Width is in metres at the object plane, not the optical centre.
  a=[yaw,el,0,d,1.,0.,0.]
  p=project3(np.array([[x,y,z]]),a)[0]
  t=np.deg2rad(yaw);b=np.deg2rad(el)
  depth=(-x*np.sin(t)+z*np.cos(t))*np.cos(b)+(y-.85)*np.sin(b)
  a[4]=s=(1.-depth/d)*500/width
  a[-2:]=[250,150]-p*s
  return a
 angles['Film']=shotpose(i)
 angles['Print']=campaign(i)
 for a in range(0,360,15):
  angles[f'Orbit-{a:03}']=frame(a,7.)
  if a%30:continue
  k=np.sign(np.sin(np.deg2rad(a)))
  if a==0:
   y=[.626,.838,.66,.935,.773,.676,.852,.702][i]
   c=tight(0,2.18,[1.84,1.84,1.877,2.08,2.101,1.958,2.12,2.197][i],0,y,lengths[i]*.455)
  elif a==180:
   y=[.763,1.028,.671,.814,.93,.828,.831,.807][i]
   c=tight(a,6.57,[2.06,1.912,1.968,1.98,2.056,2.047,2.13,2.15][i],0,y,-lengths[i]*.44)
  elif a%180==90:c=tight(a,2.,2.432,-.941*k,.77,0.)
  elif a in [60,300,120,240]:
   # project individual hubs. E.g. Snot Rod's slicks are significantly larger.
   f=a in [60,300]
   y=[.389,.422,.393,.368 if f else .541,.431,.358,.382,.439][i]
   z=(1.326,.842,1.205,1.331,1.366,1.286,1.48,1.441)[i] if f else (-1.417,-1.218,-1.246,-1.411,-1.322,-1.211,-1.51,-1.482)[i]
   c=tight(a,6.,max(1.71,3.54*y),-.886*k,y+.145,z)
  else:
   y=[.624,.702,.614,.733,.669,.622,.65,.651][i]
   c=tight(a,4.21,1.864,-.684*k,y,(1 if a in [30,330] else -1)*lengths[i]*.414)
  angles[f'Detail-{a:03}']=c
 angles['Roof']=frame(90,89.98)
 angles['Eyes']=tight(0,2.4,1.86,0,[.98,1.19,1.135,1.196,1.174,1.071,1.253,1.129][i],.741)
 angles['Tail']=tight(145,15,2.947,0,[1.16,1.476,2.055,.913,1.179,.897,1.07,1.569][i],-1.632)
 for name,params in specials[i]:
  angles[name]=tight(*params)
 Path(scene,'lens.json').write_text(json.dumps(angles,indent=2))
 print('Loaded',i,'in %.2fs'%(time.time()-timer),flush=True)
 for name,(model,resources) in setlist.items():
  path=scene/name;path.mkdir(exist_ok=True)
  for angle,c in angles.items():
   if os.environ.get("PREVIEW") and angle not in ('Orbit-030','Orbit-210','Film','Print','Eyes','Tail','Detail-300'):continue
   if os.environ.get("PICK") and (angle not in os.environ.get("PICK").split(',')):continue
   if os.environ.get("JUST") and (name not in os.environ["JUST"].split(',')):continue
   dst=path/(angle+'.jpg')
   if os.getenv('SKIP') and dst.exists() and dst.stat().st_size>3:
    with dst.open('rb') as r:
     r.seek(-2,2)
     if r.read()==b'\xff\xd9':continue
   # Default material displays retain the same state between shots.
   img=draw(model,c,angle not in ['Film','Print'])
   staged=path/(angle+'.pending.jpg')
   img.save(staged,quality=94,subsampling=0,optimize=False)
   staged.replace(dst)
  for obj in resources:obj.release()
  print(i,name,'%.2fs'%(time.time()-timer),flush=True)
 setlist.clear();geo.clear();gc.collect()
if __name__=='__main__':
 for i in sys.argv[1]:main(int(i))
