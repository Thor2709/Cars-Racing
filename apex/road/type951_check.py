"""Fixed-camera contour check on physical 951 GLBs.
Shared lenses only on alternative market cars. Two distant headlamps
on the oblique US image include limited glare. No colour comparison."""
from type930_front_check import oval,box
from type930_check import mask,nearest,shape,texture,read,batches,decode,root
from pathlib import Path
import json,sys,hashlib,cv2
import numpy as np
observed={
'U':dict(glass=[oval(262,346,340,423),oval(713,345,790,421)],
  light=[box(241,493,373,532),box(678,491,810,529)],
  indicator=[box(240,465,372,483),box(678,462,811,481)],
  plate=[box(408,484,642,532)],
  crest=[[[512,381],[525,380],[537,381],[536,389],[525,394],[515,390]]],
  wind=[[[277,293],[310,225],[335,191],[362,184],[525,181],[663,184],[695,189],[717,207],[759,291],[652,287],[519,285],[398,286]]]),
'D':dict(light=[box(257,512,391,550),box(697,510,830,549)],
  indicator=[box(256,483,389,501),box(697,481,831,499)],
  plate=[box(425,503,661,550)],
  crest=[[[531,396],[554,396],[554,404],[543,410],[532,405]]],
  wind=[[[286,297],[328,204],[351,184],[392,179],[539,176],[677,179],[708,183],[725,197],[790,297],[662,289],[541,287],[401,290]]]),
'J':dict(light=[box(510,487,748,550)],indicator=[box(511,436,749,466)],
 crest=[[[960,292],[982,290],[1005,291],[1004,302],[986,313],[966,307]]]),
'K':dict(glass=[oval(525,245,764,482)],indicator=[[[461,622],[917,644],[923,704],[463,680]]]),
'N':dict(light=[[[638,492],[743,487],[741,516],[637,521]],[[927,472],[983,466],[980,493],[925,500]]],
 indicator=[[[639,469],[744,465],[744,478],[640,482]],[[929,453],[981,446],[981,459],[929,465]]],
 crest=[[[786,394],[800,392],[806,398],[805,403],[794,401]]],
 plate=[[[769,478],[909,468],[902,503],[763,515]]]),
'O':dict(light=[[[69,483],[127,487],[129,510],[71,506]],[[321,499],[431,503],[432,529],[324,526]]],
 indicator=[[[67,458],[126,462],[127,475],[68,471]],[[321,475],[430,479],[430,492],[320,488]]],
 crest=[[[254,401],[271,401],[265,407],[254,411],[250,410]]],
 plate=[[[146,478],[290,489],[295,523],[152,514]]]),
'A':dict(glass=[oval(224,311,316,399),oval(759,310,849,398)],
  indicator=[box(195,451,353,471),box(718,447,876,468)],
  crest=[[[523,352],[550,352],[549,362],[536,368],[525,363]]]),
'B':dict(glass=[oval(217,310,314,402),oval(761,310,854,399)],
  indicator=[box(190,456,351,476),box(722,449,879,471)],
  crest=[[[523,352],[550,352],[549,362],[536,368],[525,363]]]),
'C':dict(indicator=[box(250,469,383,486),box(689,467,818,484)],
 crest=[[[525,386],[546,386],[545,394],[535,399],[526,394]]]),
'E':dict(indicator=[box(229,476,370,493),box(699,475,837,492)],
 crest=[[[522,386],[546,386],[545,395],[534,400],[524,395]]]),
'F':dict(light=[[[328,537],[421,539],[422,565],[329,561]],[[639,540],[729,536],[728,560],[639,564]]],
 indicator=[[[328,516],[421,519],[422,532],[329,529]],[[639,518],[729,514],[729,527],[638,531]]],
 crest=[[[519,454],[535,454],[534,460],[528,464],[520,461]]]),
'G':dict(light=[[[355,527],[447,531],[447,558],[356,553]],[[666,531],[758,527],[758,553],[666,558]]],
 indicator=[[[354,508],[449,513],[449,525],[354,521]],[[668,513],[758,508],[758,520],[667,525]]],
 crest=[[[548,445],[565,445],[564,452],[557,456],[549,453]]]),
'H':dict(light=[[[338,538],[430,542],[430,566],[339,563]],[[642,542],[731,537],[731,562],[642,566]]],
 indicator=[[[338,518],[431,522],[431,534],[338,530]],[[644,522],[732,519],[732,531],[644,534]]],
 crest=[[[527,458],[543,458],[542,465],[536,469],[529,465]]]),
'pgd':dict(glass=[oval(105,320,124,355),oval(234,320,266,362)])}
def readmesh(path):
 d,a=decode(path)
 raw=list(batches(d,a))
 basic={tag:{1:[],-1:[]}for tag in ['glass','light','indicator']}
 body={tag:[]for tag in ['wind','crest','plate']}
 front=next(q for q in d['asset']['extras']['inlays']if q['tag']=='crest')
 for part,m,v,n,f in raw:
  z,y,x=v[f].mean(1).T
  x=x+2040.
  if part.startswith('Pod')and m=='Clear':
   basic['glass'][int(np.sign(z[0]))].append((v,f))
  if part!='Shell':continue
  if m in ('Clear','Amber glass'):
   for s in (-1,1):
    base=(z*s>310.)&(x<180.)
    tag='light' if m=='Clear' else 'indicator'
    basic[tag][s].append((v,f[base]))
  if m=='Art':body['plate'].append((v,f[(np.abs(z)<280.)&(x<56.)&(y<474.)]))
  if m=='Glass':body['wind'].append((v,f[(x<2200.)&(abs(n[f].mean(1)[:,0])<.678)]))
  if m==front['material']:
   lo=front['first'];hi=lo+front['count']
   body['crest'].append((v,f[(f.min(1)>=lo)&(f.max(1)<hi)]))
 tracks={k:{side:shape(values) for side,values in tag.items()}for k,tag in basic.items()}
 return tracks,{k:shape(v)for k,v in body.items()}
def measure(path,out,ss=2):
 cams=read(root.parent/'docs/Type951Cameras.json')['views']
 car,body=readmesh(path);tot=[]
 obs=observed.copy()
 for k,parts in obs.items():
  v=cams[k];w,h=v['size'];lens=v['lens']
  plot=k in ('U','D','K','O','A','G','pgd')
  if plot:
   overlay=np.full((h*ss,w*ss,3),[39,28,22],np.uint8)
  for tag,loops in parts.items():
   if tag not in car and tag not in body:continue
   planar=tag in body
   for j,loop in enumerate(loops):
    side=0 if planar else -1 if j else 1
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
