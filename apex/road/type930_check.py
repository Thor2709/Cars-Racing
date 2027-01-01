"""Trace the surviving edges of the rear assembly and the daylight openings.
The camera and the observations are the same for both stages. The metric
uses projected surfaces, not photo textures or the assembled proof sheet.
Run from apex with the relative path to an exported GLB and a results path.
"""
import json,sys,hashlib
import numpy as np,cv2
from pathlib import Path
from types import SimpleNamespace
from match import project,texture,root
from audit import batches,decode
cv2.setNumThreads(1)
def read(path):return json.loads(path.read_text())
def corners(x,y,w,h):return [[x,y],[x+w,y],[x+w,y+h],[x,y+h]]
# Profiles of 1989 cars. Ignore the extra pair of exhaust tips on the
# Limited Edition and do not infer the next car's spec from a gallery.
observed={
 'L':dict(
  bar=[[[373,403],[659,404],[659,431],[373,431]]],
  wing=[[[316,309],[326,285],[331,280],[349,286],[427,282],[531,281],[667,285],[689,277],[698,282],[706,307],[694,314],[339,316]]],
  lenses=[[[297,396],[317,400],[373,403],[373,430],[322,429],[300,425],[295,421]],[[660,403],[709,402],[728,398],[731,395],[732,420],[727,426],[712,429],[660,430]]],
  clear=[corners(335,404,10,24),corners(687,404,10,24)],
  script=[corners(495,370,43,7)],
  backlight=[[[370,274],[375,238],[383,211],[399,203],[488,198],[577,199],[623,204],[633,213],[645,260],[646,273]]],
  plate=[corners(431,442,176,38)]),
 'H':dict(
  bar=[[[382,424],[647,425],[647,449],[382,449]]],
  wing=[[[327,328],[331,310],[339,295],[351,309],[363,315],[408,319],[605,319],[666,315],[677,305],[685,297],[693,332],[689,339],[669,344],[350,344],[337,340]]],
  lenses=[[[311,407],[324,416],[346,421],[381,424],[381,449],[347,447],[324,444],[312,439]],[[648,424],[674,421],[696,418],[711,409],[713,437],[700,444],[677,447],[648,449]]],
  clear=[corners(347,423,10,22),corners(673,423,9,21)],
  script=[corners(495,392,40,7)],
  backlight=[[[380,281],[382,249],[392,215],[401,206],[430,202],[502,198],[596,203],[619,210],[629,224],[638,263],[638,281]]],
  plate=[corners(436,463,163,34)]),
 'S':dict(
  bar=[[[374,429],[670,429],[670,457],[374,457]]],
  wing=[[[320,329],[330,301],[336,294],[345,304],[395,307],[543,307],[697,308],[709,295],[714,298],[725,327],[718,335],[681,339],[364,339],[327,333]]],
  lenses=[[[297,419],[308,424],[328,427],[373,429],[373,457],[325,456],[301,451],[297,447]],[[672,429],[721,426],[743,422],[748,416],[748,448],[740,453],[721,456],[672,457]]],
  clear=[corners(335,430,11,25),corners(699,430,11,25)],
  script=[corners(500,397,44,8)],
  backlight=[[[383,290],[390,255],[400,222],[409,217],[427,214],[481,212],[570,212],[622,216],[643,222],[653,233],[666,289]]],
  plate=[corners(430,474,182,41)]),
 'pgf':dict(
  bar=[[[170,282],[329,303],[329,322],[170,301]]],
  wing=[[[153,216],[158,205],[191,207],[258,205],[392,217],[408,222],[422,237],[416,244],[390,245],[275,235],[168,225]]],
  lenses=[[[149,280],[169,282],[169,302],[149,299]],[[333,304],[379,306],[406,305],[412,324],[401,327],[362,326],[333,323]]],
  clear=[[[349,308],[357,308],[357,325],[349,324]]],
  script=[[[240,271],[264,274],[264,279],[240,276]]],
  plate=[[[182,313],[281,327],[279,353],[177,340]]])}
def shape(seq):
 points=[];faces=[];count=0
 for v,f in seq:
  if not len(f):continue
  idx,ii=np.unique(f,return_inverse=True)
  points.append(v[idx]*[-.001,.001,-.001]);faces.append(count+ii.reshape(-1,3));count+=len(idx)
 assert points
 return SimpleNamespace(p=np.vstack(points),f=np.vstack(faces))
def readmesh(path):
 doc,att=decode(path)
 raw=list(batches(doc,att));labels={e['tag']:e for e in doc['asset']['extras']['inlays']}
 basic={k:[]for k in observed['L']};side={1:[],-1:[]}
 late=any(m=='Moulded letters'for _,m,*_ in raw)
 for nd,m,v,n,f in raw:
  if nd!='Shell':continue
  x,y,z=v[f].mean(axis=1).T
  Z=z+2068.
  if m=='Glass':
   nx=n[f].mean(1)[:,0]
   basic['backlight'].append((v,f[(Z>2680.)&(np.abs(nx)<.652)]))
   for k in side:side[k].append(shape([(v,f[nx*k>.725])]))
  if m=='Art':basic['plate'].append((v,f[(abs(x)<275.)&(Z>3991.)&(y<475.)]))
  if m==labels['script']['material']:
   data=labels['script'];a=data['first'];b=a+data['count']
   basic['script'].append((v,f[(f.min(1)>=a)&(f.max(1)<b)]))
  if m==('Charcoal' if late else 'Rubber'):
   basic['wing'].append((v,f[(Z>3475.)&(y>757.)]))
  if m=='Reverse':basic['clear'].append((v,f[Z>3550.]))
  if m in ('Amber','Dual','Reverse'):basic['lenses'].append((v,f[Z>3520.]))
  if m=='Tail and brake' or (late and m in ('Ruby','Fog well','Moulded letters')):
   basic['bar'].append((v,f[(Z>3830.)&(abs(x)<460.)&(y>454.)]))
 return {k:shape(v)for k,v in basic.items()},side
