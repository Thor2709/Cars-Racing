"""Fixed-camera comparisons across body revisions. Analyse the mesh from disk.
Run from road/. Use PX=3840 for release pictures and a short stage label.
Cameras remain locked to checkpoint 04. No render can replace the old originals.
"""
import os,time,sys,json
from match import *
from audit import metrics
from rimview import hub_lens,Forms
from pathlib import Path
def angles(i):
 p=root.parent/'show/real'/str(i)/'lens.json'
 table=json.loads(p.read_text())
 c=json.loads((root/'oblique-lenses.json').read_text())[i-8]
 table["Oblique"]=c['camera']
 b=Forms(i)
 table["Wheel"]=hub_lens(b,0,1,87.,3.,.84)
 table["RearWheel"]=hub_lens(b,1,1,107.,4.,.838)
 return table
def preview(i,stage,dst,names):
 old=Path.cwd()
 try:
  os.chdir(root.parent/'cars')
  sys.path.insert(0,str(root.parent/'cars/src'))
  os.environ['COACHWORK']=str(root/stage/f'{i}.glb')
  from proof import load,draw,W,H
  obj,res,pts=load(i,True)
  table=angles(i)
  for k in names:
   view=draw(obj,table[k],True)
   f=dst/(k+'.jpg')
   tmp=f.with_suffix('.building.jpg')
   view.save(tmp,quality=95,subsampling=0);tmp.replace(f)
  for r in res:r.release()
 finally:os.chdir(old)
def compare(i,stage,dst):
 obs=observations[i-8]
 match=json.loads((root/'matches'/f'{i}.json').read_text())
 W,H=match['image'];hw=round(H*800/W),800
 shape=Shape(i,stage);cam=np.array(match['sampleCamera'])
 trace=np.array(obs['perimeter'])
 result=evaluation(stage,shape,cam,hw,trace)
 result.update(metrics(i,stage))
 result['camera']=cam.tolist()
 # Magnify the residuals on the actual 800 pixel observation grid.
 img=np.zeros((hw[0]*2,1600,3),np.uint8)+18
 m=texture(shape,cam,hw,2)
 for c in cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0]:
  cv2.polylines(img,[c],True,(82,218,249),3,cv2.LINE_AA)
 cv2.polylines(img,[np.int32(trace*2)],True,(227,205,51),2,cv2.LINE_AA)
 cv2.putText(img,'REFERENCE',(32,51),cv2.FONT_HERSHEY_DUPLEX,1,(227,205,51),2,cv2.LINE_AA)
 cv2.putText(img,'MESH',(270,51),cv2.FONT_HERSHEY_DUPLEX,1,(82,218,249),2,cv2.LINE_AA)
 cv2.imwrite(str(dst/'outline.png'),img)
 (dst/'measure.json').write_text(json.dumps(result,indent=2)+'\n')
 return result
if __name__=='__main__':
 stage,name=sys.argv[1:3]
 keys=os.getenv('VIEWS','Front Profile Rear Photo').split()
 for i in list(map(int,sys.argv[3:])) or range(8,15):
  start=time.monotonic()
  dst=root.parent/'dev/road05'/name/str(i)
  dst.mkdir(parents=True,exist_ok=True)
  a=compare(i,stage,dst)
  from checkview import test,lenses
  v=test(i,stage,json.loads(lenses.read_text())[i-8],dst)
  a['otherCamera']=v
  (dst/'measure.json').write_text(json.dumps(a,indent=2)+'\n')
  if keys:preview(i,stage,dst,keys)
  print(i,name,a['triangles'],a['overlap'],a['meanPx'],a['p95Px'],a['error_mm'],v['overlap'],v['glassIoU'],v['screenIoU'],round(time.monotonic()-start,2),flush=True)

