"""Draw only the measured and projected vectors. No photographic pixels."""
from pathlib import Path
import json,sys
import numpy as np
import cairosvg
def overlay(path,view,out):
 row=json.loads(Path(path).read_text())['views'][str(view)]
 allpts=np.vstack([r[k]for a in row.values()for r in a for k in ['observed','outline']])
 a,b=allpts.min(0)-18.;w,h=np.ptp(allpts,axis=0)+36
 s=f'<svg xmlns="http://www.w3.org/2000/svg" width="930" height="{round(h/w*930)}" viewBox="{a} {b} {w} {h}"><rect x="{a}" y="{b}" width="{w}" height="{h}" fill="#0a1722"/>'
 for cells in row.values():
  for r in cells:
   for k,col in [('observed','#65eacc'),('outline','#ff994e')]:
    path=' '.join(str(x)+','+str(y) for x,y in r[k])
    s+=f'<polygon points="{path}" stroke="{col}" stroke-width="{w/630}" fill="none" stroke-linejoin="round"/>'
 cairosvg.svg2png(bytestring=(s+'</svg>').encode(),write_to=str(out))
if __name__=='__main__':
 folder=Path(sys.argv[1])
 for v in sys.argv[2:]:overlay(folder/'edges.json',v,folder/f'contour-{v}.png')
