"""Measure the matched stills in source coordinates. No painting or compositing."""
from pathlib import Path
from PIL import Image
import numpy as np, hashlib, json,sys
folder=Path("media/track/06/crest")
photos=Path("dev/circuit06")
spec=json.loads(Path("docs/Crest06Cameras.json").read_text())
def pic(f):
 with Image.open(f) as im:return np.asarray(im,dtype=np.float32)[:,:,:3]
def read(p,rect):
 h,w=p.shape[:2]
 x,y,m,n=[int(round(v*w/955))for v in rect]
 return p[y:n,x:m],x,y
def region(p,rect):
 tile,x,y=read(p,rect)
 avg=np.median(tile.reshape(-1,3),axis=0)
 # Contrast of detail includes shadows under the roof and on the clumps.
 return {'median':avg.tolist(),'luma_sigma':round(float(np.std(tile@np.array([.299,.587,.114]))),2)}
def face(p,rect,condition):
 tile,x,y=read(p,rect)
 r,g,b=tile.transpose(2,0,1)
 v,u=np.where(condition(r,g,b))
 if len(u)<150:return None
 k=955/p.shape[1]
 def box(q,a):return (np.percentile(q,[.5,99.5])+a+.5)*k
 xx=box(u,x);yy=box(v,y)
 return [*np.round(np.r_[xx[0],yy[0],xx[1],yy[1],len(v)*k*k],2).tolist()]
def compare():
 result={};hashes=set()
 result['reading']='All measurements in a 955 pixel wide view. Each mask gives left, top, right, bottom and an area in working pixels, clipped to the selected region. An absent reading means a mask found too few pixels. Local contrasts include different lighting and crowd levels.'
 result['difference']={}
 for key in spec:
  values=[]
  for version in ['d','e']:
   f=folder/(key+'-'+version+'.jpg')
   if '--partial' in sys.argv and not f.is_file():continue
   h=hashlib.sha256(f.read_bytes()).hexdigest()
   assert h not in hashes
   hashes.add(h)
   q=pic(f)
   assert q.shape==(992,1488,3)
   values.append(q)
  if len(values)==2:
   result['difference'][key]=round(float(np.mean(abs(values[1]-values[0]))),4)
 result['distinct_files']=len(hashes)
 result['Slotemaker']={};result['rise']={}
 for key in ['d','e','reference']:
  for pos,title,name in [('slotroof','Slotemaker','z008'),('cresthigh','rise','z010')]:
   if key=='reference':
    if '--reference' not in sys.argv:continue
    f=photos/(name+'.jpg')
   else:
    f=folder/(pos+'-'+key+'.jpg')
   if '--partial' in sys.argv and not f.is_file():continue
   x=pic(f)
   if title=='Slotemaker':
    result[title][key]={
      'canopy':face(x,[0,0,437,127],lambda r,g,b:(r>87)&(r>1.41*g+25)&(r>1.44*b+19)),
      'frontage':region(x,[41,48,600,122]),
      'earth':region(x,[56,162,279,227]),
      'wall':region(x,[69,281,247,302]),
      'marshals':face(x,[446,222,505,283],lambda r,g,b:(r>123)&(r>1.29*g+25)&(r>1.81*b+17))}
   else:
    result[title][key]={
      'low_board':face(x,[565,277,837,371],lambda r,g,b:(b>1.213*r+4)&(b>1.051*g+3)&(r<66)&(b<134)),
      'outside_wall':region(x,[165,110,406,139]),'kerb':region(x,[326,210,441,330])}
 print(json.dumps(result,indent=1))
 if '--save' in sys.argv:
  assert len(hashes)==len(spec)*2 and '--reference' in sys.argv
  Path("docs/Crest06Readings.json").write_text(json.dumps(result,indent=1)+'\n')
if __name__=='__main__':compare()
