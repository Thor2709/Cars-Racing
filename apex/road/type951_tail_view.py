"""Type 951. Hand measurements at 1072 pixels across. Jointly register
multiple photos using EXIF, known length scales and bilateral symmetry.
Never translate one comparison half independently."""
from type930_view import root,base,project,crop
from pathlib import Path
from scipy.optimize import least_squares
import numpy as np,os,sys,json
def xyz(points):
 x,y,z=np.float64(points).T
 return np.stack([-z,y,2040.-x],axis=-1)*.001
features={
 'roof':([2455.,1275.,0.],[177.,.5,.001]),
 'roll':([4210.,984.,0.],[26.,53.,.001]),
 'wing':([4157.,976.,642.],[73.,29.,31.]),
 'post':([3040.,1194.,552.],[58.,36.,54.]),
 'tail':([3153.,995.,693.],[56.,39.,46.]),
 'pivot':([3870.,1024.,468.],[68.,37.,46.]),
 'top':([3187.,1205.,522.],[92.,37.,51.]),
 'lock':([4120.,877.,0.],[52.,42.,.001]),
 'badge':([4150.,835.,406.],[45.,52.,27.]),
 'fold':([4178.,786.,561.],[43.,58.,18.]),
 'high':([4172.,757.,299.],[46.,58.,9.]),
 'middle':([4170.,673.,432.],[43.,59.,11.]),
 'rim':([4170.,673.,560.],[44.,60.,14.]),
 'lip':([4104.,755.,686.],[54.,60.,23.]),
 'corner':([4075.,589.,713.],[64.,66.,21.]),
 'low':([4161.,589.,299.],[48.,55.,9.]),
 'plate':([4166.,659.,260.],[38.,53.,2.5]),
 'seam':([4176.,532.,0.],[40.,57.,.001]),
 'strip':([4160.,522.,422.],[47.,55.,16.]),
 'tab':([4094.,518.,710.],[43.,62.,24.]),
 'rub':([4230.,451.,0.],[4.,62.,.001]),
 'rubber':([4082.,441.,717.],[44.,57.,23.]),
 'exit':([4212.,283.,366.],[25.,62.,23.]),
 'fin':([4177.,315.,303.],[53.,63.,29.]),
 'finout':([4157.,313.,605.],[79.,58.,34.]),
 'fair':([3677.,400.,827.],[45.,37.,36.]),
 'front':([840.,315.7,825.],[.001,6.,19.]),
 'rear':([3240.,313.45,827.],[.001,6.,22.]),
 'tyre':([3240.,4.,750.],[.001,5.,10.])}
