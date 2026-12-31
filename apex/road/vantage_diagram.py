"""Illustrate the two independent rear measurements. Uses numeric traces only.
Pairs are projected independently in the relevant 800 px master frame.
"""
import numpy as np, cv2, json
from pathlib import Path
base=Path(__file__).resolve().parent.parent
read=lambda p:json.loads((base/p).read_text())
for view in read('docs/VantageLamps.json')['views']:
 tag=view['study']
 if tag not in ('vtg','vtm'):continue
 slot=view['slot']
 pts=next(i['perimeter']for i in read('road/'+tag+'.json')if i['slot']==slot)
 camera=view['sweep'][1]
 panels=camera['after']
 q=np.array(pts)
 scale=min(732/np.ptp(q[:,0]),414/np.ptp(q[:,1]))
 midpoint=(q.max(0)+q.min(0))/2
 def xy(p):return np.int32(np.rint(((np.array(p)-midpoint)*scale+[400.,257.])*2))
 pic=np.full((992,1600,3),(35,26,18),np.uint8)
 def stroke(p,c,wt):cv2.polylines(pic,[xy(p)],True,c,wt,cv2.LINE_AA)
 stroke(pts,(97,78,59),3)
 for name,r in panels.items():
  for k,a in enumerate(r['modelBoxesPx']):
   b=view['marks'][name][k]
   a0=xy(np.mean(np.array(a).reshape(2,2),axis=0))
   b0=xy(np.mean(np.array(b).reshape(2,2),axis=0))
   cv2.line(pic,a0,b0,(205,215,236),3,cv2.LINE_AA)
   for box,col in [(a,(93,173,249)),(b,(226,222,73))]:
    x,y,z,w=box
    stroke([(x,y),(z,y),(z,w),(x,w)],col,4)
    cv2.circle(pic,xy([.5*(x+z),.5*(y+w)]),6,col,-1,cv2.LINE_AA)
 cv2.putText(pic,'05  /  '+view['photo'][:-4],(55,70),cv2.FONT_HERSHEY_DUPLEX,1.28,(211,204,187),2,cv2.LINE_AA)
 cv2.imwrite(str(base/'dev/road05'/tag/str(slot)/'lights.png'),pic)