def mask(points,size,ss):
 a=np.zeros((size[1]*ss,size[0]*ss),np.uint8)
 for loop in points:cv2.fillPoly(a,[np.rint(np.float64(loop)*ss).astype(np.int32)],1)
 return a
def nearest(a,b,ss):
 edge=lambda m:cv2.subtract(m,cv2.erode(m,np.ones((3,3),np.uint8)))
 A=edge(a);B=edge(b)
 def f(A,B):
  return cv2.distanceTransform(1-A,cv2.DIST_L2,cv2.DIST_MASK_PRECISE)[B>0]/ss
 assert A.sum() and B.sum()
 err=np.r_[f(A,B),f(B,A)]
 def box(p):
  x,y,w,h=cv2.boundingRect(p)
  return np.float64([x,y,x+w-1,y+h-1])/ss
 iou=(a&b).sum()/(a|b).sum()
 return dict(mean=round(float(err.mean()),3),p95=round(float(np.percentile(err,95)),3),
  edgeOffset=(box(b)-box(a)).round(2).tolist(),observed=box(a).round(2).tolist(),
  projected=box(b).round(2).tolist(),overlap=round(float(iou),5))
def make(path,out,ss=2,plots=False):
 C=read(root.parent/'docs/Type930Cameras.json')['views']
 car,glass=readmesh(path)
 rows=[]
 out.parent.mkdir(exist_ok=True,parents=True)
 for k,parts in observed.items():
  row=C[k];c=row['lens'];w,h=row['size']
  overlay=np.full((h*ss,w*ss,3),[36,26,18],np.uint8)
  for tag,loops in parts.items():
   target=mask(loops,(w,h),ss)
   mesh=texture(car[tag],c,(h,w),ss)
   if k=='pgf'and tag=='clear':mesh[:,:240*ss]=0
   trial=nearest(target,mesh,ss)
   rows.append(dict(view=k,part=tag,photo=row['photo'],**trial))
   for i,m in enumerate([mesh,target]):
    col=[(70,159,255),(141,222,88)][i]
    cv2.drawContours(overlay,cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],-1,col,ss+1,cv2.LINE_AA)
  if plots:
   x,y,w,h=(179,178,670,405)if k!='pgf'else (87,171,374,227)
   cv2.imwrite(str(out.parent/('930-outline-'+k+'.png')),overlay[ss*y:ss*(y+h),ss*x:ss*(x+w)])
 for k in ['pg'+ch for ch in 'cdefghi']:
  obs=next(x for x in read(root/(k+'.json'))if x['slot']==9)
  c=read(root/(k+'-lenses.json'))['9']['camera']
  side=int(np.sign(np.sin(np.deg2rad(c[0]))))
  t=mask(obs['glass'],(obs['width'],obs['height']),ss)
  mesh=np.zeros_like(t)
  for group in glass[side]:
   mesh|=texture(group,c,(obs['height'],obs['width']),ss)
  _,ids,stats,_=cv2.connectedComponentsWithStats(mesh,8)
  keep=stats[:,cv2.CC_STAT_AREA]>=20*ss*ss;keep[0]=0
  mesh=keep[ids].astype('uint8')
  rows.append(dict(view=k,part='sideglass',photo=obs['ref'],**nearest(t,mesh,ss)))
 means={tag:round(float(np.mean([q['mean'] for q in rows if q['part']==tag])),3)for tag in sorted(set(q['part']for q in rows))}
 payload=dict(source=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
  statistic='Pooled two-direction silhouette-edge distance in camera pixels. Cameras L, H, S use 1050px width and pg series 800px. Unoccluded material projections. Fitted observations are not independent.',ss=ss,rows=rows,means=means)
 # Sensitivity to a separate pose on the same photograph. Keep the original
 # optical fit in the main table. These six trials are never counted twice.
 extra=[]
 cam=C['A']['lens']
 for tag,loops in observed['pgf'].items():
  ref=mask(loops,(800,533),ss)
  mesh=texture(car[tag],cam,(533,800),ss)
  if tag=='clear':mesh[:,:240*ss]=0
  extra.append(dict(view='A',part=tag,photo=C['A']['photo'],**nearest(ref,mesh,ss)))
 payload['alternate']=extra
 out.write_text(json.dumps(payload,indent=1)+'\n')
 print(path,means,flush=True)
if __name__=='__main__':make(Path(sys.argv[1]),Path(sys.argv[2]),2,'--plots'in sys.argv)
