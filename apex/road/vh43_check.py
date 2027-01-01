"""Independent outlines on the first 4.3 Vantage. Derive each projected
cut from the first row of its return wall, and compare the exterior edge.
Lamp, badge and plating masks come from each GLB, not design stations.
The marks were made at 1070 px width. No textures are used to score fits.
"""
from type930_front_check import oval,box
from type930_check import mask,nearest,shape,texture,read,batches,decode,root
from match import project
from pathlib import Path
import json,sys,hashlib,cv2
import numpy as np
def mirror(a,b,dy=0):
 return [[2*b-x,y+dy]for x,y in a]
def both(a,b,dy=0):return [a,mirror(a,b,dy)]
def tail(a,b,dy=0):return both(a,b,dy)[::-1]
def wings(a,b,w,h):
 return [[[a-w,b-h*.71],[a,b-h],[a+w,b-h*.71],[a+w*.79,b+h*.23],[a,b+h],[a-w*.79,b+h*.23]]]
observed={
'G':dict(
 clear=both([[390,410],[384,415],[360,415],[326,411],[297,406],[280,400],[271,391],[269,376],[272,367],[281,362],[297,361],[319,363],[343,368],[362,375],[379,389],[388,402]],536),
 beam=[oval(320,377,349,405),oval(721,377,749,405)],drive=[oval(286,372,310,397),oval(762,372,786,397)],
 crest=wings(536,380,22,3),
 gate=[[[355,454],[363,443],[395,436],[413,428],[427,414],[459,411],[536,409],[612,411],[646,414],[663,429],[685,437],[711,444],[717,452],[714,470],[706,478],[681,480],[535,482],[394,480],[368,478],[358,470]]],
 lower=[[[370,506],[375,502],[445,501],[537,503],[694,502],[701,506],[695,523],[684,535],[658,538],[536,541],[410,538],[389,534],[377,524]]],
 wind=[[[318,295],[352,237],[368,218],[412,214],[534,212],[683,217],[705,232],[748,295],[683,293],[535,290],[370,292]]]),
'H':dict(
 clear=both([[389,421],[386,428],[380,433],[356,433],[325,429],[296,422],[278,413],[268,404],[265,385],[268,375],[277,369],[291,368],[304,369],[332,374],[356,383],[374,398],[384,410]],534,1),
 beam=[oval(317,387,345,414),oval(720,387,748,415)],drive=[oval(282,383,306,407),oval(761,384,785,409)],
 crest=wings(534,397,21,3),
 gate=[[[353,470],[357,461],[387,454],[411,448],[426,435],[452,432],[535,429],[620,432],[644,435],[661,449],[681,456],[708,461],[716,471],[713,487],[702,497],[674,499],[535,501],[397,499],[369,497],[358,489]]],
 lower=[[[370,524],[376,519],[451,520],[536,521],[694,520],[701,525],[695,540],[682,551],[662,555],[535,560],[419,556],[388,551],[376,541]]],
 wind=[[[310,276],[347,193],[365,174],[413,170],[525,169],[680,172],[702,194],[745,276],[625,273],[534,273],[376,273]]]),
'K':dict(
 clear=[[[424,382],[416,393],[394,398],[368,398],[309,390],[257,377],[233,367],[218,353],[212,331],[216,311],[228,300],[251,295],[278,296],[313,302],[342,311],[373,323],[389,335],[405,350],[416,364],[422,375]]],
 beam=[oval(297,326,350,376),oval(1014,326,1064,376)],drive=[oval(239,318,285,363)],
 gate=[[[361,466],[370,451],[386,446],[426,438],[457,427],[493,399],[561,390],[693,387],[824,390],[892,399],[922,423],[948,437],[997,445],[1015,453],[1023,466],[1020,488],[1010,507],[995,516],[968,519],[694,524],[468,521],[395,516],[373,506],[364,488]]],
 lower=[[[389,566],[394,557],[419,556],[550,559],[697,562],[937,558],[986,559],[994,567],[990,585],[972,607],[950,619],[903,626],[693,631],[495,626],[431,619],[405,603],[393,586]]],
 crest=wings(690,334,39,5)),
'A':dict(
 clear=[[[607,380],[610,374],[622,372],[642,373],[676,379],[703,387],[727,396],[746,406],[750,412],[745,416],[721,416],[690,413],[657,407],[629,400],[611,390]],
 [[910,380],[919,371],[928,369],[944,378],[955,391],[956,403],[948,411],[935,409],[923,400],[913,387]]],
 beam=[oval(655,385,674,406),oval(915,383,930,398)],drive=[oval(631,383,648,403),oval(930,378,944,398)],
 gate=[[[729,446],[733,441],[758,436],[771,429],[784,416],[798,413],[848,410],[917,414],[928,427],[946,435],[949,444],[944,459],[928,464],[855,469],[754,469],[737,465]]],
 lower=[[[739,493],[742,487],[930,480],[941,482],[938,495],[925,509],[841,515],[765,514],[747,510]]],
 crest=wings(834,386,14,3)),
'P':dict(
 clear=[[[600,394],[603,388],[616,386],[654,393],[684,400],[710,409],[729,419],[739,426],[736,432],[721,432],[678,427],[647,422],[620,414],[604,404]],[[896,383],[903,375],[914,372],[931,379],[943,392],[945,402],[940,410],[929,417],[919,413],[908,401]]],
 beam=[oval(648,403,667,422),oval(902,387,917,402)],drive=[oval(624,401,641,419),oval(917,384,931,401)],
 gate=[[[719,464],[727,456],[748,449],[759,442],[773,431],[792,427],[845,422],[904,422],[914,433],[931,439],[935,445],[932,460],[924,469],[843,479],[739,483],[726,480]]],
 lower=[[[729,506],[735,502],[922,486],[928,491],[925,503],[911,514],[831,524],[758,527],[739,523]]],
 crest=wings(823,397,14,3)),
'B':dict(
 clear=[[[159,393],[168,380],[181,374],[193,376],[204,381],[209,389],[205,402],[198,412],[186,413],[170,410],[161,403]],
 [[409,414],[415,405],[439,393],[468,385],[500,379],[530,377],[547,379],[553,386],[547,394],[534,402],[509,412],[487,417],[450,421],[420,420]]],
 beam=[oval(182,387,197,404),oval(479,390,500,412)],drive=[oval(166,381,181,400),oval(511,388,530,410)],
 gate=[[[174,442],[179,436],[196,431],[216,415],[241,412],[306,411],[374,417],[394,434],[425,444],[432,453],[428,467],[419,474],[389,475],[282,473],[198,467],[181,463]]],
 lower=[[[182,490],[185,484],[414,495],[421,503],[416,515],[399,524],[329,524],[222,516],[202,512],[189,504]]],
 crest=wings(308,388,15,2.7)),
'Q':dict(
 clear=[[[161,401],[171,384],[182,375],[195,377],[207,382],[212,391],[207,409],[199,424],[188,427],[171,422],[163,414]],
 [[415,439],[420,432],[434,423],[462,410],[491,402],[524,398],[545,398],[556,402],[559,410],[553,419],[533,432],[513,439],[475,444],[439,447],[421,446]]],
 beam=[oval(191,394,205,412),oval(486,411,507,433)],drive=[oval(169,387,185,406),oval(518,410,536,430)],
 gate=[[[178,457],[183,453],[201,448],[220,430],[232,429],[291,431],[355,438],[378,444],[397,459],[424,468],[438,476],[435,490],[425,498],[361,501],[287,498],[199,488],[185,480]]],
 lower=[[[186,504],[190,499],[418,519],[427,524],[421,538],[405,546],[363,547],[293,544],[211,531],[196,523]]],
 crest=wings(313,406,15,3)),

'R':dict(
 tail=tail([[409,312],[421,361],[289,361],[278,358],[276,349],[282,332],[298,324],[331,318],[376,314]],533),
 backup=[box(676,346,704,357),box(361,346,389,357)],
 reflector=tail([[359,419],[358,431],[319,431],[324,423],[332,419]],533),
 outlet=[oval(719,466,757,504),oval(308,466,347,505)],
 slot=[[[431,417],[636,417],[631,442],[626,461],[439,461],[433,441]]],
 val=[[[353,510],[364,479],[373,470],[384,467],[679,467],[693,471],[704,478],[714,510],[704,497],[693,492],[371,493],[363,498]]],
 wings=wings(532,332,21,5),third=[box(497,286,569,291)]),
'W':dict(
 tail=tail([[413,326],[425,377],[321,374],[290,371],[279,368],[277,359],[281,338],[297,332],[342,328]],539,1),
 backup=[box(685,363,713,375),box(364,361,392,373)],
 reflector=tail([[363,436],[362,448],[321,446],[326,439],[334,435]],538,2),
 outlet=[oval(727,483,765,521),oval(310,481,349,520)],
 slot=[[[435,437],[643,437],[637,463],[632,481],[446,481]]],
 val=[[[357,527],[365,497],[374,488],[386,484],[685,485],[702,489],[710,499],[719,530],[709,517],[699,512],[378,510],[365,516]]],
 wings=wings(539,349,22,5.5),third=[box(502,302,577,308)]),
'C':dict(
 tail=[None,[[486,232],[508,326],[404,326],[323,325],[254,324],[240,318],[239,294],[247,269],[270,258],[320,242],[386,236]]],
 backup=[box(998,296,1051,317),box(396,299,449,319)],
 reflector=[None,[[396,437],[392,462],[315,459],[323,447],[335,439],[349,437]]],
 outlet=[None,oval(298,526,371,594)],
 slot=[[[531,436],[927,435],[918,488],[905,520],[551,520],[541,497]]],
 wings=wings(725,270,41,10),third=[box(655,181,794,192)]),
'L':dict(
 tail=[[[378,320],[469,327],[511,336],[526,341],[532,350],[529,360],[521,367],[509,369],[359,364]],
 [[201,316],[198,358],[146,355],[148,342],[158,323],[167,318]]],
 backup=[[[387,353],[412,354],[411,364],[386,362]],box(168,345,182,354)],
 reflector=[[[400,419],[424,420],[435,422],[443,431],[403,430]],box(137,406,156,417)],
 outlet=[oval(417,462,457,500),oval(135,447,156,479)],
 slot=[[[196,407],[341,413],[336,454],[208,445]]],
 wings=wings(277,335,14,4),third=[[[252,294],[305,296],[306,302],[252,299]]]),
'D':dict(
 tail=[[[882,335],[918,334],[927,337],[938,366],[938,372],[883,380]],
 [[696,345],[716,389],[659,391],[567,390],[552,388],[543,382],[540,368],[544,359],[566,354],[620,349]]],
 backup=[box(896,364,917,375),[[660,378],[687,376],[689,387],[663,388]]],
 reflector=[box(925,426,945,438),[[671,446],[669,458],[627,458],[633,451],[642,447]]],
 outlet=[oval(921,464,945,497),oval(613,489,650,524)],
 slot=[[[733,442],[883,431],[869,470],[746,481]]],
 wings=wings(801,357,16,5),third=[[[773,318],[828,315],[828,321],[774,323]]]),
'N':dict(
 tail=[[[350,258],[467,269],[532,281],[583,289],[597,294],[604,303],[604,316],[600,327],[590,337],[578,342],[526,342],[313,333]]],
 backup=[[[358,313],[396,315],[393,331],[355,329]]],
 reflector=[[[370,428],[411,431],[427,437],[438,451],[375,447]]],
 outlet=[oval(403,504,464,563)],
 slot=[[[102,394],[283,418],[277,481],[117,457]]],
 wings=wings(209,281,18,7),third=[[[177,214],[242,216],[245,225],[179,222]]])}
