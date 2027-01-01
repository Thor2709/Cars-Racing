"""Measure the matched stills in source coordinates. No painting or compositing."""
from pathlib import Path
from PIL import Image
import numpy as np, hashlib, json,sys
folder=Path("media/track/06/nine")
photos=Path("dev/circuit06")
spec=json.loads(Path("docs/TurnNine06Cameras.json").read_text())
def pic(f):
 with Image.open(f) as im:return np.asarray(im,dtype=np.float32)[:,:,:3]
def read(p,rect):
 h,w=p.shape[:2]
 x,y,m,n=[int(round(v*w/780))for v in rect]
 return p[y:n,x:m],x,y
def region(p,rect):
 tile,x,y=read(p,rect)
 avg=np.median(tile.reshape(-1,3),axis=0)
 # Contrast of detail includes cover and shadows at the edge of the road.
 return {'median':avg.tolist(),'luma_sigma':round(float(np.std(tile@np.array([.299,.587,.114]))),2)}
def compare():
 result={};hashes=set()
 result['reading']='Colour in the original JPEGs. Median sRGB levels and local luma deviation. The same pixel windows in 780 px working views. Small changes in camera, date and lighting affect these readings.'
 result['difference']={}
 for key in spec:
  values=[]
  for version in ['e','f']:
   f=folder/(key+'-'+version+'.jpg')
   if '--partial' in sys.argv and not f.is_file():continue
   h=hashlib.sha256(f.read_bytes()).hexdigest()
   assert h not in hashes
   hashes.add(h)
   q=pic(f)
   assert q.shape==(900,1350,3)
   values.append(q)
  if len(values)==2:
   result['difference'][key]=round(float(np.mean(abs(values[1]-values[0]))),4)
 result['distinct_files']=len(hashes)
 windows={
   't9drone':('z013',{'wedge':[623,330,713,358],'exit gravel':[185,367,332,400],'shoulder':[394,356,460,363],'dune':[287,156,338,190],'tarmac':[300,310,407,331],'entry verge':[686,181,717,232]}),
   't9slope':('z012',{'skyline':[209,130,443,166],'grass':[110,277,169,319],'bend':[504,285,572,312]}),
   'slotroof':('z008',{'bank':[55,137,217,183],'roof':[132,54,242,78]})
 }
 for name,(key,areas) in windows.items():
  result[name]={}
  for phase in ['e','f','reference']:
   if phase=='reference':
    if '--reference' not in sys.argv:continue
    f=photos/(key+'.jpg')
   else:f=folder/(name+'-'+phase+'.jpg')
   if '--partial' in sys.argv and not f.exists():continue
   img=pic(f)
   h=40.5 if name=='t9drone' and phase!='reference' else 0
   result[name][phase]={n:region(img,[a,b+h,c,d+h])for n,(a,b,c,d)in areas.items()}
  if 'reference'in result[name]:
   r=result[name]
   for phase in ['e','f']:
    if phase not in r:continue
    for n in areas:
     v=r[phase][n]
     error=np.mean(abs(np.asarray(v['median'])-np.asarray(r['reference'][n]['median'])))
     v['mean_channel_error']=round(float(error),2)
     print(name,phase,n,v['median'],r['reference'][n]['median'],v['mean_channel_error'])
 if '--save' in sys.argv:
  assert len(hashes)==len(spec)*2 and '--reference' in sys.argv
  assert min(result['difference'].values())>0
  Path("docs/TurnNine06Readings.json").write_text(json.dumps(result,indent=1)+'\n')
if __name__=='__main__':compare()
