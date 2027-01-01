"""Rear projections of the exported 951. Point coordinates are in the
uncropped 1072-wide owners' review copies. See Type951Tail.md.
Lamp and script measurements refer to the convex outer envelope. All
drawings are fixed once for every iteration. Body units are millimetres."""
from type930_front_check import oval,box
from type930_check import mask,nearest,shape,texture,read,batches,decode,root
from pathlib import Path
import json,sys,hashlib,cv2
import numpy as np
def pair(a,b):return [box(*a),box(*b)]
def lamp(x,y,x1,y1,left):
 # Clip the two upper corners on the outboard lens.
 s=(x1-x)*.043
 return [[x+s*left,y],[x1-s*(1-left),y],[x1,y1],[x,y1]]
observed={
 'T':dict(
  cluster=[lamp(226,409,418,482,1),lamp(709,409,902,482,0)],
  clear=pair((294,411,352,444),(774,411,831,445)),
  amber=[[[237,410],[291,411],[291,445],[232,442]],[[836,410],[889,409],[895,442],[835,445]]],
  plate=[box(437,425,687,478)],
  script=[[[706,366],[801,365],[812,373],[809,379],[713,379]]],
  glass=[[[273,301],[310,242],[333,214],[352,207],[503,202],[771,208],[806,215],[864,306]]],
  wing=[[[258,308],[335,301],[802,305],[871,310],[871,335],[863,346],[270,346],[260,340]]]),
 'L':dict(
  cluster=[[[554,398],[700,393],[697,450],[534,456]],[[889,383],[981,378],[984,430],[887,437]]],
  clear=[[[611,398],[655,396],[653,422],[611,424]],[[930,383],[962,381],[962,404],[929,405]]],
  amber=[[[555,399],[606,399],[605,424],[544,425]],[[964,382],[980,380],[982,402],[965,404]]],
  plate=[[[706,403],[869,396],[874,434],[711,444]]],
  script=[[[884,348],[943,346],[948,354],[939,358],[885,358]]],
  glass=[[[436,239],[469,229],[576,224],[715,223],[760,231],[913,300],[598,312],[454,307],[438,302]]]),
 'M':dict(
  cluster=[[[601,392],[714,389],[712,433],[583,438]],[[865,384],[931,381],[932,423],[861,427]]],
  clear=[[[647,392],[680,391],[679,411],[646,412]],[[891,384],[915,384],[915,401],[891,403]]],
  amber=[[[601,393],[643,393],[643,412],[594,412]],[[917,384],[930,382],[930,401],[917,402]]],
  plate=[[[717,398],[844,393],[848,424],[723,430]]],
  script=[[[855,356],[901,356],[905,361],[896,365],[856,365]]]),
 'K':dict(
  cluster=[[[145,379],[507,322],[498,475],[284,529],[174,543],[80,540]]],
  clear=[[[311,371],[409,349],[406,416],[309,435]]],
  amber=[[[153,379],[301,370],[302,435],[227,448],[153,452],[116,450]]],
  plate=[[[507,350],[797,284],[814,375],[523,454]]],
  script=[[[820,176],[897,164],[918,173],[914,185],[843,200]]]),
 'J':dict(
  cluster=[[[349,294],[493,290],[955,249],[930,472],[551,531],[378,548],[270,529]]],
  amber=[[[353,297],[487,300],[602,296],[599,410],[450,416],[315,406]]],
  clear=[[[617,300],[783,277],[783,380],[614,404]]]),
 'V':dict(
  cluster=[None,[[294,317],[714,314],[725,324],[754,472],[741,480],[295,485]]],
  clear=[None,box(445,320,584,396)],
  amber=[None,[[596,319],[706,317],[724,323],[739,390],[594,396]]],
  script=[[[291,216],[454,213],[522,223],[536,232],[533,242],[516,249],[311,246]]]),
 'A':dict(
  cluster=[lamp(199,329,389,403,1),lamp(688,329,882,403,0)],
  clear=pair((264,331,323,365),(755,330,814,362)),
  amber=pair((204,331,260,363),(818,331,875,360)),
  wing=[[[231,228],[238,220],[804,217],[848,222],[846,260],[834,264],[244,266],[234,262]]],
  glass=[[[252,219],[309,152],[328,146],[510,136],[754,142],[778,153],[827,219]]]),
 'B':dict(
  cluster=[lamp(338,441,457,487,1),lamp(649,443,764,488,0)],
  clear=pair((377,444,414,464),(690,444,725,464)),
  amber=pair((340,444,374,463),(730,444,761,463)),
  wing=[[[355,375],[745,377],[745,393],[736,401],[366,401],[356,395]]],
  glass=[[[367,374],[413,313],[445,306],[651,306],[683,311],[729,375]]],
  script=[box(646,411,714,420)]),
 'C':dict(
  cluster=[lamp(303,430,434,480,1),lamp(648,433,774,482,0)],
  clear=pair((349,432,388,454),(693,435,735,457)),
  amber=pair((308,431,343,452),(739,435,773,457)),
  wing=[[[326,357],[753,360],[753,379],[744,386],[337,383],[326,379]]],
  script=[box(645,402,719,414)]),
 'D':dict(
  cluster=[lamp(313,438,435,484,1),lamp(630,441,752,487,0)],
  clear=pair((357,439,393,460),(672,443,708,462)),
  amber=pair((320,439,351,460),(714,443,745,462)),
  wing=[[[334,370],[731,374],[729,391],[722,398],[339,395],[333,390]]],
  glass=[[[346,369],[386,313],[409,308],[541,303],[674,310],[687,317],[720,371]]],
  script=[box(628,412,695,424)]),
 'E':dict(
  cluster=[[[79,345],[150,345],[151,398],[76,397]],[[313,343],[445,343],[452,348],[469,400],[315,399]]],
  clear=pair((91,347,116,370),(353,345,391,370)),
  amber=[box(76,348,86,369),[[396,345],[446,345],[458,370],[396,370]]]),
 'F':dict(
  cluster=[[[627,367],[760,368],[757,422],[606,422]],[[926,370],[996,370],[997,418],[924,421]]],
  clear=pair((685,369,721,391),(955,371,981,393)),
  amber=[[[631,366],[680,367],[679,391],[619,391]],box(986,372,996,393)]),
 'G':dict(
  cluster=[[[56,349],[116,360],[119,404],[58,393]],[[250,383],[368,393],[377,397],[395,442],[349,445],[257,434]]],
  clear=[[[66,354],[86,357],[87,375],[68,372]],[[286,390],[317,392],[320,416],[286,411]]],
  amber=[[[56,350],[62,351],[64,372],[57,371]],[[322,394],[369,395],[383,417],[324,418]]],
  glass=[[[105,285],[292,184],[344,178],[497,190],[552,208],[546,271],[532,284],[354,316],[240,302]]]),
 'H':dict(
  cluster=[[[59,339],[117,353],[120,398],[61,386]],[[255,380],[370,390],[378,393],[395,440],[348,442],[258,430]]],
  clear=[[[68,345],[88,349],[90,371],[69,366]],[[289,386],[319,390],[321,413],[289,409]]],
  amber=[[[60,341],[64,343],[66,364],[60,362]],[[324,392],[370,392],[383,413],[324,413]]]),
 'I':dict(
  cluster=[[[224,404],[274,407],[274,441],[224,437]],[[391,414],[489,416],[504,457],[393,453]]],
  amber=[box(224,405,229,420),[[451,418],[490,418],[497,436],[452,436]]],
  clear=pair((233,408,248,422),(421,418,448,435)),
  script=[[[394,387],[442,391],[441,396],[394,391]]])}
