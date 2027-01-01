"""Frozen-camera outline checks for the V70 R. Only the exported triangles
are projected. Use python road/p2_edges.py dev/estate06/optic/15.glb.
Contours are read in the original blue study and the new Edinburgh grids.
"""
from pathlib import Path
import numpy as np,json,sys
import cv2
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from types import SimpleNamespace as NS
from match import texture,project,sampled,decode,batches
from estate_view import projects,to_studio,base,here
def traces():
 old=json.loads((here/'p2-photos.json').read_text())
 refs={int(row['photo'][5:8]):row for row in old['profiles']+old['ends']}
 refs.update({
  58:dict(glass=['533,455 551,419 579,379 604,356 651,349 751,347 847,349 891,356 921,380 946,412 969,455 887,449 750,446 613,449'],
    lamps=['462,571 465,549 469,537 478,529 576,531 585,537 597,554 603,577 512,578 475,576',
     '897,577 901,559 914,537 922,531 1016,528 1030,532 1037,546 1042,571 1008,576']),
  180:dict(glass=['543,473 571,411 610,357 644,354 755,350 872,353 897,358 938,415 965,473 750,475'],
    lamps=['478,619 482,592 489,582 537,589 585,596 598,607 612,644 556,642 509,633 485,626',
     '891,644 901,615 913,596 954,591 1017,580 1025,599 1028,620 1007,632 951,640']),
  69:dict(glass=['492,497 496,471 516,388 542,329 603,325 746,323 933,326 956,329 985,385 1005,462 1010,497'],
    lamps=['432,588 434,533 441,498 464,476 477,437 490,390 516,341 544,323 519,389 497,468 486,588',
     '1016,588 1014,544 1004,475 984,391 956,324 981,341 1008,389 1034,478 1058,496 1068,530 1067,588']),
  175:dict(glass=['559,565 587,541 644,511 699,486 742,473 796,468 774,552 630,562',
   '812,551 813,526 823,466 963,462 972,502 965,544',
   '987,461 1177,461 1194,498 1201,530 1195,536 1008,542']),
  59:dict(glass=['684,453 722,455 760,460 804,474 884,513 915,540 912,545 706,533',
   '520,451 659,451 669,522 667,533 517,528 510,513 511,469',
   '309,454 496,451 474,527 292,525 286,520 288,501 298,472'])})
 def read(row):
  return np.array([[float(c)for c in p.split(',')]for p in row.split()])
 out={}
 for k,v in refs.items():
  out[k]={'glass':[read(p)for p in v['glass']]}
  if 'lamps'in v:out[k]['lamps']=[read(p)for p in v['lamps']]
  if 'outline'in v:out[k]['body']=[read(v['outline'])]
 return out
def model(source,vf=False):
 d,get=decode(Path(source));body=[];windows={};lamps={'front':[],'rear':[]}
 vbag=[]
 for nd,mat,v,n,ff in batches(d,get):
  f=ff.astype('i4')
  vbag.append((nd,v))
  if nd not in (('Shell',) if vf else ('Shell','Fittings')):continue
  if mat in ('Glass','Privacy'):
   adj=coo_matrix((np.ones(len(f)*3),(f.ravel(),np.roll(f,1,axis=1).ravel())),(len(v),len(v)))
   n,c=connected_components(adj,directed=False)
   for i in range(n):
    faces=f[c[f[:,0]]==i]
    pts=v[c==i]
    if len(faces)<2:continue
    z=pts[:,0].mean()
    key=('front'if pts[:,2].mean()<0 else 'rear') if abs(z)<450 else ('left'if z<0 else 'right')
    windows.setdefault(key,[]).append((v,faces))
  if mat in ('Clear','Red glass'):
   a=v[f].mean(1)
   front=(a[:,2]<-1610)&(a[:,1]>513)&(a[:,1]<685)&(abs(a[:,0])>310)
   rear=(a[:,2]>1990)&(a[:,1]>672)&(abs(a[:,0])>403)
   if vf:
    front=(a[:,2]<-1690)&(a[:,1]>547)&(a[:,1]<820)&(abs(a[:,0])>416)
    rear=(a[:,2]>1970)&(a[:,1]>693)&(abs(a[:,0])>463)
   for key,mask in [('front',front),('rear',rear)]:
    if np.any(mask):lamps[key].append((v,f[mask]))
  if mat not in ('Dash','Well','Hide','Leather','Suede','Steel','Silvered','Heater','Wood','Cognac','Gauges','Disc','Tyre'):
   body.append((v,f))
 def join(seq):
  v,f=zip(*seq);off=np.cumsum([0]+list(map(len,v[:-1])))
  return NS(p=np.vstack(v)*[-.001,.001,-.001],f=np.vstack([x+k for k,x in zip(off,f)]))
 assert set(windows)=={'front','rear','left','right'},windows.keys()
 def half(sign):
  # The side traces omit the far side behind the open wheel arch. Crop at
  # the centre plane using triangle centres. The ends remain in the test.
  return join([(v,f[sign*v[f].mean(1)[:,0]>=-2.])for v,f in body])
 return dict(left=half(-1),right=half(1),body=join(body),glass={k:join(v)for k,v in windows.items()},lamps={k:join(v)for k,v in lamps.items()})
