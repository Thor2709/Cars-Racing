"""Fit the additional photographs once to the 04 cars, then freeze the cameras.
This second view is a check against another shape, lens and lighting condition.
The pane and screen masks are separate from the perimeter used in calibration.
Do not tune the camera to improve the score on a later mesh.
"""
from match import *
from types import SimpleNamespace
items=json.loads((root/'oblique.json').read_text())
known_sizes=[(2939,1737),(3496,1912),(5300,3533),(3888,2592),(2592,1944),(1920,1080),(4712,2496)]
lenses=root/'oblique-lenses.json'
def setup():
 if lenses.exists():raise FileExistsError('The second set of cameras has already been fixed')
 result=[]
 for ob,(W,H) in zip(items,known_sizes):
  i=ob['slot']
  hw=round(H*800/W),800
  sample=Image.open(root.parent/'refs/real'/ob['ref'])
  assert sample.size==(W,H)
  source=Shape(i,'../dev/coach04/output')
  mask=np.asarray(ob['perimeter'],float)
  c=fit(source,{**ob,'hubFactor':5.65},hw,mask)
  repro=project(source.centres(c[0]),c)
  delta=np.round(np.linalg.norm(repro-np.array(ob['hubs']),axis=1),2)
  scale=min(np.array([445.,263.])/np.ptp(mask,axis=0))
  center=(mask.max(0)+mask.min(0))*.5
  view=[*c[:4],c[4]*scale,*([250.,150.]+(c[5:]-center)*scale)]
  data=dict(slot=i,imageSize=[W,H],sampleCamera=c.tolist(),camera=view,photo=[scale,*([250,150]-center*scale)],hubErrorPx=delta.tolist())
  result.append(data)
  print(i,c.round(2),delta,flush=True)
 lenses.write_text(json.dumps(result,indent=2)+'\n')
def test(i,stage,data,output):
 ob=items[i-8]
 W,H=known_sizes[i-8];hw=round(H*800/W),800
 shape=Shape(i,stage);cam=np.array(data['sampleCamera'])
 trace=np.asarray(ob['perimeter'],float)
 result=evaluation(stage,shape,cam,hw,trace)
 ref=texture(shape,cam,hw,2)
 img=np.zeros((*ref.shape,3),np.uint8)+23
 def line(mask,col,w=3):
  for c in cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0]:
   cv2.polylines(img,[c],True,col,w,cv2.LINE_AA)
 def draw(trace):
  cv2.polylines(img,[np.int32(np.asarray(trace)*2)],True,(227,205,51),2,cv2.LINE_AA)
 line(ref,(82,218,249));draw(trace)
 d,att=decode(root/stage/f'{i}.glb')
 front=abs(cam[0])<90;side=np.sign(np.sin(np.deg2rad(cam[0])))
 for label in ['glass','screen']:
  target=np.zeros_like(ref);measured=target.copy()
  for name,m,v,n,f in batches(d,att):
   if m not in ('Glass','Privacy') or name!='Shell':continue
   norm=n[f].mean(1)
   if label=='glass':
    keep=norm[:,0]*side>.725
   else:
    keep=(np.abs(norm[:,0])<.69)&(norm[:,2]*(-1 if front else 1)>.085)
   if not np.any(keep):continue
   surface=SimpleNamespace(p=v*[-.001,.001,-.001],f=f[keep])
   measured|=texture(surface,cam,hw,2)
  line(measured,(82,218,249))
  for loop in (ob[label] if label=='glass' else [ob[label]]):
   draw(loop)
   cv2.fillPoly(target,[np.int32(np.asarray(loop)*2)],1)
  result[label+'IoU']=round(float((target&measured).sum()/(target|measured).sum()),5)
  result[label+'Px']=round(float(measured.sum()/target.sum()),3)
 for x,y in ob['hubs']:
  cv2.circle(img,(2*x,2*y),7,(227,205,51),3,cv2.LINE_AA)
 for h in project(shape.centres(cam[0]),cam):
  cv2.circle(img,tuple(np.int32(h*2)),4,(82,218,249),3,cv2.LINE_AA)
 if output:
  cv2.imwrite(str(output/'second.png'),img)
  (output/'crosscheck.json').write_text(json.dumps(result,indent=2)+'\n')
 return result
if __name__=='__main__':
 if sys.argv[1]=='--fit':
  setup();sys.exit(0)
 stage,name=sys.argv[1:3]
 presets=json.loads(lenses.read_text())
 for i in list(map(int,sys.argv[3:])) or range(8,15):
  dst=root.parent/'dev/road05'/name/str(i)
  dst.mkdir(exist_ok=True,parents=True)
  v=test(i,stage,presets[i-8],dst)
  print(i,name,list(v.values())[1:],flush=True)
