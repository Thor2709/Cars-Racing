"""Projected contours of the upright WLS. U and V share a fitted geometry
frame. The older oblique and independent cameras remain separate controls.
Black gasket, painted retaining bezel and bulb glare excluded from glass."""
import numpy as np
def box(l,t,r,b):return [[l,t],[r,t],[r,b],[l,b]]
def oval(l,t,r,b):
 a=np.arange(50)*np.pi*2./50
 return np.c_[(l+r)*.5+.5*(r-l)*np.cos(a),(t+b)*.5+.5*(b-t)*np.sin(a)].tolist()
observed={
'U':dict(
 glass=[oval(245,326,335,416),oval(781,326,865,417)],
 outer=[oval(239,320,341,428),oval(775,320,872,428)],
 crest=[[[549,404],[560,403],[573,404],[572,414],[562,421],[552,416]]],
 plate=[box(441,512,682,560)],
 indicator=[[[249,476],[314,479],[314,504],[249,498]],[[809,479],[867,476],[867,498],[809,504]]],
 light=[[[314,548],[374,551],[375,576],[314,574]],[[746,550],[806,548],[805,574],[746,576]]],
 opening=[[[299,544],[384,548],[387,583],[304,581]],[[739,547],[820,543],[813,579],[735,582]]],
 slot=[[[392,560],[732,560],[725,569],[402,569]],[[393,576],[729,576],[726,585],[399,586]]],
 wind=[[[318,261],[355,179],[374,154],[395,149],[461,143],[529,141],[651,148],[683,154],[699,163],[732,227],[747,262],[656,257],[535,254],[413,256]]]),
'V':dict(
 glass=[oval(277,363,363,452),oval(786,364,865,452)],
 outer=[oval(271,356,370,461),oval(779,356,872,461)],
 crest=[[[565,439],[578,438],[587,440],[587,451],[577,459],[566,452]]],
 plate=[box(462,552,689,595)],
 indicator=[[[282,513],[344,521],[344,543],[283,535]],[[809,520],[862,511],[862,534],[808,543]]],
 light=[[[345,581],[403,583],[404,606],[347,603]],[[749,583],[804,581],[803,604],[748,607]]],
 opening=[[[332,577],[410,582],[414,613],[338,608]],[[742,582],[818,576],[813,607],[738,611]]],
 slot=[[[417,594],[735,595],[728,602],[425,602]],[[420,607],[732,607],[730,615],[424,616]]],
 wind=[[[343,249],[386,144],[402,128],[427,121],[550,118],[660,121],[696,127],[710,135],[743,189],[763,248],[671,246],[558,244],[438,247]]])}

observed.update({
'N':dict(glass=[oval(541,379,596,442),oval(831,376,875,432)],
        outer=[oval(532,375,598,449),oval(820,373,877,438)],
        plate=[[[704,496],[826,488],[821,514],[701,525]]],
        indicator=[[[569,478],[622,480],[622,495],[570,493]]],
        light=[[[616,525],[657,525],[656,542],[616,543]],[[847,514],[874,512],[871,526],[845,528]]],
        opening=[[[609,522],[666,522],[664,547],[610,548]],[[845,512],[879,507],[875,528],[839,533]]],
        slot=[[[670,530],[843,517],[841,525],[671,535]],[[670,540],[841,529],[837,534],[671,546]]]),
'O':dict(glass=[oval(534,374,587,435),oval(805,343,850,399)],
        outer=[oval(526,370,589,440),oval(797,340,850,403)],
        plate=[[[689,480],[802,461],[798,488],[685,511]]],
        indicator=[[[563,472],[612,472],[613,487],[563,485]]],
        light=[[[606,515],[644,511],[643,525],[606,530]],[[823,484],[847,475],[844,488],[820,499]]],
        opening=[[[600,511],[654,507],[650,529],[600,533]],[[819,480],[849,469],[847,490],[817,502]]],
        slot=[[[657,514],[819,489],[817,496],[658,520]],[[656,524],[817,499],[815,504],[657,529]]]),
'P':dict(glass=[oval(605,412,650,475),oval(832,350,867,404)],
        outer=[oval(595,409,652,481),oval(821,347,866,408)],
        plate=[[[754,515],[846,481],[841,505],[749,541]]],
        indicator=[[[637,518],[685,516],[685,529],[636,532]]],
        light=[[[678,553],[712,548],[710,562],[674,568]]]),
'Q':dict(glass=[oval(404,313,495,420),oval(843,259,907,344)],
        outer=[oval(390,305,496,430),oval(830,251,908,353)],
        plate=[[[660,496],[844,462],[834,503],[653,550]]],
        indicator=[[[447,489],[542,490],[541,515],[449,514]]],
        light=[[[526,555],[587,550],[585,577],[520,583]]],
        opening=[[[513,551],[599,545],[596,582],[511,588]]],
        slot=[[[607,556],[859,508],[854,519],[608,565]],[[604,573],[850,524],[846,535],[605,582]]]),
'J':dict(glass=[oval(473,210,627,371)],outer=[oval(462,199,637,390)],
        crest=[[[1010,344],[1030,342],[1056,344],[1058,363],[1042,376],[1019,367]]],
        indicator=[[[489,472],[611,484],[610,531],[489,511]]],
        light=[[[606,605],[726,613],[724,660],[605,652]]],
        opening=[[[584,599],[744,609],[743,668],[590,659]]]),
'K':dict(glass=[oval(490,219,622,364)],outer=[oval(480,205,634,376)],
        crest=[[[125,337],[143,335],[160,336],[156,355],[136,373],[122,358]]],
        indicator=[[[505,492],[605,464],[605,490],[505,516]]],
        light=[[[407,584],[504,574],[500,598],[404,612]]],
        opening=[[[394,583],[520,569],[514,601],[391,615]]]),
'M':dict(glass=[oval(504,220,621,352)],outer=[oval(487,210,622,362)],
        crest=[[[192,398],[212,394],[232,396],[232,417],[218,432],[203,424]]],
        indicator=[[[583,469],[642,432],[639,453],[583,498]]],
        light=[[[507,574],[572,546],[573,568],[506,599]]],
        opening=[[[500,571],[581,538],[579,570],[498,606]]])})
