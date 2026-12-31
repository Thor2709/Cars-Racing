"""Photometric comparisons against the registered close-ups. Needs local source frames."""
import cv2,numpy as np,json
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'dev/film06/wingo'
shots=json.loads((root/'views.json').read_text())
def rgb(key,tag):
 if tag=='film':path=root.parent/'library'/shots[key]['photo']
 else:path=root/('fx-web-'+tag+'-'+key+'.jpg')
 bgr=cv2.imread(str(path));assert bgr is not None
 return cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB).astype(float)

def window(key,tag,pix):
 x,y,w=shots[key]['crop']
 return ((0,0,1) if tag=='film' else (x,y,w/pix.shape[1]))
def irises(tag):
 v=rgb('eyes',tag)
 x,y,k=window('eyes',tag,v)
 result=[]
 for yy in range(310,331,4):
  line=v[round((yy-y)/k)].mean(1)
  loc=x+np.arange(len(line))*k
  white=np.median(line[(loc>967)&(loc<1042)])
  mask=(line<.62*white)&(loc>691)&(loc<1288)
  runs=np.flatnonzero(np.diff(np.r_[0,mask,0])).reshape(-1,2)
  run=[np.round([x+(a+b)*.5*k,(b-a)*k],2).tolist()for a,b in runs if (b-a)*k>25]
  result.append(run)
 return result

def lamp_stats(tag):
 im=rgb('head',tag)
 x,y,k=window('head',tag,im)
 xx=x+np.arange(im.shape[1])*k
 yy=y+np.arange(im.shape[0])*k
 q=im[np.ix_((yy>=464)&(yy<=656),(xx>=1205)&(xx<=1697))]
 return {str(c):round(float((q.min(2)>c).sum()*k*k),1)for c in [205,225,235,244,250]}
def test():
 iris={k:np.array(irises(k))for k in ['film','live','wc']}
 assert all(q.shape==(6,2,2)for q in iris.values())
 radiance={k:lamp_stats(k)for k in ['film','live','pre','wd','wc']}
 compare={k:np.abs(iris[k]-iris['film']).mean((0,1)).round(3).tolist()for k in ['live','wc']}
 assert np.all(np.array(compare['wc'])<compare['live'])
 return dict(nativeScanRows=list(range(310,331,4)),scanXWidth={k:q.tolist()for k,q in iris.items()},meanAbsPxCentreAndWidth=compare,areaPxAllChannelsAbove=radiance,threshold='62 percent of local white in each row for iris intervals, min encoded RGB for bright area')
if __name__=='__main__':
 results=test()
 print(results['meanAbsPxCentreAndWidth'],results['areaPxAllChannelsAbove'])
 (root.parents[2]/'docs/WingoImageCheck.json').write_text(json.dumps(results,indent=1)+'\n')
