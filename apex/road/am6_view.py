"""Registration of the current production Vantage coupe.
Manual stations in mm and observations on 1070 px photo copies.
Use full-frame equivalent focal priors. One solve for all views.
"""
from type930_view import root,base,project,crop
from pathlib import Path
from scipy.optimize import least_squares
import numpy as np,os,sys,json
def xyz(points):
 x,y,z=np.float64(points).T
 return np.stack([-z,y,2277.5-x],axis=-1)*.001
# Station priors and uncertainties. Positive Z at left in a straight front view.
features={
 'roof':([2654.,1275.,0.],[117.,1.,.01]),
 'front':([925.,351.,885.],[.01,8.,21.]),
 'rear':([3630.,359.,891.],[.01,8.,20.]),
 'foot':([925.,2.,833.],[29.,2.,.01]),
 'ground':([3630.,2.,827.],[31.,2.,.01]),
 'wind':([1721.,906.,751.],[82.,39.,35.]),
 'gill':([1425.,635.,941.],[54.,47.,22.]),
 'handle':([2809.,797.,903.],[64.,62.,37.]),
 'vent':([1075.,845.,332.],[112.,48.,44.]),
 'mark':([114.,608.,0.],[51.,41.,.01]),
 'run':([151.,631.,426.],[68.,45.,48.]),
 'brow':([462.,802.,794.],[81.,50.,53.]),
 'tip':([223.,551.,603.],[47.,48.,45.]),
 'dip':([258.,626.,666.],[53.,50.,39.]),
 'beam':([292.,652.,776.],[57.,48.,43.]),
 'slot':([154.,498.,564.],[68.,42.,53.]),
 'low':([292.,244.,927.],[64.,44.,33.]),
 'sonar':([183.,399.,758.],[37.,43.,41.]),
 'radar':([52.,221.,0.],[57.,36.,.01]),
 'cooler':([67.,365.,360.],[40.,47.,25.]),
 'chin':([26.,114.,0.],[38.,35.,.01]),
 'mouth':([69.,510.,371.],[39.,39.,31.]),
 'lip':([4437.,825.,0.],[46.,46.,.01]),
 'lock':([4447.,756.,0.],[45.,39.,.01]),
 'tail':([4388.,703.,547.],[54.,48.,44.]),
 'end':([4087.,748.,935.],[71.,42.,35.]),
 'deck':([4154.,967.,448.],[78.,44.,67.]),
 'join':([4294.,830.,574.],[57.,52.,45.]),
 'base':([4412.,457.,0.],[36.,43.,.01]),
 'cap':([4421.,531.,0.],[48.,32.,.01]),
 'buzz':([4365.,554.,625.],[37.,41.,38.]),
 'pipe':([4326.,357.,561.],[52.,42.,28.]),
 'outer':([4294.,362.,688.],[55.,46.,31.]),
 'ref':([4323.,461.,679.],[45.,52.,37.]),
 'duct':([4212.,439.,894.],[86.,65.,46.]),
 'mid':([4396.,262.,0.],[56.,48.,.01]),
 'port':([3727.,951.,835.],[67.,49.,37.])}
measure={}
def pose(k,num,mm,seed,labels,obs,source='dubai25'):
 keys=labels.split()
 assert len(keys)*2==len(obs) and len(keys)==len(set(keys)),(k,len(keys),len(obs))
 measure[k]=(source+'-'+str(num).zfill(3),mm,seed,dict(zip(keys,np.reshape(obs,(-1,2)).tolist())))
nose='roof foot1 foot2 wind1 wind2 vent1 vent2 mark run1 run2 brow1 brow2 tip1 tip2 dip1 dip2 beam1 beam2 slot1 slot2 low1 low2 sonar1 sonar2 radar cooler1 cooler2 chin mouth1 mouth2'
pose('G',1,165,[0.,5.,0.,15.3,542.,267.],nose,[
 530,132,237,619,841,620,272,280,810,278,443,312,638,312,537,407,382,402,692,402,
 248,335,831,335,320,427,756,427,292,400,784,400,258,392,819,391,
 341,449,735,449,209,543,868,543,268,490,808,489,537,560,405,506,669,506,536,601,412,453,663,453])