def lens_shape(x,y,z,r,r2,cant,spread,s=1.):
 a=np.linspace(0.,2*np.pi,241)
 u=np.deg2rad(cant);v=np.deg2rad(spread)
 Z=r*np.cos(a)*s
 X=np.sin(u)*r2*np.sin(a)
 return np.c_[x+X*np.cos(v)+s*Z*np.sin(v),y+np.cos(u)*r2*np.sin(a),z*s+Z*np.cos(v)-s*X*np.sin(v)]

def mainlamp():
 from type930_front_view import xyz,project,base
 from scipy.optimize import least_squares
 import json
 views=json.loads((base/'docs/Type930FrontCameras.json').read_text())['views']
 initial=np.float64([292.,668.,610.,99.,111.,24.,1.])
 def res(x,c='glass'):
  parts=[(x-initial)/[17.,9.,6.,8.,8.,6.,3.]]
  for k in observed:
   for sg,ref in zip([-1.]if k in ('K','M')else [1.,-1.],observed[k][c]):
    p=project(xyz(lens_shape(*x,s=sg)),views[k]['lens'])
    parts.append(np.r_[p.min(0)-np.min(ref,axis=0),p.max(0)-np.max(ref,axis=0)]/(2.6 if k in 'QJKM'else 1.57))
  return np.concatenate(parts)
 for c in ('glass','outer'):
  solution=least_squares(res,initial,args=(c,),x_scale='jac',loss='soft_l1')
  print(c,solution.x.round(2))

from type930_check import mask,nearest,shape,texture,read,batches,decode,root
from pathlib import Path
import json,sys,hashlib,cv2

def readmesh(path):
 d,a=decode(path)
 raw=list(batches(d,a))
 basic={tag:{1:[],-1:[]}for tag in ['glass','light','indicator']}
 body={tag:[]for tag in ['wind','crest','plate']}
 front=next(q for q in d['asset']['extras']['inlays']if q['tag']=='crest')
 for part,m,v,n,f in raw:
  if part!='Shell':continue
  z,y,x=v[f].mean(1).T
  x=x+2068.
  if m=='Clear':
   for s in (-1.,1.):
    base=(z*s>310.)&(x<480.)
    basic['glass'][s].append((v,f[base&(y>505.)]))
    basic['light'][s].append((v,f[base&(y<320.)]))
  if m=='Amber glass':
   for s in (-1.,1.):
    basic['indicator'][s].append((v,f[(z*s>450.)&(y>366.)&(y<487.)&(x<360.)]))
  if m=='Art':body['plate'].append((v,f[(np.abs(z)<280.)&(x<56.)&(y<434.)]))
  if m=='Glass':body['wind'].append((v,f[(x<2067.)&(abs(n[f].mean(1)[:,0])<.678)]))
  if m==front['material']:
   lo=front['first'];hi=lo+front['count']
   body['crest'].append((v,f[(f.min(1)>=lo)&(f.max(1)<hi)]))
 tracks={k:{side:shape(values) for side,values in tag.items()}for k,tag in basic.items()}
 return tracks,{k:shape(v)for k,v in body.items()}
def measure(path,out,ss=2):
 cams=read(root.parent/'docs/Type930FrontCameras.json')['views']
 from porsche_lamps import lenses
 car,body=readmesh(path);tot=[]
 obs=observed.copy()
 obs.update(B=dict(glass=[oval(349,432,412,495),oval(730,435,791,499)]),
            E=dict(glass=[oval(300,432,370,504),oval(736,430,806,504)]))
 for k in ('pgg','pgh','pgi'):
  obs[k]=dict(glass=[oval(*args)for args in lenses[cams[k]['photo']]])
 for k,parts in obs.items():
  v=cams[k];w,h=v['size'];lens=v['lens']
  plot=k in ('U','B','E','J','P','pgg','pgh','pgi')
  if plot:
   overlay=np.full((h*ss,w*ss,3),[39,28,22],np.uint8)
  for tag,loops in parts.items():
   if tag not in car and tag not in body:continue
   planar=tag in body
   for j,loop in enumerate(loops):
    side=0 if planar else -1 if k in ('M','K')or j else 1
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
 if len(sys.argv)==1:mainlamp()
 else:measure(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve())
