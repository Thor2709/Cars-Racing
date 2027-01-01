"""Measure line centres from the original open-access PNG files.
Usage python digitize_tread.py folder-with-images points.csv
Source and CC BY 4.0 credit in the project study. The resulting values
are estimates from the plotted lines. They are not the authors' data.
"""
import numpy as np,hashlib,sys,csv
from PIL import Image
from pathlib import Path
root=Path(sys.argv[1])
def read(n,wh):
 p=root/('sensors-22-06380-g0%d.png'%n)
 if not p.is_file():p=root/('tyreFig%d.png'%n)
 print(n,hashlib.sha256(p.read_bytes()).hexdigest())
 raw=np.asarray(Image.open(p).convert('RGB'),dtype=np.int16)
 assert raw.shape[:2]==wh
 return raw
a=read(14,(1612,3032))
b=read(15,(1604,2944))
target=[[0,114,189],[217,83,25],[237,177,32],[126,47,142],[119,172,48]]
def point(view,pix,colour,xscale):
 ix=int(round(pix));window=view[:,ix-xscale:ix+xscale+1,:]
 ids=np.nonzero(np.max(np.abs(window-colour),axis=2)<29)[0]
 if not len(ids):return float('nan')
 return float(np.median(ids))
with open(sys.argv[2],'w')as f:
 writer=csv.writer(f,lineterminator='\n')
 writer.writerow(['seconds','sensor3','sensor4','sensor5','sensor6','sensor7','mu_y'])
 results=[]
 for t in range(185):
  y=[point(a,312.1+2110.0*t/200,col,3)for col in target]
  v=[round(140.-120*(j-66.4)/(1320.4-66.4),3)for j in y]
  mu=1.1-0.4*(point(b,292.5+2566.8*t/200,target[0],4)-72.8)/(1327.3-72.8)
  results.append([*v,mu])
 mat=np.array(results)
 for col in mat.T:
  valid=np.isfinite(col)
  assert valid[0]and valid[-1] and valid.sum()>177
  print('Bridged overprints',np.flatnonzero(~valid))
  col[~valid]=np.interp(np.flatnonzero(~valid),np.flatnonzero(valid),col[valid])
 for t,r in enumerate(mat):
  assert all(34<q<134 for q in r[:5])and 0.7<r[5]<1.09
  writer.writerow([t,*np.round(r[:5],3),round(r[-1],5)])