pose('H',9,150,[0.,1.,0.,15.,556.,272.],nose,[
 559,145,276,578,832,579,305,270,811,271,471,289,651,290,556,367,411,364,702,365,
 284,308,833,311,350,387,764,390,325,364,791,366,294,357,821,359,
 371,406,744,407,247,501,866,503,302,448,811,449,555,510,431,459,679,460,556,553,438,410,674,411])
back='roof ground1 ground2 lip lock tail1 tail2 end1 end2 deck1 deck2 join1 join2 base cap buzz1 buzz2 pipe1 pipe2 outer1 outer2 ref1 ref2 duct1 duct2 mid'
pose('R',5,170,[180.,5.,0.,15.3,537.,258.],back,[
 530,114,841,605,236,605,535,317,535,348,748,350,324,350,863,335,210,336,698,235,375,235,759,296,312,296,
 536,460,538,430,771,420,302,421,752,496,320,496,799,495,274,495,795,459,278,460,863,438,211,438,536,522])
pose('W',42,150,[180.,1.,0.,14.1,550.,277.],back,[
 558,146,850,598,258,598,549,301,549,331,756,335,344,335,864,326,234,326,706,234,395,234,769,287,332,287,
 550,440,549,412,778,404,322,404,760,480,339,479,804,478,295,476,802,443,300,442,865,423,236,423,549,502])

def sided(names,i):
 return ' '.join(n if n in ('roof','mark','lip','lock','base','cap','chin','radar','mid') else n+str(i) for n in names.split())
angle='roof front rear foot ground wind gill handle vent mark run brow tip dip beam slot low sonar radar cooler chin mouth'
far='run brow tip dip beam slot low cooler mouth'
pose('A',2,140,[-28.,4.,0.,15.,548.,285.],sided(angle,2)+' '+sided(far,1),[
 584,147,746,464,951,396,730,574,930,486,773,277,789,360,886,282,539,300,383,377,
 517,377,683,325,573,401,611,380,648,373,548,418,687,502,618,456,375,505,485,464,373,544,478,418,
 270,369,222,309,224,388,225,368,205,356,234,405,168,479,278,455,281,411])
pose('B',8,125,[31.,1.,0.,14.5,538.,312.],sided(angle,1)+' '+sided(far,2),[
 450,187,420,462,175,419,447,567,195,513,381,294,373,368,256,312,613,306,777,372,
 650,371,483,326,597,394,557,377,522,369,622,410,486,494,555,447,782,493,683,455,782,531,690,410,
 885,371,911,321,920,388,920,369,937,361,915,405,966,486,884,449,872,408])
pose('P',10,145,[-30.,1.,0.,16.,533.,309.],sided(angle,2)+' '+sided(far,1),[
 578,184,734,478,946,436,711,589,913,535,765,296,777,377,878,317,521,311,360,381,
 496,381,667,331,554,405,594,385,629,378,527,421,672,511,599,461,354,510,464,468,351,549,454,422,
 243,379,198,326,199,398,201,379,180,370,207,416,144,500,252,464,259,420])
pose('Q',17,125,[34.,6.,0.,14.4,553.,291.],sided(angle,1)+' '+sided(far,2),[
 455,171,403,479,158,391,424,584,181,490,368,295,364,375,244,296,614,320,776,397,
 648,397,477,344,593,419,549,396,518,390,618,436,479,518,550,472,780,521,680,481,781,557,687,438,
 882,396,912,333,918,410,917,391,935,378,913,427,960,502,875,474,871,432])
profile='roof front rear foot ground wind gill handle brow end'
pose('S',3,110,[-91.,2.,0.,18.8,534.,352.],sided(profile,2),[
 610,279,282,447,779,447,284,513,781,514,434,349,357,395,631,364,224,374,850,372])