measure={
 'T':('m30new-015',52*3888/3075,[180.,6.,0.,8.79,570.,335.],{
 'tyre1':[264,721],'tyre2':[858,720],'roof':[556,184],
 'pivot1':[350,297],'top1':[355,215],'roll':[564,303],'wing1':[258,307],'wing2':[872,312],
 'lock':[562,356],'badge2':[760,372],'fold1':[291,395],'fold2':[835,395],
 'high1':[419,408],'high2':[708,407],'middle1':[355,447],'middle2':[772,446],
 'rim1':[293,447],'rim2':[833,447],'lip1':[238,407],'lip2':[888,407],
 'corner1':[225,481],'corner2':[902,481],'low1':[419,484],'low2':[709,484],
 'plate1':[438,451],'plate2':[687,451],'seam':[565,521],
 'strip1':[360,508],'strip2':[766,508],'tab1':[227,514],'tab2':[900,514],
 'rub':[566,555],'rubber1':[226,547],'rubber2':[901,547],
 'exit1':[387,629],'fin1':[434,612],'finout1':[276,608],'finout2':[855,608]}),
 'L':('m30new-005',55.,[-145.,3.,0.,9.4,524.,335.],{
 'front1':[131,473],'rear1':[386,547],'roof':[471,210],
 'post1':[437,231],'tail1':[438,312],'pivot1':[600,308],'top1':[466,238],
 'roll':[808,306],'wing1':[573,313],'wing2':[973,305],
 'lock':[789,346],'badge2':[914,354],'fold1':[610,386],
 'high1':[700,391],'high2':[883,383],'middle1':[655,424],'middle2':[929,409],
 'rim1':[609,426],'rim2':[963,406],'lip1':[553,398],'lip2':[982,380],
 'corner1':[532,456],'corner2':[984,432],'low1':[698,451],'low2':[886,439],
 'plate1':[710,424],'plate2':[873,416],
 'strip1':[663,472],'strip2':[926,455],'tab1':[528,483],
 'rubber1':[533,507],'exit1':[678,566],'fin1':[720,548],
 'fair1':[445,526],'finout1':[583,555],'finout2':[973,522]}),
 'M':('m30new-004',51.,[-133.,2.,0.,9.7,477.,363.],{
 'front1':[188,472],'rear1':[444,518],'roof':[500,247],
 'post1':[487,264],'tail1':[488,322],'pivot1':[634,318],'top1':[509,266],
 'wing1':[624,324],'wing2':[924,322],
 'lock':[782,353],'badge2':[879,361],'fold1':[648,382],
 'high1':[716,387],'high2':[860,383],'middle1':[681,413],'middle2':[890,406],
 'rim1':[645,414],'rim2':[916,404],'lip1':[599,390],'lip2':[931,381],
 'corner1':[581,439],'corner2':[932,425],'low1':[714,436],'low2':[862,429],
 'plate1':[720,415],'plate2':[846,409],
 'strip1':[686,451],'strip2':[893,443],'tab1':[578,461],
 'rubber1':[582,481],'exit1':[696,528],'fin1':[730,514],'fair1':[507,496]}),
 'R':('m30new-003',39.,[90,4.,0.,9.4,567.,398.],{
 'front2':[830,511],'rear2':[305,510],'tyre2':[308,576],
 'roof':[468,302],'post2':[346,313],'tail2':[298,359],
 'wing2':[119,364],'lip2':[130,409],'corner2':[151,444],
 'tab2':[154,457],'rubber2':[151,472],'fair2':[211,487]}),
 'P':('m30new-006',41.,[-90,4.,0.,9.5,486.,392.],{
 'front1':[223,512],'rear1':[762,510],'tyre1':[754,577],
 'roof':[585,296],'post1':[720,308],'tail1':[771,351],
 'wing1':[956,351],'pivot1':[897,348],'top1':[745,311],
 'lip1':[949,400],'corner1':[926,435],'tab1':[922,452],
 'rubber1':[920,467],'fair1':[858,483],'exit1':[946,497]}),
 'K':('m30new-007',53.,[-131.,10.,-1.,4.18,-346.,146.],{
 'pivot1':[202,119],'roll':[724,94],'wing2':[968,64],
 'lock':[656,182],'badge2':[868,185],'fold1':[307,330],
 'high1':[509,321],'high2':[846,250],'middle1':[411,417],'middle2':[896,287],
 'rim1':[306,436],'rim2':[938,276],'lip1':[144,375],'lip2':[954,224],
 'corner1':[77,542],'low1':[501,476],'low2':[831,381],
 'plate1':[516,405],'plate2':[809,331],'seam':[675,496],
 'strip1':[435,546],'strip2':[895,402],'tab1':[65,617],
 'rubber1':[87,680]}),
 'J':('m30new-016',55.,[-146.,14.,0.,3.57,43.,-101.],{
 'fold1':[620,241],'high1':[960,249],'middle1':[788,388],'rim1':[606,414],
 'lip1':[356,296],'corner1':[267,534],'low1':[934,474],
 'tab1':[245,632]}),
 'V':('m30new-017',55.,[179.,3.,0.,4.48,257.,226.],{
 'badge2':[410,233],'fold2':[586,280],
 'high2':[291,314],'middle2':[442,400],'rim2':[587,400],
 'lip2':[717,312],'corner2':[756,480],'low2':[293,489],
 'plate2':[248,411],'tab2':[755,556],'rubber2':[742,624]}),
 'X':('m30new-018',50.,[180.,10.,0.,3.59,858.,-193.],{
 'corner1':[189,19],'low1':[795,20],'strip1':[617,100],
 'tab1':[182,130],'rubber1':[191,207],'exit1':[687,488],
 'fin1':[898,421],'finout1':[362,413]})}
def X(name,p):
 key=name.rstrip('12')
 x,y,z=p[list(features).index(key)]
 return [x,y,-z if name.endswith('1') else z]
def pixels(x0,names,c):
 return project(xyz([X(k,x0)for k in names]),c)
