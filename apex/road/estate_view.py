"""Render the GLB from stored camera solutions. Never sample photographs.
Set PX for render resolution. Output width to height ratio is 5 to 3."""
from pathlib import Path
import numpy as np,json,os,sys
here=Path(__file__).resolve().parent
base=here.parent
def projects():
 old=json.loads((base/'docs/P2Bundle.json').read_text())
 cross=json.loads((base/'docs/P2Cross.json').read_text())
 return {**{int(k):[v['parameters'],[388.5,258.5]]for k,v in old['after']['views'].items()},
         **{int(k):[v['camera'],[750.,500.]]for k,v in cross['views'].items()}}
def to_studio(cam,principal,h=720.):
 # The shared proof studio centres at 850 mm. Apply the origin change
 # before dividing by depth, including the shifted principal point.
 angle,pitch,roll,u,v,s,d=cam
 cp,cr=np.cos(np.deg2rad([pitch,roll]))
 sp,sr=np.sin(np.deg2rad([pitch,roll]))
 dist=d-(850.-h)*sp
 k=d/dist;s1=s*k
 x,y=principal;off=(.85-.001*h)*cp*s1
 return [-90-angle,pitch,roll,dist*.001,s1,x+k*(u-x)+sr*off,y+k*(v-y)-cr*off,x,y]
def crop(lens,centre,width):
 zoom=500/width
 p=np.array(lens[5:]).reshape(-1,2)
 return [*lens[:4],lens[4]*zoom,*((p-centre)*zoom+[250.,150.]).ravel()]
def inspect():
 import p2_bundle as pb
 from proof import project3
 points=np.array([[-931.,360,501.],[1624.,-411.,1380.],[2735.,823.,316.],[3490.,-541.,1455.]])
 for k,(cam,pp)in projects().items():
  pb.cx,pb.cy=pp
  direct=pb.project(points,cam)
  xyz=np.c_[points[:,1],points[:,2],1378.-points[:,0]]*.001
  compare=project3(xyz,to_studio(cam,pp))
  assert np.max(abs(compare-direct))<1.e-8,(k,compare,direct)
def render(source,target,keys):
 vf=source.stem.split('-')[0]=='16'
 same=Path(os.environ['APEX_MATCH_VIEW']).resolve()if os.getenv('APEX_MATCH_VIEW')else None
 os.chdir(base/'cars')
 sys.path.insert(0,str(base/'cars/src'))
 from proof import draw,load,project3
 if not vf:inspect()
 os.environ['COACHWORK']=str(source)
 model,res,pts=load(16 if vf else 15,True)
 angles=projects()
 target.mkdir(exist_ok=True,parents=True)
 # Widths and centres refer to the measured reference frames.
 details={'lamp':(58,963,562,241),'grille':(58,750,579,314),'tail':(69,508,459,512),
 'wheel':(175,418,694,357),'doors':(175,789,572,529),'wiper':(69,756,479,449),
 'sideglass':(176,798,463,466),'mirror':(182,531,423,313),'skirt':(180,754,710,635),
 'main':(13,590,305,203),'grille2':(13,387,321,287),'back':(7,544,242,338),'wheelf':(4,188,348,176),
 'bumper':(69,745,683,730),'post':(175,1109,504,457),'driving':(182,890,465,1136)}
 if vf:
  data=json.loads((base/'docs/VFCameras.json').read_text()) if (base/'docs/VFCameras.json').is_file() else {}
  angles={int(k):v['lens']for k,v in data.get('views',{}).items()}
  details=data.get('details',{})
 def lens_for(k):return angles[k]if vf else to_studio(*angles[k])
 for key in keys:
  if key in details:
   k,x,y,w=details[key]
   c=crop(lens_for(k),[x,y],w)
  elif key.startswith('orb'):
   bearing,sep,elevation=key[3:].partition('p')
   degrees=float(bearing);pitch=float(elevation) if sep else 11.
   lens=[degrees,pitch,0.,8.7,1.,250.,150.,250.,150.]
   pix=project3(pts,lens);l=pix.min(0);r=pix.max(0)
   c=crop(lens,.5*(l+r),max((r-l)/[.908,.544]))
  else:
   k=int(key)
   lens=lens_for(k)
   pix=project3(pts,lens)
   l=pix.min(0);r=pix.max(0);mid=.5*(l+r);wid=max((r-l)/[.9,.54])
   if same:
    lock=json.loads((same/(key+'.json')).read_text())
    assert lock['rawLens']==lens
    mid=np.asarray(lock['centre']);wid=lock['width']
   c=crop(lens,mid,wid)
   (target/(key+'.json')).write_text(json.dumps(dict(rawLens=lens,framing=c,centre=mid.tolist(),width=wid))+'\n')
  draw(model,c,True).save(target/(key+'.jpg'),quality=96,subsampling=0)
  print(key,end=' ',flush=True)
 print(flush=True)
 for r in res:r.release()
if __name__=='__main__':
 render(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve(),sys.argv[3:])
