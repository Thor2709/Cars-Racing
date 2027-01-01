"""4.3 Vantage reference registration. X from nose, Y road and Z to camera
right in profile. Hand-picked observations on 1070 px inspection frames.
Solve both ends and both sides together with a soft focal prior per view.
"""
from type930_view import root,base,project,crop
from pathlib import Path
from scipy.optimize import least_squares
import numpy as np,os,sys,json
def xyz(points):
 x,y,z=np.float64(points).T
 return np.stack([-z,y,2105.-x],axis=-1)*.001
# x, y, z, uncertainties. Wheelbase, tread, overall height and
# front / rear contact points set the scale.
features={
 'roof':([2485.,1255.,0.],[106.,1.,.01]),
 'front':([805.,335.,888.],[.01,6.,17.]),
 'rear':([3405.,337.,884.],[.01,6.,18.]),
 'foot':([805.,2.,785.],[23.,2.,.01]),
 'ground':([3405.,2.,782.],[27.,2.,.01]),
 'wind':([1462.,881.,743.],[70.,32.,36.]),
 'gill':([1041.,524.,902.],[89.,45.,23.]),
 'handle':([2507.,783.,856.],[68.,61.,28.]),
 'vent':([1022.,839.,369.],[114.,44.,32.]),
 'mark':([167.,685.,0.],[55.,34.,.01]),
 'run':([117.,570.,441.],[49.,38.,31.]),
 'brow':([320.,714.,794.],[51.,37.,44.]),
 'tip':([386.,685.,843.],[43.,41.,31.]),
 'dip':([238.,632.,589.],[59.,40.,39.]),
 'beam':([268.,640.,715.],[59.,41.,39.]),
 'splash':([178.,580.,656.],[42.,30.,52.]),
 'shoulder':([61.,568.,316.],[32.,37.,24.]),
 'edge':([92.,441.,529.],[31.,39.,29.]),
 'top':([65.,591.,0.],[40.,40.,.01]),
 'bottom':([36.,363.,0.],[33.,38.,.01]),
 'cooler':([99.,289.,474.],[30.,37.,32.]),
 'base':([54.,199.,0.],[28.,40.,.01]),
 'chin':([31.,148.,0.],[25.,28.,.01]),
 'badge':([4344.,818.,0.],[38.,32.,.01]),
 'lip':([4359.,942.,0.],[18.,31.,.01]),
 'lock':([4358.,916.,0.],[26.,34.,.01]),
 'script':([4340.,767.,241.],[30.,27.,28.]),
 'cap':([4341.,878.,368.],[38.,44.,31.]),
 'lower':([4354.,721.,332.],[29.,38.,28.]),
 'turn':([4313.,747.,470.],[34.,37.,29.]),
 'return':([4068.,781.,837.],[54.,37.,29.]),
 'wrap':([4153.,813.,749.],[57.,42.,31.]),
 'ref':([4281.,526.,587.],[38.,26.,36.]),
 'pipe':([4234.,337.,646.],[51.,36.,34.]),
 'slot':([4297.,397.,277.],[47.,34.,34.]),
 'cut':([4342.,557.,297.],[31.,34.,28.]),
 'rail':([4301.,311.,0.],[49.,36.,.01]),
 'sonar':([4294.,337.,279.],[42.,32.,18.])}