def estimate():
 priors=np.array([k[0] for k in features.values()])
 dev=np.array([k[1] for k in features.values()])
 first=np.r_[priors.ravel(),*[q[2]for q in measure.values()]]
 def decode(v):
  stations=v[:priors.size].reshape(-1,3)
  views={}
  for j,(k,(file,src,_,targets))in enumerate(measure.items()):
   f=1072.*src/22.2
   u=v[priors.size+j*6:priors.size+j*6+6]
   lens=[*u[:4],f/u[3],*u[4:],536.,410. if k=='T'else 357.5]
   t=np.float64(list(targets.values()))
   diff=pixels(stations,targets,lens)-t
   views[k]=dict(photo=file+'.jpg',lens=lens,refW=1072,size=[1072,820 if k=='T'else 715],
      deltas=diff,errors=dict(zip(targets,np.linalg.norm(diff,axis=1).round(3))))
  return stations,views
 def delta(v):
  st,cam=decode(v)
  parts=[((st-priors)/dev).ravel()]
  for k,item in cam.items():
   labels=list(measure[k][3])
   weights=np.array([{'roof':6.,'roll':6.,'wing1':4.,'wing2':4.,'post1':4.,'post2':4.,'top1':5.,'seam':5.,'fin1':5.,'finout1':4.,'finout2':4.,'tail1':4.,'tail2':4.,}.get(t,1.83)for t in labels])*(1.65 if k in ('J','K','V','X') else 1.25 if k=='Q' else 1.)
   d=item['deltas']/weights[:,None]
   if 'roof' in labels:d[labels.index('roof'),0]*=.03
   parts.append(d.ravel())
   parts.append([item['lens'][2]/.55])
  for a,b,error in [('low','high',[17.,500,.3]),('lip','high',[150.,7.,500.]),('low','corner',[160.,8.,500.]),('middle','rim',[9.,.6,500.]),('fold','rim',[18.,300.,11.]),('wing','roll',[95.,18.,500.])]:
   parts.append((np.array(X(a,st))-X(b,st))/error)
  return np.concatenate(parts)
 opt=least_squares(delta,first,x_scale='jac',loss='soft_l1',f_scale=1.4)
 st,cam=decode(opt.x)
 for k in cam:cam[k].pop('deltas')
 return st,cam

def secondary(st):
 # Register additional, related cars only after freezing the geometry.
 out={}
 flat='roof wing1 wing2 lock high1 high2 low1 low2 corner1 corner2 tyre1 tyre2'.split()
 angle='front2 rear2 post2 tail2 wing1 wing2 lock high1 high2 low1 low2 corner2'.split()
 for k,file,mm,sensor,seed,obs in [
  ('A','p44rose-005',70.,35.6,[180.,0.,0.,6.36,538.,250.],
    [[538,128],[233,224],[845,224],[538,274],[391,327],[685,327],
     [391,405],[686,405],[197,403],[883,403],[245,620],[824,623]]),
  ('B','rm944g-006',36.,35.9,[180.,6.,0.,5.62,549.,388.],
    [[542,295],[355,376],[744,377],[551,407],[458,441],[647,442],
     [458,489],[647,490],[336,486],[766,486],[364,606],[735,607]]),
  ('C','rm944r-006',34.5,35.9,[180.,6.,0.,5.28,541.,384.],
    [[539,275],[326,358],[754,360],[541,393],[436,431],[646,433],
      [436,483],[647,485],[299,480],[777,481],[331,622],[740,618]]),
  ('D','rm944s-006',41.,35.9,[180.,5.,0.,6.2,531.,396.],
    [[538,295],[334,371],[732,375],[532,403],[436,438],[629,440],
      [436,487],[629,489],[311,485],[753,488],[335,628],[718,633]]),
  ('E','p44rose-004',69.,35.6,[147.,0.,0.,7.8,531.,329.],
    [[982,471],[650,501],[609,209],[594,278],[78,270],[410,259],[235,303],
     [154,343],[311,342],[154,399],[314,401],[471,401]]),
  ('F','p44rose-006',70.,35.6,[-150.,-1.,0.,7.8,502.,335.],
    [[97,510],[420,517],[470,240],[478,304],[991,296],[680,284],[836,328],
     [920,370],[762,365],[919,422],[759,422],[603,424]]),
  ('G','p44rose-034',70.,35.6,[144.,12.,0.,7.6,513.,287.],
    [[979,371],[592,494],[553,205],[535,292],[49,283],[355,314],[186,330],
     [123,358],[248,381],[120,405],[256,436],[399,445]]),
  ('H','p44rose-035',70.,35.6,[144.,12.,0.,7.6,515.,282.],
    [[981,365],[593,490],[558,198],[536,283],[53,275],[353,313],[189,326],
     [125,352],[252,377],[123,400],[258,430],[399,441]]),
  ('I','rm944g-007',36.,35.9,[146.,6.,0.,5.99,546.,375.],
    [[852,461],[639,510],[607,302],[601,353],[221,348],[484,356],[335,378],
     [278,405],[389,413],[276,442],[392,455],[506,460]])]:
  names=flat if k in 'ABCD'else angle if k!='F'else [n.translate(str.maketrans('12','21'))for n in angle]
  def camera(x):return [*x[:4],1072*mm/sensor/x[3],*x[4:],536.,357.5]
  def resid(x):
   d=pixels(st,names,camera(x))-np.float64(obs)
   return np.r_[d.ravel(),x[2]*2.,(x[0]-seed[0])*.38]
  r=least_squares(resid,seed,x_scale='jac',loss='soft_l1',f_scale=2.3)
  diff=r.fun[:-2].reshape(-1,2)
  out[k]=dict(photo=file+'.jpg',size=[1072,715],refW=1072,lens=camera(r.x),
   errors=dict(zip(names,np.linalg.norm(diff,axis=1).round(3))))
 return out