def readmesh(path):
 d,a=decode(path)
 basic={tag:{1:[],-1:[]}for tag in ('beam','drive','backup','reflector')}
 body={tag:[]for tag in ('third','crest','wind','wings')}
 aperture={'radiator grille':'gate','lower intake':'lower','lower diamond grille':'lower','twin projector':'clear',
  'sealed headlamp housing':'clear','rear plate':'slot','tail lamp':'tail','combination lamp':'tail',
  'exhaust aperture':'outlet','valance grille':'val','mesh valance':'val'}
 cuts={}
 for part,m,v,n,f in batches(d,a):
  if part!='Shell':continue
  for desc in sum(d['asset']['extras']['openings'],[]):
   if m!=desc['material']:continue
   key=aperture[desc['assembly']]
   q=desc['firstVertex']
   ring=v[q:q+desc['edges']]
   s=int(np.sign(ring[:,0].mean())) if key in ('clear','tail','outlet') else 0
   cuts[key,s]=ring*[-.001,.001,-.001]
  if m=='Art':
   for badge in d['asset']['extras']['inlays']:
    if badge['tag']!='crest':continue
    lo=badge['first'];hi=lo+badge['count']
    body['wings' if v[lo:hi,2].mean()>0 else 'crest'].append((v,f[(f.min(1)>=lo)&(f.max(1)<hi)]))
  if m=='Glass':
   z,y,x=v[f].mean(1).T
   body['wind'].append((v,f[(x+2105.<2450.)&(abs(n[f].mean(1)[:,0])<.76)]))
  if m in ('Headlamps','Full beam','Reflector','Reverse'):
   tag={'Headlamps':'beam','Full beam':'drive','Reflector':'reflector','Reverse':'backup'}[m]
   z,y,x=v[f].mean(1).T
   for sg in (-1,1):basic[tag][sg].append((v,f[z*sg>0.]))
  if m=='Brake':
   z,y,x=v[f].mean(1).T
   body['third'].append((v,f[(abs(z)<161.)&(y>890.)]))
 tracks={k:{side:shape(values)for side,values in tag.items()}for k,tag in basic.items()}
 return tracks,{k:shape(v)for k,v in body.items()},cuts