# Crop = integer width of the source still. Nikon full frames downsampled.
# Sony crops assume ILCE-7RM5 full-width capture before cropping.
measure={
 'G':('avnsw-001',6215,[.1,1.,0.,11.8,532.,323.],{
 'roof':[530,190],'foot1':[279,576],'foot2':[787,576],'wind1':[317,297],'wind2':[746,297],
 'vent1':[421,304],'vent2':[646,305],'mark':[536,380],'run1':[390,409],'run2':[682,409],
 'brow1':[294,361],'brow2':[777,361],'tip1':[269,380],'tip2':[803,380],
 'dip1':[335,391],'dip2':[735,391],'beam1':[298,385],'beam2':[774,385],
 'splash1':[312,396],'splash2':[756,396],'shoulder1':[427,414],'shoulder2':[646,414],
 'edge1':[355,453],'edge2':[717,453],'top':[536,409],'bottom':[536,482],
 'cooler1':[371,506],'cooler2':[701,506],'base':[536,541],'chin':[536,552]}),
 'H':('avnsw-009',6018,[.8,5.,0.,12.2,528.,281.],{
 'roof':[525,143],'foot1':[272,575],'foot2':[787,575],'wind1':[310,275],'wind2':[745,277],
 'vent1':[417,295],'vent2':[646,296],'mark':[534,397],'run1':[389,421],'run2':[682,422],
 'brow1':[290,368],'brow2':[780,369],'tip1':[265,385],'tip2':[802,385],
 'dip1':[331,401],'dip2':[734,402],'beam1':[294,395],'beam2':[773,395],
 'splash1':[309,406],'splash2':[755,408],'shoulder1':[426,435],'shoulder2':[644,435],
 'edge1':[353,470],'edge2':[716,470],'top':[536,429],'bottom':[536,501],
 'cooler1':[370,525],'cooler2':[701,525],'base':[536,560],'chin':[536,571]}),
 'K':('avnsw-042',7717,[4.,2.,0.,6.36,591.,206.],{
 'roof':[611,35],'foot1':[232,652],'wind1':[315,193],'wind2':[989,193],
 'vent1':[479,199],'vent2':[849,200],'mark':[690,334],'run1':[424,382],'run2':[959,382],
 'brow1':[252,295],'tip1':[212,327],
 'dip1':[324,351],'dip2':[1038,351],'beam1':[262,341],
 'splash1':[283,358],'shoulder1':[493,399],'shoulder2':[892,399],
 'edge1':[361,466],'edge2':[1023,466],'top':[693,387],'bottom':[693,524],
 'cooler1':[389,566],'cooler2':[994,566],'base':[693,631],'chin':[693,652]}),
 'A':('avnsw-002',6554,[41.,.13,.1,13.4,471.,311.],{
 'roof':[437,225],'front1':[521,466],'rear1':[177,440],'wind1':[443,319],
 'foot1':[502,553],'gill1':[435,412],'handle1':[280,337],'mark':[834,385],
 'run1':[750,412],'tip1':[607,380],'brow1':[616,372],
 'dip1':[665,396],'beam1':[639,393],'dip2':[922,390],'beam2':[937,390],
 'splash1':[680,400],'shoulder1':[784,416],'shoulder2':[917,414],
 'edge1':[729,446],'edge2':[948,443],'top':[848,410],'bottom':[854,469],
 'cooler1':[739,493],'cooler2':[940,484],'base':[855,514],'chin':[855,525]}),
 'P':('avnsw-010',6482,[44.,4.,.13,13.,471.,308.],{
 'roof':[441,212],'front1':[517,476],'rear1':[177,419],'wind1':[444,321],
 'foot1':[496,561],'gill1':[432,414],'handle1':[281,329],'mark':[823,397],
 'run1':[739,426],'tip1':[600,394],'brow1':[612,386],'dip1':[658,413],'beam1':[632,410],
 'dip2':[909,394],'beam2':[924,392],'splash1':[672,417],'shoulder1':[773,431],'shoulder2':[904,422],
 'edge1':[719,464],'edge2':[935,445],'top':[839,420],'bottom':[842,480],
 'cooler1':[729,508],'cooler2':[927,491],'base':[839,524],'chin':[840,533]}),
 'B':('avnsw-008',6520,[-37.,.07,0.,12.,583.,311.],{
 'roof':[614,230],'front2':[627,479],'rear2':[902,453],'wind2':[693,325],
 'foot2':[643,568],'gill2':[698,422],'handle2':[816,349],'mark':[308,387],
 'run2':[409,414],'tip2':[553,386],'brow2':[539,377],'dip2':[490,401],'beam2':[521,399],
 'dip1':[189,395],'beam1':[174,390],'splash2':[482,405],'shoulder1':[216,415],'shoulder2':[374,417],
 'edge1':[174,442],'edge2':[432,454],'top':[295,412],'bottom':[287,474],
 'cooler1':[182,489],'cooler2':[421,503],'base':[290,524],'chin':[290,532]}),
 'Q':('avnsw-016',6471,[-38.,4.,0.,12.5,590.,309.],{
 'roof':[611,211],'front2':[631,494],'rear2':[895,432],'wind2':[697,328],
 'foot2':[646,584],'gill2':[701,427],'handle2':[816,339],'mark':[313,406],
 'run2':[415,439],'tip2':[559,410],'brow2':[544,398],'dip2':[497,422],'beam2':[527,419],
 'dip1':[198,403],'beam1':[178,397],'splash2':[492,428],'shoulder1':[220,430],'shoulder2':[378,444],
 'edge1':[178,457],'edge2':[438,478],'top':[299,432],'bottom':[299,498],
 'cooler1':[186,504],'cooler2':[427,525],'base':[301,544],'chin':[302,554]}),
 'S':('avnsw-011',8459,[86.,5.9,.1,10.74,558.,320.],{
 'roof':[438,233],'front1':[836,453],'rear1':[252,451],'wind1':[659,331],
 'foot1':[831,523],'ground1':[248,522],'gill1':[710,411],'handle1':[442,352],
 'tip1':[925,372],'splash1':[972,386],'return1':[149,347]}),
 'T':('avnsw-015',7067,[-86.,5.,.1,12.51,520.,326.],{
 'roof':[617,235],'front2':[247,452],'rear2':[830,453],'wind2':[418,331],
 'foot2':[252,521],'ground2':[828,523],'gill2':[371,408],'handle2':[642,350],
 'tip2':[155,371],'splash2':[104,385],'return2':[934,348]}),

 'R':('avnsw-005',7296,[180.,0.,0.,10.4,533.,329.],{
 'roof':[533,200],'ground1':[774,576],'ground2':[291,576],
 'badge':[532,332],'lip':[533,289],'lock':[533,298],'script1':[620,350],
 'cap1':[657,312],'cap2':[409,312],'lower1':[645,361],'lower2':[421,361],
 'turn1':[691,352],'turn2':[375,352],'return1':[790,346],'return2':[276,346],
 'wrap1':[774,339],'wrap2':[293,339],'ref1':[727,425],'ref2':[339,425],
 'pipe1':[738,486],'pipe2':[328,486],'slot1':[626,460],'slot2':[440,460],
 'cut1':[636,417],'cut2':[431,417],'rail':[533,493],'sonar1':[625,484],'sonar2':[441,484]}),
 'W':('avnsw-013',7027,[179.5,5.,0.,10.61,536.,296.],{
 'roof':[535,165],'ground1':[777,572],'ground2':[291,570],
 'badge':[539,349],'lip':[539,305],'lock':[539,314],'script1':[627,368],
 'cap1':[666,327],'cap2':[413,327],'lower1':[654,378],'lower2':[425,377],
 'turn1':[699,369],'turn2':[378,368],'return1':[800,352],'return2':[277,352],
 'wrap1':[783,351],'wrap2':[295,350],'ref1':[736,444],'ref2':[343,442],
 'pipe1':[746,503],'pipe2':[330,501],'slot1':[632,480],'slot2':[446,479],
 'cut1':[643,437],'cut2':[435,437],'rail':[539,512],'sonar1':[633,504],'sonar2':[445,502]}),
 'L':('avnsw-004',7413,[137.,.1,.2,11.46,578.,304.],{
 'roof':[547,215],'rear1':[624,479],'front1':[927,442],'handle1':[732,345],
 'ground1':[608,572],'gill1':[871,403],
 'badge':[277,335],'lip':[279,297],'lock':[280,305],'script1':[337,354],
 'cap1':[378,320],'cap2':[201,316],'lower1':[359,364],'lower2':[198,358],
 'turn1':[399,358],'turn2':[176,349],'return1':[532,352],
 'wrap1':[499,349],'ref1':[421,425],'ref2':[146,412],
 'pipe1':[436,481],'pipe2':[145,464],'slot1':[335,453],'slot2':[209,445],
 'cut1':[341,413],'cut2':[196,407],'rail':[274,479],'sonar1':[340,475],'sonar2':[207,467]}),
 'D':('avnsw-014',7170,[-137.,4.,-.4,11.13,486.,299.],{
 'roof':[537,198],'rear2':[447,485],'front2':[163,399],'handle2':[349,333],
 'ground2':[463,581],'gill2':[214,369],
 'badge':[801,357],'lip':[800,320],'lock':[800,328],'script1':[865,371],
 'cap1':[882,335],'cap2':[696,345],'lower1':[882,380],'lower2':[716,389],
 'turn1':[906,370],'turn2':[675,383],'return2':[540,372],
 'wrap2':[576,373],'ref1':[935,432],'ref2':[649,452],
 'pipe1':[933,481],'pipe2':[631,507],'slot1':[868,469],'slot2':[745,481],
 'cut1':[883,431],'cut2':[733,442],'rail':[805,501],'sonar1':[868,488],'sonar2':[733,501]}),
 'C':('avnsw-063',7980,[184.,1.,0.,6.5,619.,220.],{
 'roof':[666,38],'ground2':[266,690],
 'badge':[725,270],'lip':[725,187],'lock':[725,204],'script1':[893,305],
 'cap1':[962,230],'cap2':[486,232],'lower1':[943,324],'lower2':[508,326],
 'turn1':[1025,307],'turn2':[423,310],'return2':[239,298],
 'wrap2':[269,288],'ref2':[356,449],'pipe2':[334,562],
 'slot1':[904,520],'slot2':[548,520],'cut1':[927,435],'cut2':[531,436],
 'rail':[725,577],'sonar1':[905,562],'sonar2':[549,562]}),
 'N':('avnsw-060',8802,[133.,2.,0.,7.02,620.,227.],{
 'roof':[692,89],'rear1':[784,518],'handle1':[1002,289],
 'ground1':[743,675],'badge':[209,281],'lip':[211,219],'lock':[214,232],'script1':[287,315],
 'cap1':[350,258],'cap2':[126,249],'lower1':[313,333],'lower2':[114,313],
 'turn1':[375,322],'turn2':[99,302],'return1':[604,311],
 'wrap1':[536,308],'ref1':[401,439],'ref2':[57,395],
 'pipe1':[430,534],'pipe2':[61,470],'slot1':[277,481],'slot2':[119,455],
 'cut1':[282,418],'cut2':[102,394],'rail':[198,505],'sonar1':[285,513],'sonar2':[124,482]})}