def solve():
 st,cam=estimate()
 cam.update(secondary(st))
 for k in ['pgc','pge','pgf','pgh','pgi']:
  data=json.loads((root/(k+'-lenses.json')).read_text())['8']
  lens=data['camera']
  cam[k]=dict(photo=data['ref'],refW=800,lens=lens,size=[800,round(lens[-1]*2)])
 for k,p in cam.items():p['raised']=False
 cam['T']['frame']=[567,452,1105]
 details={
 'left':('J',608,376,837),'prism':('J',442,414,344),'fog':('J',875,381,238),
 'right':('V',518,360,596),'script':('V',415,235,333),
 'strip':('V',466,550,537),'insert':('V',518,618,415),
 'can':('X',657,391,716),'oval':('X',673,453,385),'blade':('X',292,282,523),
 'bar':('K',505,425,865),'shelf':('K',499,519,471),'key':('K',653,168,194),
 'stamp':('K',721,107,175),'base':('K',191,120,241),'glass':('L',518,278,236),
 'wiper':('L',512,287,467),'hatch':('G',320,263,546),'apron':('M',707,485,473),
 'side':('P',890,420,355),'cap':('R',221,410,374),'lid':('H',447,295,312),
 'quarter':('E',435,398,342),'rear':('F',666,396,382),
 'euro':('I',430,426,237),'red':('B',546,479,469),'dark':('C',462,439,376),
 'flare':('D',692,462,214),'under':('A',446,498,496),'clear':('A',785,365,264)}
 return dict(stations=dict(zip(features,st.round(3).tolist())),views=cam,details=details)
def draw_model(path,dst,keys):
 data=json.loads((base/'docs/Type951TailCameras.json').read_text())
 os.chdir(base/'cars')
 sys.path.insert(0,str(base/'cars/src'))
 from proof import draw,load
 os.environ['COACHWORK']=str(path)
 dst.mkdir(exist_ok=True,parents=True)
 for state in (0,1):
  pending=[]
  for key in keys:
   if key in data['details']:k,x,y,w=data['details'][key]
   else:
    k=key;v=data['views'][key]
    sx,sy=v['size'];x,y,w=v.get('frame',[sx*.5,sy*.5,sx])
   if data['views'][k]['raised']!=state:continue
   pending.append((key,crop(data['views'][k]['lens'],[x,y],w)))
  if not pending:continue
  os.environ['PODS_DOWN']=str(1-state)
  model,res,pts=load(8,True)
  for key,c in pending:
   draw(model,c,True).save(dst/(key+'.jpg'),quality=96,subsampling=0)
   print(key,end=' ',flush=True)
  print(flush=True)
  for r in res:r.release()
if __name__=='__main__':
 if len(sys.argv)>1:draw_model(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve(),sys.argv[3:])
 else:(base/'docs/Type951TailCameras.json').write_text(json.dumps(solve(),indent=1)+'\n')
