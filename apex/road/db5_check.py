"""Compare DB5 standard apertures. Outer lens, inner glass, pilot,
blade and gate are physical components. Compare both meshes at the
same 1070 px working width. Measurements include perspective and
differences between cars. Occluded and uncertain edges omitted."""
from type930_front_check import oval,box
from type930_check import mask,nearest,shape,texture,read,batches,decode,root
from pathlib import Path
import json,sys,hashlib,cv2
import numpy as np
observed={
'G':dict(
 cover=[oval(239,273,324,360),oval(757,269,843,360)],
 beam=[oval(246,290,312,356),oval(765,288,834,355)],
 pilot=[oval(270,372,294,396),oval(789,374,812,398)],
 crest=[[[516,279],[562,279],[558,283],[542,286],[522,283]]],
 gate=[[[332,382],[336,368],[344,361],[377,349],[392,341],[410,326],[429,318],[481,313],[540,310],[601,313],[645,317],[664,323],[675,329],[695,346],[729,358],[741,363],[747,373],[749,390],[742,406],[658,411],[537,411],[348,408],[337,403]]],
 blade=[[[206,442],[211,434],[228,426],[254,424],[274,424],[309,431],[369,431],[453,429],[540,428],[707,430],[757,431],[792,425],[824,425],[851,429],[861,437],[863,448],[856,457],[843,462],[815,465],[783,463],[752,456],[544,456],[332,456],[290,464],[256,463],[222,457],[212,452]]],
 oil=[[[444,476],[448,465],[456,460],[485,459],[618,459],[627,463],[632,477],[630,486],[621,493],[458,492],[449,486]]],
 wind=[[[298,242],[334,156],[342,143],[367,132],[457,127],[543,124],[651,128],[709,136],[721,145],[737,170],[775,240],[649,228],[562,224],[452,226]]]),
'F':dict(
 cover=[oval(380,470,433,527),oval(710,467,763,524)],
 beam=[oval(384,480,427,522),oval(716,478,758,521)],
 pilot=[oval(402,536,416,550),oval(729,533,744,547)],
 crest=[[[555,476],[587,475],[580,479],[571,480],[562,479]]],
 gate=[[[441,539],[444,530],[451,526],[473,519],[481,514],[495,502],[512,497],[566,493],[614,494],[638,497],[649,503],[663,515],[691,523],[701,530],[703,538],[699,550],[690,555],[647,557],[542,558],[460,557],[447,555]]],
 blade=[[[365,575],[374,566],[398,562],[438,566],[572,565],[712,564],[746,559],[768,562],[777,570],[770,580],[752,586],[712,583],[440,586],[412,590],[390,588],[372,583]]],
 wind=[[[417,436],[442,379],[447,371],[465,365],[564,360],[671,365],[686,371],[702,401],[718,436],[563,425]]]),
'E':dict(
 cover=[[[529,325],[533,313],[541,306],[552,306],[567,311],[585,328],[595,345],[598,362],[592,372],[578,378],[563,375],[550,367],[538,352]],
 [[908,327],[912,313],[922,305],[934,305],[948,314],[960,331],[969,354],[967,369],[958,377],[946,378],[929,370],[918,355]]],
 beam=[oval(535,320,588,373),oval(913,322,955,373)],
 pilot=[oval(569,389,587,407),oval(942,389,958,406)],
 crest=[[[747,312],[780,313],[782,315],[770,317],[759,317]]],
 gate=[[[615,399],[619,387],[626,381],[656,368],[679,351],[698,343],[732,339],[767,338],[823,342],[849,348],[882,373],[907,381],[913,394],[909,411],[897,417],[629,419],[620,414]]],
 blade=[[[488,446],[499,438],[544,429],[568,427],[614,436],[887,438],[961,430],[977,436],[983,445],[974,457],[956,462],[934,463],[890,457],[616,457],[570,463],[510,457],[492,453]]],
 oil=[oval(694,459,832,486)]),
'H':dict(
 cover=[[[710,339],[713,330],[718,327],[730,331],[747,347],[754,360],[759,376],[754,385],[743,384],[725,370],[715,355]],
 [[946,342],[951,333],[962,332],[973,340],[985,356],[991,379],[988,386],[978,386],[965,378],[955,363]]],
 pilot=[oval(747,394,760,408),oval(978,398,989,411)],
 gate=[[[775,400],[777,393],[784,387],[805,379],[819,364],[839,356],[867,354],[903,355],[925,361],[938,379],[953,390],[955,403],[949,414],[782,416]]],
 blade=[[[675,440],[678,437],[700,431],[730,427],[750,426],[778,432],[946,433],[981,427],[1001,433],[1005,440],[995,452],[978,455],[950,451],[780,450],[748,457],[705,454],[682,449]]],
 crest=[[[857,333],[881,333],[882,335],[872,337],[863,337]]]),
'M':dict(
 cover=[[[104,378],[114,358],[127,345],[139,341],[146,344],[145,356],[134,377],[120,390],[110,393],[103,388]],
 [[330,376],[340,356],[354,341],[366,335],[373,339],[373,350],[365,369],[354,383],[340,391],[331,388]]],
 pilot=[oval(103,401,114,415),oval(332,400,345,414)],
 gate=[[[132,407],[135,396],[150,388],[168,371],[183,366],[214,362],[255,364],[270,368],[286,383],[311,395],[316,404],[311,419],[140,422]]],
 crest=[[[207,343],[232,342],[228,346],[219,347],[211,345]]],
 blade=[[[84,440],[89,434],[101,430],[119,433],[142,438],[277,437],[313,435],[341,430],[392,436],[409,441],[405,450],[370,454],[336,457],[304,452],[135,451],[107,455],[94,451]]]),
'B':dict(
 cover=[[[172,421],[178,400],[194,383],[207,375],[221,377],[223,392],[218,411],[203,428],[188,436],[176,434]],
 [[478,409],[481,394],[494,376],[509,365],[524,361],[536,366],[540,377],[536,397],[522,416],[505,425],[489,425],[481,421]]],
 pilot=[oval(174,445,189,459),oval(488,441,503,459)],
 crest=[[[313,377],[340,376],[341,379],[329,381],[316,380]]],
 gate=[[[217,447],[221,437],[235,429],[252,423],[264,408],[281,401],[313,398],[360,395],[388,398],[401,402],[423,418],[453,427],[469,440],[465,462],[449,468],[235,471],[222,464]]]),
'Q':dict(
 cover=[[[162,280],[165,250],[181,215],[201,195],[218,190],[231,197],[239,219],[234,252],[221,279],[201,299],[182,307],[168,302]],
 [[668,395],[670,367],[683,332],[705,305],[734,290],[756,290],[775,300],[787,324],[788,352],[778,386],[755,420],[730,437],[704,442],[684,436],[673,421]]],
 pilot=[oval(164,321,185,343),oval(677,465,709,496)],
 crest=[[[373,263],[415,270],[421,274],[406,276],[394,276],[375,268]]],
 gate=[[[237,330],[240,315],[259,311],[273,301],[280,292],[294,290],[325,293],[382,302],[481,325],[530,345],[547,358],[571,385],[604,404],[635,417],[645,435],[644,460],[631,471],[607,474],[545,462],[458,441],[340,404],[276,378],[246,359]]]),
'K':dict(
 cover=[[[362,149],[364,124],[375,98],[394,84],[414,77],[438,79],[466,87],[493,104],[513,125],[531,155],[542,184],[544,218],[537,242],[524,263],[502,277],[482,282],[462,279],[436,271],[410,253],[388,227],[372,199],[364,174]]],
 beam=[oval(378,120,511,256)],
 pilot=[oval(474,310,521,361)],
 crest=[[[925,104],[1000,103],[1009,108],[985,114],[967,114],[937,110]]]),
'A':dict(cover=[[],oval(492,177,702,402)],beam=[[],oval(519,222,680,382)],pilot=[[],oval(563,438,615,492)]),
'D':dict(gate=[[[27,428],[33,403],[45,389],[78,375],[126,360],[174,329],[204,300],[227,288],[272,277],[353,264],[442,257],[535,255],[684,259],[791,273],[848,287],[875,304],[912,338],[951,355],[1015,374],[1036,389],[1047,416],[1044,448],[1034,470],[1026,479],[1006,488],[957,492],[753,500],[547,506],[300,504],[109,502],[70,500],[49,492],[34,471]]],
 crest=[[[471,186],[590,185],[583,193],[532,201],[481,193]]])}

