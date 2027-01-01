"""Registration of the 1977 V8 Vantage. All measured images are 1070 px
wide. The red production manual and blue first production chassis are used
to check trim on the silver automatic prototype. No engine data is read."""
from type930_view import root,base,project,crop
from pathlib import Path
from scipy.optimize import least_squares
import numpy as np,os,sys,json
def xyz(points):
 x,y,z=np.float64(points).T
 return np.stack([-z,y,2171.-x],axis=-1)*.001
features={
 'roof':([2411.,1327.,0.],[130.,.4,.01]),
 'front':([866.,329.,846.],[.01,9.,22.]),
 'rear':([3476.,329.,839.],[.01,9.,22.]),
 'foot':([866.,1.,749.5],[46.,1.,.02]),
 'wind':([1758.,963.,738.],[77.,34.,42.]),
 'crease':([237.,780.,812.],[68.,37.,47.]),
 'duct':([475.,897.,295.],[70.,46.,36.]),
 'peak':([469.,958.,0.],[64.,37.,.01]),
 'hood':([226.,845.,629.],[65.,41.,36.]),
 'mark':([150.,790.,0.],[55.,40.,.01]),
 'beam':([135.,604.,688.],[64.,37.,34.]),
 'drive':([31.,592.,316.],[27.,33.,25.]),
 'flash':([174.,365.,661.],[43.,29.,32.]),
 'vent':([175.,332.,489.],[57.,33.,28.]),
 'edge':([116.,572.,548.],[33.,38.,41.]),
 'bottom':([87.,489.,0.],[41.,41.,.01]),
 'top':([85.,689.,0.],[37.,44.,.01]),
 'blade':([21.,438.,0.],[24.,39.,.01]),
 'floor':([27.,190.,0.],[26.,44.,.01]),
 'cooler':([146.,257.,298.],[59.,33.,33.]),
 'gill':([1485.,708.,901.],[53.,34.,13.]),
 'repeat':([432.,683.,863.],[49.,46.,31.]),
 'arch':([865.,726.,903.],[40.,18.,8.])}