pose('T',7,120,[89.,3.,0.,18.6,554.,321.],sided(profile+' port',1),[
 478,242,834,435,293,438,827,506,295,509,663,325,756,377,453,344,904,350,214,351,276,321])
reverse='roof front rear foot ground gill handle lip lock tail end deck join base cap buzz pipe outer ref duct mid'
ends='tail buzz pipe outer ref duct'
pose('D',4,120,[-145.,2.,0.,13.7,543.,312.],sided(reverse,2)+' '+sided(ends,1),[
 486,200,147,454,371,489,175,545,392,605,171,377,310,341,751,332,749,358,571,365,432,358,546,276,529,318,
 746,456,743,431,548,426,570,491,526,491,529,461,447,447,748,506,
 903,359,914,418,905,483,932,480,929,451,953,435])
pose('C',6,140,[143.,3.,0.,14.9,562.,289.],sided(reverse+' port',1)+' '+sided(ends,2),[
 514,168,986,411,722,492,958,520,703,618,956,350,799,328,331,338,335,364,517,377,664,368,548,274,564,325,
 335,463,337,437,540,440,518,508,564,508,560,476,647,462,338,517,635,306,
 174,359,165,418,171,485,144,481,148,453,122,432])

pose('K',51,72,[-19,4,0.,5.8,650.,250.],sided('roof foot wind vent mark run brow tip dip beam slot low sonar radar cooler chin mouth',2)+' '+sided('run brow tip dip beam slot low cooler mouth',1),[
 785,44,932,597,974,170,645,184,400,286,619,286,879,210,710,324,775,293,828,279,669,350,896,492,785,414,390,493,565,426,393,558,554,352,
 233,277,183,206,166,311,174,279,152,272,175,336,102,455,235,413,240,343])
pose('L',60,81,[36,10,0.,5.5,470.,157.],sided('front foot wind gill vent mark run brow tip dip beam slot low sonar radar cooler chin mouth',1),[
 240,456,258,652,82,148,109,293,543,186,886,310,716,329,387,247,639,379,543,341,491,333,701,402,438,558,580,476,896,511,779,469,891,557,796,396])
pose('M',115,102,[84.,2.,0.,8.,83.,225.],sided('front foot wind gill run brow tip slot low sonar',1),[
 631,442,643,612,227,175,440,298,939,295,760,225,959,322,990,339,866,481,949,400])
pose('U',35,120,[64.,3.,0.,18.,541.,328.],sided(angle.replace('vent ','').replace('cooler ',''),1)+' end1 port1',[
 458,250,703,450,225,441,704,526,221,509,556,331,623,386,361,348,946,378,899,389,765,351,870,396,830,384,810,377,892,407,801,469,855,433,953,461,968,482,952,404,164,354,233,325])
pose('V',12,115,[-112.,2.,0.,17.8,520.,333.],sided(reverse,2),[
 575,254,235,434,695,445,230,503,703,517,296,380,556,348,933,337,930,354,870,358,774,356,786,305,855,328,
 929,414,928,399,857,398,869,439,846,439,850,420,796,414,936,437])
def ties(k,names,vals):
 for n,p in zip(names.split(),np.reshape(vals,(-1,2)).tolist(),strict=True):
  measure[k][3][n]=p
features.update({
 'stop':([4402.,888.,295.],[59.,42.,25.]),
 'plate':([4450.,864.,59.],[31.,42.,6.]),
 'letters':([4442.,774.,188.],[44.,40.,19.]),
 'probe':([4267.,511.,744.],[57.,39.,36.]),
 'corner':([4224.,566.,884.],[68.,44.,46.]),
 'baseflap':([4124.,449.,902.],[70.,44.,46.]),
 'lipflap':([4194.,578.,807.],[63.,50.,47.])})
emb='stop2 stop1 plate2 plate1 letters2 letters1'
out='probe corner baseflap lipflap'
ties('R',emb+' '+sided(out,1)+' '+sided(out,2),[
 419,304,652,304,508,313,562,313,460,349,610,349,825,443,870,414,878,467,843,416,247,443,204,414,196,469,232,416])