def measure(path,out,ss=2):
 cams=read(root.parent/'docs/VH43Cameras.json')['views']
 car,body,cuts=readmesh(path);tot=[]
 obs=observed.copy()
 for k,parts in obs.items():
  v=cams[k];w,h=v['size'];lens=v['lens']
  plot=True
  if plot:
   overlay=np.full((h*ss,w*ss,3),[39,28,22],np.uint8)
  for tag,loops in parts.items():
   planar=tag in body or (tag,0) in cuts
   for j,loop in enumerate(loops):
    if not loop:continue
    side=0 if planar else -1 if j else 1
    edge=cuts.get((tag,side))
    if edge is None:src=body[tag] if planar else car[tag][side]
    # Score only a crop enclosing both outlines to reduce raster costs.
    from match import project
    uv=np.vstack([project(src.p if edge is None else edge,lens),np.float64(loop)])
    x0,y0=np.maximum(0,np.floor(uv.min(0)-7.)).astype(int)
    x1,y1=np.minimum([w,h],np.ceil(uv.max(0)+7.)).astype(int)
    c=np.float64(lens)
    c[5:7]-=[x0,y0]
    if len(c)==9:c[7:9]-=[x0,y0]
    ref=mask([np.float64(loop)-[x0,y0]],(x1-x0,y1-y0),ss)
    img=texture(src,c,(y1-y0,x1-x0),ss) if edge is None else mask([project(edge,c)],(x1-x0,y1-y0),ss)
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
 for tag in sorted(set(t["part"]for t in tot)):
  use=[t for t in tot if t['part']==tag]
  print(tag,len(use),round(np.mean([t['mean']for t in use]),2),np.median([t['edgeOffset'] for t in use],axis=0))
if __name__=='__main__':
 measure(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve())