measure={
 'G':('good77-001',174.,[.76,-.78,.36,14.3,529.,264.],{
 'roof':[526,72],'wind1':[214,228],'wind2':[847,229],
 'foot1':[231,597],'foot2':[838,602],
 'duct1':[415,239],'duct2':[666,239],'peak':[539,199],
 'hood1':[267,257],'hood2':[813,258],'mark':[545,260],
 'beam1':[260,330],'beam2':[825,332],'drive1':[413,334],'drive2':[679,337],
 'flash1':[266,426],'flash2':[822,429],'vent1':[344,440],'vent2':[745,441],
 'edge1':[322,343],'edge2':[764,344],'bottom':[545,375],
 'top':[545,293],'blade':[542,395],'floor':[531,505],
 'cooler1':[418,470],'cooler2':[672,470]}),
 'S':('dbbolt-000',300.,[.66,.56,1.32,31.54,503.,357.],{
 'roof':[486,210],'wind1':[273,328],'wind2':[726,337],
 'foot1':[273,597],'foot2':[714,604],
 'duct1':[421,353],'duct2':[588,358],'peak':[499,334],
 'hood1':[308,365],'hood2':[698,372],'mark':[504,374],
 'beam1':[303,420],'beam2':[706,426],'drive1':[409,426],'drive2':[596,428],
 'flash1':[306,486],'flash2':[699,495],'vent1':[359,499],'vent2':[644,504],
 'edge1':[345,429],'edge2':[660,433],'bottom':[501,454],
 'top':[502,397],'blade':[501,469],'floor':[502,547],
 'cooler1':[412,522],'cooler2':[591,524]}),
 'P':('vb77-002',116.,[10.,.9,0.,13.96,437.,391.],{
 'roof':[401,268],'wind1':[226,375],'wind2':[636,377],
 'foot1':[242,642],'foot2':[706,642],
 'duct1':[406,403],'duct2':[584,405],'peak':[493,385],
 'hood1':[310,418],'hood2':[689,420],'mark':[518,424],
 'beam1':[312,475],'beam2':[712,474],'drive1':[428,479],'drive2':[617,480],
 'flash1':[316,546],'flash2':[712,546],'vent1':[372,556],'vent2':[656,554],
 'edge1':[361,483],'edge2':[671,484],'bottom':[513,505],
 'top':[519,449],'blade':[523,519],'floor':[507,598],'repeat1':[249,458]}),
 'B':('vb77-012',75.,[31.6,.03,-1.76,10.85,460.,386.],{
 'roof':[434,287],'wind1':[336,376],'wind2':[637,359],
 'front1':[441,513],'rear1':[180,488],'foot1':[451,593],
 'mark':[722,405],'beam1':[573,451],'beam2':[845,444],
 'drive1':[670,451],'drive2':[795,447],'flash1':[580,510],'vent1':[627,517],
 'edge1':[613,457],'edge2':[826,451],'bottom':[725,469],'top':[726,420],
 'blade':[743,483],'floor':[738,544],'gill1':[370,424],'repeat1':[505,438],'arch1':[439,421]}),
 'R':('good77-002',131.,[-25.,2.7,.03,14.8,557.,323.],{
 'roof':[565,182],'wind1':[291,297],'wind2':[740,302],
 'front2':[641,487],'rear2':[927,471],'foot2':[629,591],
 'duct1':[251,326],'duct2':[407,325],'peak':[347,301],
 'hood2':[519,336],'mark':[296,342],'beam1':[111,397],'beam2':[500,394],
 'drive1':[198,400],'drive2':[378,398],'edge1':[146,402],'edge2':[448,403],
 'flash1':[114,467],'flash2':[495,469],'vent1':[160,479],'vent2':[437,479],
 'bottom':[296,427],'top':[296,368],'blade':[295,445],'floor':[293,530],
 'cooler1':[206,500],'cooler2':[383,500],'gill2':[718,370],'repeat2':[576,375],'arch2':[642,357]}),
 'A':('dbbolt-008',120.,[24.,1.,-1.79,14.,489.,278.],{
 'roof':[488,151],'wind1':[334,260],'wind2':[701,244],
 'foot1':[439,513],'front1':[420,420],'rear1':[176,400],'arch1':[417,307],
 'duct1':[633,278],'duct2':[775,277],'peak':[701,256],'hood1':[542,292],'mark':[744,295],
 'beam1':[553,344],'beam2':[911,341],'drive1':[668,349],'drive2':[830,347],
 'flash1':[561,412],'flash2':[906,409],'vent1':[615,423],'vent2':[864,420],
 'edge1':[603,354],'edge2':[881,349],'bottom':[741,373],'top':[741,319],
 'blade':[742,385],'floor':[734,465],
 'cooler1':[664,442],'cooler2':[823,440],'gill1':[351,319],'repeat1':[482,326]}),
 'Q':('dbbolt-017',120.,[24.,4.,-1.2,14.,486.,316.],{
 'roof':[487,178],'wind1':[333,300],'wind2':[718,293],
 'foot1':[440,571],'front1':[417,479],'rear1':[180,413],'arch1':[409,367],
 'duct1':[629,344],'duct2':[769,341],'peak':[698,318],'mark':[737,364],
 'beam1':[551,416],'beam2':[903,405],'drive1':[662,420],'drive2':[822,414],
 'flash1':[557,482],'flash2':[898,470],'vent1':[609,492],'vent2':[856,482],
 'edge1':[599,424],'edge2':[872,416],'bottom':[738,442],'top':[738,389],
 'blade':[735,451],'floor':[728,534],
 'cooler1':[657,511],'cooler2':[814,504],'gill1':[352,366],'repeat1':[480,396]}),
 'W':('dbbolt-001',116.,[-12.,5.,1.,14.1,553.,221.],{
 'roof':[591,78],'wind1':[366,191],'wind2':[776,202],
 'foot2':[697,477],'front2':[714,378],'rear2':[884,307],'arch2':[729,271],
 'duct1':[369,242],'duct2':[521,249],'peak':[451,223],'hood1':[265,250],'hood2':[621,265],'mark':[419,268],
 'beam1':[239,306],'beam2':[614,323],'drive1':[325,317],'drive2':[497,324],
 'flash1':[243,371],'flash2':[606,391],'vent1':[287,384],'vent2':[552,398],
 'edge1':[273,318],'edge2':[563,334],'bottom':[414,344],'top':[414,292],
 'blade':[416,357],'floor':[414,438],
 'cooler1':[330,409],'cooler2':[500,417],'gill2':[770,270],'repeat2':[681,302]}),
 'D':('dbbolt-009',120.,[.65,4.2,.05,14.13,522.,307.],{
 'roof':[523,184],'wind1':[314,293],'wind2':[726,293],
 'foot1':[314,551],'foot2':[731,551],
 'duct1':[450,329],'duct2':[606,329],'peak':[528,306],
 'hood1':[343,341],'hood2':[711,341],'mark':[528,349],
 'beam1':[337,395],'beam2':[719,395],'drive1':[439,399],'drive2':[615,399],
 'flash1':[343,457],'flash2':[715,460],'vent1':[393,469],'vent2':[663,470],
 'edge1':[378,403],'edge2':[678,403],'bottom':[528,423],
 'top':[528,373],'blade':[527,437],'floor':[526,513],
 'cooler1':[441,491],'cooler2':[615,491],'repeat1':[287,372],'repeat2':[765,374]}),
 'C':('dbbolt-002',116.,[-43.86,4.6,1.9,15.29,548.,353.],{
 'roof':[586,259],'wind1':[396,343],'wind2':[618,350],
 'foot2':[463,544],'front2':[483,476],'rear2':[829,450],'arch2':[496,395],
 'duct1':[255,366],'duct2':[333,370],'peak':[297,354],'mark':[249,388],
 'beam2':[353,425],'drive1':[195,420],'drive2':[281,425],'edge2':[320,429],
 'flash1':[170,455],'flash2':[349,474],'vent1':[187,465],'vent2':[316,478],
 'bottom':[245,441],'top':[245,403],'blade':[241,449],'floor':[237,503],
 'cooler1':[207,484],'cooler2':[288,491],'gill2':[572,395],'repeat2':[407,411]}),
 'K':('vb77-006',49.,[19.,1.,-.52,5.78,387.,768.],{
 'roof':[367,637],'wind1':[230,753],'wind2':[659,750],
 'foot1':[306,1089],'front1':[274,972],'rear1':[135,866],'arch1':[267,824],
 'duct1':[547,796],'duct2':[725,792],'peak':[635,765],'hood1':[421,817],'hood2':[842,807],'mark':[681,822],
 'beam1':[429,893],'beam2':[882,879],'drive1':[586,897],'drive2':[800,890],
 'flash1':[438,988],'vent1':[519,996],'vent2':[839,978],
 'edge1':[495,905],'edge2':[859,889],'bottom':[678,924],'top':[678,854],
 'blade':[694,953],'floor':[679,1045],'gill1':[231,824],'repeat1':[340,869]}),
 'T':('dbbolt-025',95.,[-37.,17.,-1.,6.1,1041.,7.],{
 'duct1':[438,161],'duct2':[655,201],'peak':[570,143],
 'hood1':[289,165],'hood2':[774,270],'mark':[409,230],
 'beam2':[749,410],'drive1':[256,313],'drive2':[493,378],
 'flash1':[200,403],'flash2':[707,560],'vent1':[239,436],'vent2':[608,542],
 'edge2':[613,412],'bottom':[380,397],'top':[380,287],'blade':[365,441],'floor':[340,596],
 'cooler1':[281,496],'cooler2':[511,571],'repeat2':[906,371]})}