ties('W',emb+' '+sided(out,1)+' '+sided(out,2),[
 437,285,661,285,523,296,576,296,477,331,622,331,829,424,873,401,882,457,845,403,269,425,227,402,219,456,255,404])
ties('C',emb+' '+sided(out,1),[
 241,322,428,330,310,333,352,335,274,363,394,368,604,462,654,442,664,490,622,443])
ties('D',emb+' '+sided(out,2),[
 658,321,837,320,730,328,772,328,692,359,806,357,489,447,439,426,429,476,471,427])
pose('N',102,120,[149.,10.,0.,4.7,-320.,227.],emb+' lip lock',[
 158,255,918,301,498,311,674,317,321,477,803,481,585,337,563,478])
pose('J',91,120,[146.,5.,0.,5.,-1160.,-96.],sided('buzz outer ref duct '+out,1),[
 89,257,173,555,155,416,575,345,369,355,598,260,638,478,460,269])

# Obscured positions and ambiguous side tangencies discarded on review.
for k,labels in {'U':'run1 mouth1 chin','V':'join2','L':'wind1 chin',
 'M':'run1 tip1 slot1','T':'brow1','S':'brow2'}.items():
 for n in labels.split(): del measure[k][3][n]

def X(name,p,features=features):
 key=name.rstrip('12')
 x,y,z=p[list(features).index(key)]
 return [x,y,-z if name.endswith('2') else z]
def pixels(x0,names,c):
 return project(xyz([X(k,x0)for k in names]),c)

def estimate(measure=measure,features=features):
 priors=np.array([k[0] for k in features.values()])
 dev=np.array([k[1] for k in features.values()])
 first=np.r_[priors.ravel(),*[q[2]+[q[1]]for q in measure.values()]]
 ptr={}
 for k,(file,mm,seed,targets)in measure.items():
  j=np.int32([list(features).index(n.rstrip('12'))for n in targets])
  sign=np.array([[1,1,-1 if n.endswith('2') else 1]for n in targets])
  weights=np.float64([{'roof':8.,'wind':4.4,'front':2.3,'rear':3.,'foot':4.1,'ground':4.3,'gill':3.7,'end':4.4,'low':4.,'mouth':3.3,'port':4.,'deck':3.5,'join':3.4,'chin':3.8,'handle':3.3,'cooler':3.,'tip':2.8,'brow':4.8 ,'base':4.,'slot':3.,'wrap':3.7,'return':4.4,'vent':5.3}.get(n.rstrip('12'),1.97)for n in targets])*(1.43 if k in 'KLMNJ' else 1.)
  errs=np.c_[weights,weights]
  for col,name in enumerate(targets):
   if name.startswith(('ground','foot','roof')):
    errs[col,0]=68. if name=='roof' else 28. if k not in 'GRHW' else 12.
    if name.startswith(('foot','ground','roof')):errs[col,0]=1.e6
    errs[col,1]=2.3 if k not in 'KLMNJ' else 4.
   if k in 'JN':errs[col,:]*=1.68
  ptr[k]=j,sign,np.float64(list(targets.values())),errs
 def decode(v):
  stations=v[:priors.size].reshape(-1,3)
  views={}
  for j,(k,(file,src,_,targets))in enumerate(measure.items()):
   u=v[priors.size+j*7:priors.size+j*7+7]
   h=714 if file.startswith('bm24') else 713
   lens=[*u[:4],1070.*u[6]/36/u[3],*u[4:6],535.,h/2]
   ix,sg,t,w=ptr[k]
   diff=project(xyz(stations[ix]*sg),lens)-t
   views[k]=dict(photo=file+'.jpg',lens=lens,refW=1070,size=[1070,h],
      deltas=diff,mm=u[6])
  return stations,views
 def delta(v):
  st,cam=decode(v)
  parts=[((st-priors)/dev).ravel()]
  for k,item in cam.items():
   _,src,seed,targets=measure[k]
   a,b,r=item['lens'][:3]
   parts.append((item['deltas']/ptr[k][-1]).ravel())
   parts.append([r/(3.0 if k in 'JN' else .91),(a-seed[0])/6.,(b-seed[1])/4.,(item['mm']-src)/(src*.056)])
  for a,b,error in [('lip','lock',[27.,500,500]),('base','cap',[33.,500,500]),('dip','beam',[68.,29.,500]),('ref','outer',[32.,500,500])]:
   parts.append((np.array(X(a,st))-X(b,st))/error)
  return np.concatenate(parts)
 opt=least_squares(delta,first,x_scale='jac',loss='soft_l1',f_scale=1.4,max_nfev=62)
 st,cam=decode(opt.x)
 for k,v in cam.items():
  err=np.linalg.norm(v.pop('deltas'),axis=-1)
  v['errors']=dict(zip(measure[k][3],err.round(3)))
 return st,cam