def pieces(v,f):
 from scipy.sparse import coo_matrix
 from scipy.sparse.csgraph import connected_components
 graph=coo_matrix((np.ones(len(f)*3),(f.ravel(),np.roll(f,1,axis=1).ravel())),shape=(len(v),len(v)))
 count,labels=connected_components(graph,directed=False)
 labels=labels[f[:,0]]
 sizes=np.bincount(labels)
 for j in np.flatnonzero(sizes>=48):
  faces=f[labels==j]
  z,y,x=v[np.unique(faces)].T
  yield faces,z,y,x+2032.5
def readmesh(path):
 d,a=decode(path)
 basic={tag:{1:[],-1:[]}for tag in ['cover','beam','pilot']}
 body={tag:[]for tag in ['blade','oil','gate','crest','wind']}
 front=next(q for q in d['asset']['extras']['inlays']if q['tag']=='crest')
 for part,m,v,n,f in batches(d,a):
  if part!='Shell':continue
  if m==front['material']:
   lo=front['first'];hi=lo+front['count']
   body['crest'].append((v,f[(f.min(1)>=lo)&(f.max(1)<hi)]))
  if m=='Glass':
   z,y,x=v[f].mean(1).T
   body['wind'].append((v,f[(x+2032.5<2350.)&(abs(n[f].mean(1)[:,0])<.76)]))
  if m not in ['Clear','Bright']:continue
  for faces,z,y,x in pieces(v,f):
   if x.min()>550.:continue
   if m=='Clear':
    if abs(z.mean())<469.:continue
    tag='pilot' if y.mean()<575. else 'cover' if np.ptp(y)>195. else 'beam'
    basic[tag][int(np.sign(z.mean()))].append((v,faces))
   elif np.ptp(z)>1480.:body['blade'].append((v,faces))
   elif np.ptp(z)>435 and y.min()>423. and y.max()>663. and np.ptp(y)>191.:
    body['gate'].append((v,faces))
   elif np.ptp(z)>430. and y.max()<370. and y.min()<300.:
    body['oil'].append((v,faces))
 tracks={k:{side:shape(values) for side,values in tag.items()}for k,tag in basic.items()}
 return tracks,{k:shape(v)for k,v in body.items()}
def measure(path,out,ss=2):
 cams=read(root.parent/'docs/DB5Cameras.json')['views']
 car,body=readmesh(path);tot=[]
 obs=observed.copy()
 for k,parts in obs.items():
  v=cams[k];w,h=v['size'];lens=v['lens']
  plot=k in ('E','D','K','Q','A','G','H')
  if plot:
   overlay=np.full((h*ss,w*ss,3),[39,28,22],np.uint8)
  for tag,loops in parts.items():
   if tag not in car and tag not in body:continue
   planar=tag in body
   for j,loop in enumerate(loops):
    if not loop:continue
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