def readmesh(path):
 d,a=decode(path)
 basic={tag:{1:[],-1:[]}for tag in ['cluster','clear','amber']}
 body={tag:[]for tag in ['glass','wing','script','plate']}
 logo=next(q for q in d['asset']['extras']['inlays']if q['tag']=='script')
 for part,m,v,n,f in batches(d,a):
  if part!='Shell':continue
  z,y,x=v[f].mean(1).T
  x=x+2040.
  if m in ('Reverse','Amber','Tail and brake','Brake','Reflector','Ruby facets','Fog well'):
   for s in (-1,1):
    base=(z*s>275.)&(x>3650.)
    basic['cluster'][s].append((v,f[base]))
    if m in ('Reverse','Amber'):
     basic['clear'if m=='Reverse'else 'amber'][s].append((v,f[base]))
  if m=='Art':body['plate'].append((v,f[(np.abs(z)<277.)&(x>3980.)&(y>573.)&(y<790.)]))
  if m=='Rubber':
   body['wing'].append((v,f[(x>3912.)&(y>850.)&(y<1014.)]))
  if m=='Privacy':
   # The rear screen is the largest connected region. The side light
   # extends past the forward edge, so station alone cannot separate it.
   from scipy.sparse import csr_matrix
   from scipy.sparse.csgraph import connected_components
   A=csr_matrix((np.ones(f.size),(f.ravel(),np.roll(f,1,axis=1).ravel())),shape=(len(v),len(v)))
   _,labels=connected_components(A,directed=False)
   body['glass'].append((v,f[labels[f[:,0]]==labels[v[:,2].argmax()]]))
  if m==logo['material']:
   lo=logo['first'];hi=lo+logo['count']
   body['script'].append((v,f[(f.min(1)>=lo)&(f.max(1)<hi)]))
 tracks={k:{side:shape(values) for side,values in tag.items()}for k,tag in basic.items()}
 return tracks,{k:shape(v)for k,v in body.items()}