def solve():
 st,cam=estimate()
 for k in ['vta','vtb','vtc','vtd','vte','vtf','vtg','vth','vti','vtj','vtk']:
  data=json.loads((root/(k+'-lenses.json')).read_text())['13']
  lens=data['camera']
  cam[k]=dict(photo=data['ref'],refW=800,lens=lens,size=[800,round(lens[-1]*2)])
 details={"lamp":["K",804,267,249],"rail":["L",513,319,303],"dip":["K",799,291,125],"chute":["L",461,269,171],"arc":["K",757,308,126],"opposite":["A",210,349,172],"outer":["G",793,384,198],"driver":["B",539,361,215],"wipers":["P",183,367,158],"chips":["H",312,350,155],"profile":["U",820,375,158],"on":["vtf",210,235,168],"intake":["K",442,427,745],"fins":["K",274,391,257],"sensor":["G",427,506,174],"bar":["L",773,452,333],"cap":["L",571,474,124],"chin":["K",366,512,232],"slot":["K",794,427,305],"lip":["L",539,558,253],"wings":["K",398,286,140],"grille":["G",535,516,583],"vent":["L",433,154,300],"ridge":["A",517,315,273],"cowl":["K",789,143,453],"gill":["M",323,296,304],"blade":["V",321,382,108],"mirror":["M",129,141,206],"rim":["M",629,435,579],"wheel":["T",291,434,280],"filler":["T",275,319,119],"handle":["S",629,365,122],"strip":["R",751,322,254],"glass":["C",578,365,210],"kick":["D",570,342,288],"edge":["V",824,353,169],"smoke":["W",692,314,210],"badge":["N",584,342,243],"letter":["N",554,476,557],"third":["N",500,247,812],"deck":["D",610,291,454],"track":["R",538,334,642],"tag":["W",551,440,268],"prism":["J",164,403,252],"outlet":["J",152,552,294],"mesh":["J",563,355,470],"park":["J",366,358,123],"tailpipe":["D",544,483,235],"aero":["W",553,503,407],"black":["C",576,490,304]}
 return dict(stations=dict(zip(features,st.round(3).tolist())),views=cam,details=details)
def draw_model(path,dst,keys):
 data=json.loads((base/'docs/AM6Cameras.json').read_text())
 os.chdir(base/'cars')
 sys.path.insert(0,str(base/'cars/src'))
 from proof import draw,load
 os.environ['COACHWORK']=str(path)
 dst.mkdir(exist_ok=True,parents=True)
 model,res,pts=load(13,True)
 for key in keys:
  if key in data['details']:k,x,y,w=data['details'][key]
  else:
   k=key;v=data['views'][key]
   sx,sy=v['size'];x,y,w=v.get('frame',[sx*.5,sy*.5,sx])
  c=crop(data['views'][k]['lens'],[x,y],w)
  draw(model,c,True).save(dst/(key+'.jpg'),quality=96,subsampling=0)
  print(key,end=' ',flush=True)
 print(flush=True)
 for r in res:r.release()
if __name__=='__main__':
 if len(sys.argv)>1:draw_model(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve(),sys.argv[3:])
 else:(base/'docs/AM6Cameras.json').write_text(json.dumps(solve(),indent=1)+'\n')