# A separate fit for the tail. The vertical datum is the road.
aft={
 'roof':([2432.,1327.,0.],[103.,.23,.01]),
 'front':([866.,337.,843.],[.01,8.,27.]),
 'rear':([3476.,337.,847.],[.01,8.,26.]),
 'ground':([3476.,0.,760.],[30.,1.,.01]),
 'plate':([4605.,397.,258.],[29.,32.,4.]),
 'lock':([4606.,723.,0.],[33.,32.,.01]),
 'badge':([4627.,870.,0.],[21.,38.,.01]),
 'peak':([4632.,905.,0.],[17.,33.,.01]),
 'fin':([4608.,902.,571.],[21.,34.,32.]),
 'caps':([4548.,831.,794.],[48.,41.,31.]),
 'pipe':([4638.,391.,524.],[30.,31.,26.]),
 'bar':([4648.,519.,0.],[18.,35.,.01]),
 'in':([4599.,715.,460.],[21.,40.,41.]),
 'out':([4576.,715.,741.],[26.,40.,32.]),
 'corner':([4504.,531.,873.],[57.,37.,19.]),
 'word':([4614.,811.,311.],[19.,36.,36.]),
 'hinge':([4526.,750.,632.],[34.,25.,28.]),
 'anchor':([4577.,398.,392.],[37.,38.,29.]),
 'rib':([1440.,688.,887.],[50.,31.,17.])}