def measure(path,out,ss=2):
 cams=read(root.parent/'docs/Type951TailCameras.json')['views']
 car,body=readmesh(path);tot=[]
 obs=observed.copy()
 for k,parts in obs.items():
  v=cams[k];w,h=v['size'];lens=v['lens']
  plot=k in ('T','L','J','V','K','A','B','D','H','I')
  if plot:
   overlay=np.full((h*ss,w*ss,3),[39,28,22],np.uint8)
  for tag,loops in parts.items():
   if tag not in car and tag not in body:continue
   planar=tag in body
   for j,loop in enumerate(loops):
    if loop is None:continue
    side=0 if planar else 1 if j else -1
    src=body[tag]if planar else car[tag][side]
    # Score only a crop enclosing both outlines to reduce raster costs.
    from match import project
    uv=np.vstack([project(src.p,lens),np.float64(loop)])
    x0,y0=np.maximum(0,np.floor(uv.min(0)-7.)).astype(int)
    x1,y1=np.minimum([w,h],np.ceil(uv.max(0)+7.)).astype(int)
    c=np.float64(lens)
    c[5:7]-=[x0,y0]
    if len(c)==9:c[7:9]-=[x0,y0]
    ref=mask([np.float64(loop)-[x0,y0]],(x1-x0,y1-y0),ss)
    img=texture(src,c,(y1-y0,x1-x0),ss)
    if tag in ('cluster','script','wing'):
     hull=cv2.convexHull(cv2.findNonZero(img))
     cv2.fillConvexPoly(img,hull,1)
     cv2.fillConvexPoly(ref,cv2.convexHull(cv2.findNonZero(ref)),1)
    trial=nearest(ref,img,ss)
    for key in ('observed','projected'):
     trial[key]=(np.array(trial[key])+[x0,y0,x0,y0]).tolist()
    if plot:
     patch=overlay[y0*ss:y1*ss,x0*ss:x1*ss]
     for mat,col in [(ref,(143,248,126)),(img,(41,157,255))]:
      cv2.drawContours(patch,cv2.findContours(mat,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0],
        -1,col,ss+1,cv2.LINE_AA)
    tot.append(dict(view=k,photo=v['photo'],part=tag,side=side,width=w,**trial))
  if plot:
   out.parent.mkdir(exist_ok=True,parents=True)
   img=cv2.resize(overlay,(w,h),interpolation=cv2.INTER_AREA)
   cv2.imwrite(str(out.parent/('focus-'+k+'.png')),img)
 data=dict(sha256=hashlib.sha256(path.read_bytes()).hexdigest(),traces=tot)
 out.parent.mkdir(parents=True,exist_ok=True)
 out.write_text(json.dumps(data,indent=1)+'\n')
 print(path,len(tot),round(np.mean([t['mean']for t in tot]),3))
 for tag in list(car)+list(body):
  use=[t for t in tot if t['part']==tag]
  print(tag,len(use),round(np.mean([t['mean']for t in use]),2),np.median([t['edgeOffset'] for t in use],axis=0))
if __name__=='__main__':
 measure(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve())