for k,(photo,width,pose,pixels0)in list(measure.items()):
 measure[k]=(photo,(65. if k in 'STD'else 70.)*9504./width,pose,pixels0)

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
  weights=np.float64([{'roof':8.,'wind':4.4,'front':2.3,'rear':3.,'foot':4.1,'ground':4.3,'gill':3.4,'handle':3.3,'cooler':3.,'tip':2.8,'brow':4.8,'base':4.,'chin':4.,'slot':3.,'wrap':3.7,'return':4.4,'vent':5.3}.get(n.rstrip('12'),1.97)for n in targets])*(1.68 if k in 'KCN' else 1.)
  errs=np.c_[weights,weights]
  for col,name in enumerate(targets):
   if name.startswith(('ground','foot','roof')):
    errs[col,0]=68. if name=='roof' else 28. if k not in 'GRHW' else 10.
    errs[col,1]=2.3 if k not in 'KCN' else 4.
  ptr[k]=j,sign,np.float64(list(targets.values())),errs
 def decode(v):
  stations=v[:priors.size].reshape(-1,3)
  views={}
  for j,(k,(file,src,_,targets))in enumerate(measure.items()):
   u=v[priors.size+j*7:priors.size+j*7+7]
   h=713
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
   parts.append([r/.91,(a-seed[0])/6.,(b-seed[1])/4.,(item['mm']-src)/(src*.056)])
  for a,b,error in [('lip','lock',[5.,500,500]),('lower','cap',[34.,500,500]),('dip','beam',[74.,18.,500]),('ref','pipe',[38.,500,500])]:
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
 for k in ['vta','vtb','vtc','vtd','vte','vtf','vtg','vth','vti']:
  data=json.loads((root/(k+'-lenses.json')).read_text())['12']
  lens=data['camera']
  cam[k]=dict(photo=data['ref'],refW=800,lens=lens,size=[800,round(lens[-1]*2)])
 details={"lamp":["K",319,346,267],"chrome":["K",291,342,171],"washer":["K",290,369,145],"cells":["K",380,358,135],"lamp2":["H",744,398,171],"dip":["A",673,392,184],"sideL":["Q",492,424,194],"sideR":["P",668,410,187],"returnF":["T",130,395,168],"returnB":["B",481,401,212],"glint":["vtf",273,304,176],"upright":["G",333,392,202],"intake":["K",688,456,741],"fins":["K",457,453,238],"low":["K",693,593,735],"tow":["K",456,586,176],"arch":["A",768,464,168],"chin":["Q",287,504,376],"wings":["K",690,336,140],"grille":["vtf",396,338,319],"vent":["K",481,196,199],"valley":["Q",431,371,301],"rake":["G",538,296,462],"gill":["T",359,386,157],"spine":["A",431,390,189],"mirror":["T",481,316,147],"rim":["T",246,447,289],"wheel":["vta",316,398,219],"filler":["T",877,313,180],"handle":["S",442,350,147],"band":["C",381,282,365],"glass":["C",422,308,164],"upturn":["N",461,299,364],"wingJoint":["N",567,317,163],"blade":["D",630,374,249],"retrace":["R",713,337,233],"tag":["C",898,305,146],"badge":["C",723,271,162],"third":["C",728,194,207],"deck":["N",275,255,421],"back":["W",545,346,449],"prism":["C",351,457,207],"outlet":["C",336,560,198],"sonar":["C",637,558,608],"tailpipe":["N",416,522,233],"lower":["R",541,474,492],"pipeL":["D",666,495,243],"plate":["vtg",391,335,188]}
 return dict(stations=dict(zip(features,st.round(3).tolist())),views=cam,details=details)
def draw_model(path,dst,keys):
 data=json.loads((base/'docs/VH43Cameras.json').read_text())
 os.chdir(base/'cars')
 sys.path.insert(0,str(base/'cars/src'))
 from proof import draw,load
 os.environ['COACHWORK']=str(path)
 dst.mkdir(exist_ok=True,parents=True)
 model,res,pts=load(12,True)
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
 else:(base/'docs/VH43Cameras.json').write_text(json.dumps(solve(),indent=1)+'\n')