rear={
 'L':('dbbolt-005',300.,[179.9,-.27,.3,30.5,549.,340.],{
 'roof':[543,195],'ground1':[779,599],'ground2':[316,598],
 'plate1':[633,477],'plate2':[471,475],'lock':[549,373],
 'peak':[551,320],'badge':[550,330],'fin1':[734,322],'fin2':[367,321],
 'caps1':[793,350],'caps2':[307,348],'bar':[550,435],
 'pipe1':[709,480],'pipe2':[386,472],'anchor1':[671,480],'anchor2':[426,474],
 'in1':[695,380],'in2':[404,374],'out1':[786,381],'out2':[313,374],
 'corner1':[824,439],'corner2':[270,432],'word':[649,348]}),
 'U':('dbbolt-006',90.,[150.,8.36,4.,12.56,627.,305.],{
 'roof':[561,195],'ground1':[652,560],'front1':[891,414],'rear1':[658,477],
 'plate1':[383,466],'plate2':[268,452],'lock':[326,369],'peak':[323,328],
 'badge':[321,335],'fin1':[457,342],'fin2':[196,315],'caps1':[503,372],'caps2':[165,335],
 'bar':[320,422],'pipe1':[439,479],'pipe2':[206,441],'anchor1':[406,475],'anchor2':[230,445],
 'in1':[429,389],'in2':[224,361],'out1':[500,395],'out2':[162,357],
 'corner1':[573,445],'corner2':[142,397],'word':[396,356],'rib1':[866,350]}),
 'H':('vb77-010',190.,[-130.,.0,-1.,32.2,497.,395.],{
 'roof':[543,302],'ground2':[576,555],'front2':[227,496],'rear2':[569,490],
 'plate1':[866,477],'plate2':[796,476],'lock':[831,410],'peak':[838,377],
 'badge':[838,384],'fin2':[756,375],'caps2':[725,395],'bar':[835,450],
 'pipe1':[903,478],'pipe2':[763,475],
 'in1':[895,415],'in2':[770,411],'out1':[936,417],'out2':[728,410],
 'corner1':[943,453],'corner2':[662,448],'word':[895,395],'rib2':[288,428]}),
 'F':('good77-015',99.,[-151.,17.,-.1,4.78,-559.,-135.],{
 'badge':[232,231],'lock':[169,433],'fin1':[806,95],
 'in1':[646,356],'out1':[919,307],'word':[524,258]})}
def X(name,p,features=features):
 key=name.rstrip('12')
 x,y,z=p[list(features).index(key)]
 return [x,y,-z if name.endswith('2') else z]
def pixels(x0,names,c):
 return project(xyz([X(k,x0)for k in names]),c)

