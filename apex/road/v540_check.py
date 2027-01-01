"""Fixed-view comparisons of the first production V8 Vantage and
contemporary variants. Use actual metal rims, lenses and enamel from
the master and race GLBs. Measurements include perspective and variant
differences. Omit obscured contours where a comparison would mislead."""
from type930_front_check import oval,box
from type930_check import mask,nearest,shape,texture,read,batches,decode,root
from pathlib import Path
import json,sys,hashlib,cv2
import numpy as np
observed={
'L':dict(
 tail=[box(694,363,786,396),box(312,359,405,390)],
 backup=[box(695,365,717,394),box(383,360,404,389)],
 amberBack=[box(717,365,744,393),box(358,360,383,389)],
 ruby=[box(744,365,786,394),box(312,360,358,389)],
 reflector=[box(655,469,688,491),box(409,463,443,485)],
 outlet=[oval(696,467,723,493),oval(373,459,400,486)],
 rearPlate=[[[471,458],[633,459],[633,493],[471,492]]],
 strip=[[[268,433],[278,425],[300,422],[549,425],[799,431],[818,433],[826,440],[818,447],[782,448],[549,445],[300,440],[275,439]]],
 wings=[[[532,326],[568,326],[564,331],[552,334],[538,331]]]),
'U':dict(
 tail=[[[428,374],[499,381],[500,409],[427,403]],[[162,344],[225,349],[224,373],[161,369]]],
 backup=[[[429,374],[446,376],[445,404],[428,402]],[[208,348],[224,350],[224,373],[207,372]]],
 amberBack=[[[446,376],[465,378],[464,405],[445,404]],[[191,346],[207,348],[207,372],[191,370]]],
 ruby=[[[465,378],[499,381],[500,409],[464,405]],[[162,344],[191,346],[191,370],[161,369]]],
 reflector=[[[391,462],[419,466],[418,484],[390,480]],[[219,435],[243,438],[243,455],[219,452]]],
 outlet=[oval(426,468,448,488),oval(195,432,210,448)],
 rearPlate=[[[268,438],[383,452],[382,480],[267,465]]],
 strip=[[[141,397],[158,391],[206,395],[345,413],[514,433],[566,439],[573,446],[528,456],[455,450],[300,429],[153,404]]],
 wings=[[[307,329],[334,333],[332,335],[323,339],[313,336]]]),
'H':dict(
 tail=[[[895,406],[935,408],[934,426],[894,425]],[[727,399],[770,401],[770,421],[727,419]]],
 backup=[box(895,407,907,424),box(761,402,770,419)],
 amberBack=[box(907,407,918,425),box(749,401,761,419)],
 ruby=[box(918,408,935,425),box(727,400,749,419)],
 rearPlate=[[[797,461],[866,462],[866,492],[795,490]]],
 wings=[[[829,382],[848,382],[844,385],[838,388],[832,385]]]),
'F':dict(
 tail=[[[640,298],[654,285],[894,239],[910,243],[919,256],[919,354],[914,369],[650,424],[637,419]]],
 backup=[[[652,298],[663,292],[723,281],[736,289],[733,405],[656,420],[647,415]]],
 amberBack=[[[736,280],[801,267],[812,273],[807,388],[733,405]]],
 ruby=[[[813,267],[909,250],[917,255],[917,356],[912,369],[809,388]]],
 wings=[[[163,229],[301,208],[293,222],[266,244],[226,258],[209,261],[178,253]]]),

'G':dict(
 beam=[oval(219,292,299,369),oval(785,292,864,370)],
 drive=[oval(374,295,451,375),oval(639,297,716,375)],
 amber=[box(256,416,291,437),box(796,417,831,438)],
 clear=[box(237,416,256,437),box(830,418,849,438)],
 crest=[[[520,257],[568,257],[562,261],[544,263],[528,261]]],
 gate=[[[323,349],[324,325],[329,316],[335,312],[365,309],[378,304],[386,296],[393,295],[545,292],[696,296],[705,297],[716,305],[725,308],[750,312],[759,318],[763,336],[762,362],[756,370],[750,374],[544,375],[336,372],[327,368],[323,360]]],
 blade=[[[167,393],[173,387],[222,385],[410,385],[544,385],[859,385],[903,386],[913,392],[913,398],[902,403],[855,406],[704,406],[546,406],[380,405],[236,405],[187,403],[171,400]]],
 wind=[[[215,229],[244,167],[282,105],[293,95],[326,89],[522,85],[700,89],[763,93],[778,105],[831,193],[849,231],[606,220],[444,220]]]),
'S':dict(
 beam=[oval(274,391,331,449),oval(677,395,734,455)],
 drive=[oval(382,399,437,452),oval(568,400,623,456)],
 amber=[box(300,479,323,493),box(681,488,704,502)],
 clear=[box(286,479,300,493),box(704,489,718,503)],
 crest=[[[486,372],[522,372],[517,375],[504,377],[490,375]]],
 gate=[[[345,425],[348,412],[353,407],[377,405],[384,400],[392,397],[515,397],[613,400],[621,406],[630,409],[653,412],[660,420],[661,442],[658,451],[651,456],[505,454],[355,451],[348,446]]],
 blade=[[[236,463],[254,458],[394,459],[589,463],[750,466],[767,471],[762,478],[612,477],[391,473],[252,470],[238,468]]],
 wind=[[[275,327],[314,242],[326,229],[354,225],[490,222],[632,226],[674,232],[690,243],[722,336],[586,327],[492,325],[373,326]]]),
'P':dict(
 beam=[oval(284,446,340,502),oval(685,447,739,503)],
 drive=[oval(400,450,457,508),oval(588,452,644,507)],
 amber=[box(311,539,336,553),box(697,537,719,553)],
 clear=[box(293,539,310,553),box(719,538,731,552)],
 crest=[[[500,422],[536,422],[531,425],[518,427],[505,425]]],
 gate=[[[361,488],[363,469],[371,462],[392,460],[404,452],[413,450],[626,450],[642,459],[661,462],[669,467],[671,485],[669,498],[662,505],[515,506],[370,505],[363,500]]],
 plate=[box(446,539,605,574)],
 wind=[[[227,378],[242,301],[255,285],[282,280],[364,279],[480,280],[565,284],[578,289],[635,376],[474,370],[372,368]]]),
'D':dict(
 beam=[oval(311,368,365,422),oval(692,369,746,422)],
 drive=[oval(413,374,466,425),oval(590,374,642,425)],
 amber=[box(336,451,358,464),box(697,454,719,466)],
 clear=[box(323,452,336,464),box(719,454,732,466)],
 crest=[[[511,346],[545,347],[542,350],[528,352],[516,350]]],
 gate=[[[378,399],[380,388],[386,383],[408,381],[421,374],[517,373],[636,374],[646,381],[671,384],[677,390],[678,412],[675,420],[670,424],[524,423],[387,423],[380,418]]],
 blade=[[[281,431],[290,427],[429,428],[557,428],[766,429],[775,434],[772,439],[754,443],[518,442],[310,441],[286,440]]],
 wind=[[[325,290],[360,215],[373,201],[391,198],[532,196],[659,199],[675,205],[713,291],[538,283],[439,283]]]),
'R':dict(
 beam=[oval(86,368,134,425),oval(470,365,529,424)],
 drive=[oval(172,371,226,429),oval(350,370,407,428)],
 amber=[box(111,461,129,475),box(474,461,500,475)],
 clear=[box(99,461,111,475),box(500,461,517,475)],
 crest=[[[280,341],[312,340],[308,344],[296,345],[282,344]]],
 gate=[[[145,399],[147,387],[152,382],[171,379],[181,369],[296,368],[393,369],[405,377],[438,381],[444,389],[448,414],[445,423],[438,429],[290,428],[156,428],[149,425]]],
 blade=[[[56,444],[65,439],[115,434],[245,435],[455,434],[562,434],[596,436],[596,442],[547,449],[488,453],[249,451],[72,454],[57,450]]],
 wind=[[[304,290],[386,210],[399,201],[428,198],[601,195],[710,195],[723,200],[731,298],[535,288],[394,286]]]),
'A':dict(
 beam=[oval(529,317,577,371),oval(891,315,932,368)],
 drive=[oval(641,320,693,375),oval(805,320,854,373)],
 amber=[box(557,404,582,420),box(894,402,910,414)],
 clear=[box(540,405,557,419),box(910,402,921,414)],
 crest=[[[727,293],[759,293],[755,296],[745,298],[733,296]]],
 gate=[[[603,355],[606,339],[613,333],[640,330],[654,321],[741,320],[850,320],[862,327],[877,331],[882,338],[881,362],[877,370],[872,373],[741,374],[614,375],[605,371]]],
 blade=[[[462,386],[478,381],[528,379],[710,378],[914,377],[954,380],[959,386],[953,391],[938,395],[559,397],[514,396],[470,391]]]),
'B':dict(
 beam=[oval(551,427,593,476),oval(830,423,860,464)],
 drive=[oval(649,428,690,475),oval(777,425,813,470)],
 amber=[box(578,505,598,515)],clear=[box(562,505,578,515)],
 crest=[[[711,403],[735,403],[732,405],[723,407],[714,406]]],
 plate=[[[689,501],[792,497],[793,524],[688,529]]]),
'Q':dict(
 beam=[oval(526,389,573,442),oval(882,381,923,429)],
 drive=[oval(636,394,687,446),oval(798,389,845,439)],
 amber=[box(553,475,577,488),box(884,462,902,475)],
 clear=[box(536,475,553,489),box(902,461,911,475)],
 crest=[[[720,363],[753,361],[749,364],[737,366],[724,365]]],
 gate=[[[598,426],[600,413],[605,405],[636,401],[647,393],[749,390],[842,387],[854,394],[868,396],[874,402],[872,425],[866,435],[741,442],[610,446],[601,443]]]),
'W':dict(
 beam=[oval(214,281,262,332),oval(586,294,641,350)],
 drive=[oval(300,292,349,343),oval(471,296,524,351)],
 amber=[box(236,363,257,377),box(587,383,612,398)],
 clear=[box(223,364,236,377),box(612,384,627,398)],
 crest=[[[402,265],[435,267],[431,269],[418,271],[405,269]]],
 gate=[[[272,319],[273,305],[279,298],[297,297],[304,289],[402,290],[513,294],[526,304],[554,307],[561,313],[564,338],[558,350],[536,350],[410,345],[283,341],[275,336]]]),
'K':dict(
 beam=[oval(396,859,463,926),oval(860,850,909,906)],
 drive=[oval(551,863,621,931),oval(773,854,829,921)],
 amber=[box(434,979,465,998)],clear=[box(408,978,434,999)],
 crest=[[[660,820],[701,818],[698,822],[684,825],[667,824]]],
 plate=[[[611,973],[793,966],[794,1009],[612,1023]]]),
'C':dict(
 drive=[oval(185,401,209,439),oval(267,405,298,443)],
 amber=[[],box(334,468,349,478)],clear=[[],box(349,469,362,478)]),
'T':dict(
 drive=[[[230,301],[232,284],[242,268],[251,265],[262,272],[276,291],[282,315],[280,346],[270,357],[257,358],[244,350],[235,327]],
 [[460,363],[465,344],[476,328],[488,325],[504,331],[522,350],[532,380],[531,399],[525,419],[516,430],[503,432],[486,426],[474,411],[463,388]]],
 amber=[[],[[663,539],[706,547],[705,580],[663,573]]],
 clear=[[],[[706,547],[754,554],[752,586],[705,580]]],
 crest=[[[384,222],[435,233],[428,237],[407,238],[391,230]]])}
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
  yield faces,z,y,x+2171.