def compare(lines,shape,camera,HW,ss=2,detail=False):
 x=texture(shape,camera,HW,ss)
 if detail:x=cv2.morphologyEx(x,cv2.MORPH_CLOSE,np.ones((ss*4+1,ss*4+1),np.uint8))
 edges=sorted(cv2.findContours(x,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea,reverse=True)[:len(lines)]
 assert len(edges)==len(lines),(len(edges),len(lines),camera)
 found=[(g.reshape(-1,2)+.5)/ss for g in edges]
 rows=[]
 for g in lines:
  j=np.argmin([np.linalg.norm(np.mean(p,axis=0)-np.mean(g,axis=0))for p in found])
  p=found.pop(j);target=sampled(g,512);source=sampled(p,512)
  ab=cKDTree(source).query(target)[0];ba=cKDTree(target).query(source)[0]
  dist=np.r_[ab,ba]
  a,b=g.min(0),g.max(0)
  rows.append(dict(medianPx=round(float(np.median(dist)),3),meanPx=round(float(dist.mean()),3),p95Px=round(float(np.percentile(dist,95)),3),
   boundsDifferencePx=(np.r_[p.min(0)-a,p.max(0)-b]).round(2).tolist(),
   observed=g.tolist(),outline=(cv2.approxPolyDP(p.astype('f'),.88,True).reshape(-1,2).astype(float)).round(2).tolist()))
 return rows
def assess(source):
 mesh=model(source);cam=projects();views={}
 for k,ref in traces().items():
  name='left' if k in (4,175)else 'right' if k in (9,59)else 'rear' if k in (7,69)else 'front'
  c=to_studio(*cam[k]);hw=tuple(int(2*a)for a in cam[k][1][::-1])
  views[k]={key:compare(lines,mesh.get(name,mesh[key])if key=='body'else mesh[key][name],c,hw,3 if k<=13 else 2,key=='lamps') for key,lines in ref.items()}
  print(k,name,[(key,[a['meanPx']for a in rows])for key,rows in views[k].items()],flush=True)
 means={key:round(float(np.mean([row['meanPx']for groups in views.values()for row in groups.get(key,[])])),3)for key in ['body','glass','lamps']}
 print('Mean over contours, mixed resolutions',means)
 return dict(note='Cameras fixed to P2Bundle and P2Cross. Original grids 777x517 or 1500x1000. Equal 512 samples per direction per outline. Difference of projected bounds in order left, top, right, bottom. Body omits wheels, wells and mirrors. Side views score the near half. Manual traces include uncertain trim. Mixed-resolution means only compare revisions on the same traces.',means=means,views=views)
if __name__=='__main__':
 path=Path(sys.argv[1])
 (path.parent/'edges.json').write_text(json.dumps(assess(path),indent=1)+'\n')