def estimate(measure=measure,features=features,back=False):
 priors=np.array([k[0] for k in features.values()])
 dev=np.array([k[1] for k in features.values()])
 first=np.r_[priors.ravel(),*[q[2]+[q[1]]for q in measure.values()]]
 ptr={}
 for k,(file,mm,seed,targets)in measure.items():
  j=np.int32([list(features).index(n.rstrip('12'))for n in targets])
  sign=np.array([[1,1,-1 if n.endswith('2') else 1]for n in targets])
  weights=np.float64([{'roof':7.,'wind':5.,'front':5.,'rear':4.,'arch':6.,'foot':6.,'beam':2.7,'peak':3.9,'hood':4.9,'floor':3.1,'gill':5.,'guard':3.5,'wrap':3.5,'tip':2.9,'shoulder':3.}.get(n.rstrip('12'),1.93)for n in targets])*(2.8 if back and k=='F' else 2.4 if k in 'KT' else 1.18 if k in 'BC' else 1.)
  ptr[k]=j,sign,np.float64(list(targets.values())),weights[:,None]
 def decode(v):
  stations=v[:priors.size].reshape(-1,3)
  views={}
  for j,(k,(file,src,_,targets))in enumerate(measure.items()):
   u=v[priors.size+j*7:priors.size+j*7+7]
   h=673 if back and k=='F' else 713 if back and k=='H' else 1427 if k=='K' else 673 if k in 'RG' else 713 if k in 'BP' else 714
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
   parts.append([r/(1.98 if k in 'QBAWCSUF'else .85),(a-seed[0])/7.,(b-seed[1])/4.,(item['mm']-src)/(18. if k=='F' and back else 16. if k in 'GR'else 8. if k=='K'else 1.4)])
  if back:
   for a,b,error in [('in','out',[47.,1.,500.]),('fin','peak',[40.,8.,500.]),('pipe','anchor',[47.,8.,500.])]:
    parts.append((np.array(X(a,st,features))-X(b,st,features))/error)
   return np.concatenate(parts)
  for a,b,error in [('top','bottom',[19,500,500]),('drive','beam',[500,24,500]),
   ('flash','vent',[51.,500,500]),('duct','peak',[44.,500,500])]:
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
 aftst,rearcam=estimate(rear,aft,True)
 cam.update(rearcam)
 for k in ['hma','hmb']:
  data=json.loads((root/(k+'-lenses.json')).read_text())['11']
  lens=data['camera']
  cam[k]=dict(photo=data['ref'],refW=800,lens=lens,size=[800,round(lens[-1]*2)])
 # Crops are in the original reduced inspection frames. Keep all poses
 # locked, even where a variant has a different plate or amber lenses.
 cam['K']['frame']=[535.,861.,1070.]
 details={'lamp':['P',308,474,146],'extra':['K',583,894,168],'ring':['R',499,394,165],
 'light':['S',303,419,141],'rib':['T',502,383,272],'flute':['T',744,412,248],
 'apron':['G',537,445,622],'intake':['G',353,439,171],'corner':['K',442,984,157],
 'rail':['T',413,480,571],'guard':['P',349,533,111],'return':['B',549,486,216],
 'spat':['C',366,473,195],'blade':['P',514,518,343],'plate':['P',524,556,253],
 'blank':['G',541,337,552],'bonnet':['T',562,151,448],'badge':['T',412,231,139],
 'seal':['Q',698,328,222],'sweep':['W',418,255,469],'peak':['K',535,795,353],
 'edge':['T',603,427,175],'repeat':['T',914,372,197],'turn':['G',264,427,133],
 'hub':['C',487,475,159],'wheel':['A',421,420,272],'side':['C',573,393,157],
 'sill':['Q',294,441,233],'spoke':['B',442,513,196],'track':['R',744,476,404],
 'block':['S',501,497,354],'vent':['A',650,419,215],'valance':['D',530,477,561],
 'bright':['T',400,417,745],
 'pair':['L',543,375,584],'socket':['L',710,479,162],
 'badge2':['F',236,227,342],'letter':['F',521,255,337],
 'stack':['F',777,352,504],'seam':['F',789,151,387],
 'cove':['U',325,373,487],'chrome':['H',747,447,177],
 'valance2':['U',372,452,480],'plate2':['L',542,474,302]}
 return dict(aft=dict(zip(aft,aftst.round(3).tolist())),stations=dict(zip(features,st.round(3).tolist())),views=cam,details=details)
def draw_model(path,dst,keys):
 data=json.loads((base/'docs/V540Cameras.json').read_text())
 os.chdir(base/'cars')
 sys.path.insert(0,str(base/'cars/src'))
 from proof import draw,load
 os.environ['COACHWORK']=str(path)
 dst.mkdir(exist_ok=True,parents=True)
 model,res,pts=load(11,True)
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
 else:(base/'docs/V540Cameras.json').write_text(json.dumps(solve(),indent=1)+'\n')