def readmesh(path):
 d,a=decode(path)
 basic={tag:{1:[],-1:[]} for tag in ['beam','drive','amber','clear','tail','backup','amberBack','ruby','reflector','outlet']}
 body={tag:[]for tag in ['blade','gate','crest','plate','wind','wings','rearPlate','strip']}
 front=next(q for q in d['asset']['extras']['inlays']if q['tag']=='crest')
 for part,m,v,n,f in batches(d,a):
  if part!='Shell':continue
  if m==front['material']:
   lo=front['first'];hi=lo+front['count']
   body['crest'].append((v,f[(f.min(1)>=lo)&(f.max(1)<hi)]))
  if m=='Glass':
   z,y,x=v[f].mean(1).T
   body['wind'].append((v,f[(x+2171.<2440.)&(abs(n[f].mean(1)[:,0])<.76)]))
  if m not in ['Clear','Amber glass','Steel','Bright','Art','Reverse','Brake','Tail and brake','Reflector']:continue
  for faces,z,y,x in pieces(v,f):
   wide=np.ptp(z);height=np.ptp(y)
   if x.max()>4220.:
    tag=None
    if m=='Bright' and wide>1428. and 447.<y.min()<555.:body['strip'].append((v,faces))
    if m=='Bright' and 271.<wide<405. and y.min()>598. and height>83.:tag='tail'
    if m=='Bright' and 62.<wide<132. and y.max()<482. and height>58.:tag='outlet'
    if m=='Art' and wide>400. and y.max()<488.:body['rearPlate'].append((v,faces))
    if m=='Art' and 75.<wide<171. and y.max()>815.:body['wings'].append((v,faces))
    if m=='Reverse':tag='backup'
    if m=='Amber glass' and wide>55.:tag='amberBack'
    if m in ('Brake','Tail and brake'):tag='ruby'
    if m=='Reflector':tag='reflector'
    if tag:basic[tag][int(np.sign(z.mean()))].append((v,faces))
    continue
   if x.min()>550.:continue
   if m=='Art' and 477.<wide<540. and y.max()<481.:body['plate'].append((v,faces))
   if m=='Bright' and wide>1480.:body['blade'].append((v,faces))
   if m=='Bright' and 947.<wide<1144. and y.max()>656.:body['gate'].append((v,faces))
   if m=='Bright' and 163.<height<215. and 150.<wide<214. and 215.<abs(z.mean())<375. and np.ptp(x)<36.:
    basic['drive'][int(np.sign(z.mean()))].append((v,faces))
   if m=='Steel' and height>168. and wide>164. and abs(z.mean())>607.:
    basic['beam'][int(np.sign(z.mean()))].append((v,faces))
   if m in ('Clear','Amber glass') and abs(z.mean())>511. and y.max()<489. and wide>26.:
    basic['clear' if m=='Clear' else 'amber'][int(np.sign(z.mean()))].append((v,faces))
 tracks={k:{side:shape(values) for side,values in tag.items()}for k,tag in basic.items()}
 return tracks,{k:shape(v)for k,v in body.items()}
def measure(path,out,ss=2):
 cams=read(root.parent/'docs/V540Cameras.json')['views']
 car,body=readmesh(path);tot=[]
 obs=observed.copy()
 for k,parts in obs.items():
  v=cams[k];w,h=v['size'];lens=v['lens']
  plot=True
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
