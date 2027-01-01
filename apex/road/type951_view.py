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
'roof':([2270.,1275.,0.],[131.,.4,.001]),
'wind':([1539.,869.,670.],[91.,42.,41.]),
'glass':([174.,697.,506.],[76.,45.,44.]),
'eyebrow':([185.,816.,414.],[66.,54.,54.]),
'mark':([232.,644.,0.],[99.,52.,.001]),
'seam':([351.,682.,0.],[86.,64.,.001]),
'joint':([351.,675.,381.],[78.,64.,53.]),
'cap':([370.,676.,629.],[71.,64.,58.]),
'foot':([152.,574.,442.],[55.,44.,43.]),
'tip':([178.,572.,608.],[55.,47.,38.]),
'line':([69.,553.,0.],[12.,39.,.001]),
'washer':([95.,523.,507.],[39.,44.,51.]),
'flash':([79.,469.,489.],[37.,46.,44.]),
'aux':([64.,392.,489.],[43.,36.,44.]),
'plate':([5.,391.,260.],[6.,43.,1.8]),
'grille':([20.,249.,0.],[33.,45.,.001]),
'lip':([71.,184.,0.],[57.,49.,.001]),
'jet':([1426.,872.,232.],[107.,56.,48.]),
'front':([840.,315.7,825.],[.001,7.,23.]),
'rear':([3240.,313.45,827.],[.001,7.,29.])}
measure={
'U':('m30new-013',49,[.9,5.3,0.,7.2,528.,314.],{
 'roof':[519,173],'wind1':[273,299],'wind2':[772,296],
 'jet1':[425,296],'jet2':[615,295],'glass1':[300,384],'glass2':[751,383],
 'eyebrow1':[338,330],'eyebrow2':[710,329],
 'mark':[525,386],'seam':[525,369],'joint1':[352,370],'joint2':[695,370],
 'tip1':[258,427],'tip2':[793,424],'foot1':[338,427],'foot2':[713,427],
 'line':[525,438],'washer1':[298,446],'washer2':[753,444],
 'flash1':[306,474],'flash2':[744,472],'aux1':[307,512],'aux2':[744,510],
 'plate1':[408,508],'plate2':[642,507],'grille':[525,569],'lip':[525,594]}),
'D':('m30new-014',51.*3888/3611,[.5,5.,0.,7.6,536.,303.],{
 'roof':[532,168],'wind1':[282,303],'wind2':[795,304],
 'jet1':[438,302],'jet2':[637,302],
 'mark':[543,402],'seam':[543,384],'joint1':[371,385],'joint2':[715,384],
 'cap1':[263,388],'cap2':[822,387],
 'tip1':[273,442],'tip2':[812,441],'foot1':[350,444],'foot2':[737,443],
 'line':[543,456],'washer1':[314,465],'washer2':[774,463],
 'flash1':[321,492],'flash2':[765,490],'aux1':[323,531],'aux2':[764,529],
 'plate1':[425,528],'plate2':[662,526],'grille':[544,589],'lip':[543,614]}),
'N':('m30new-001',54,[43.,7.,0.,11.,473.,323.],{
 'front1':[458,506],'rear1':[150,467],'wind1':[355,326],'wind2':[708,310],
 'jet1':[524,323],'jet2':[663,319],
 'mark':[797,397],'seam':[797,384],'joint1':[666,390],'joint2':[879,380],
 'cap1':[588,396],'cap2':[937,379],
 'foot1':[698,436],'tip1':[642,438],'foot2':[925,423],'tip2':[962,419],
 'line':[826,441],'washer1':[683,453],'washer2':[958,435],
 'flash1':[692,473],'flash2':[955,455],'aux1':[690,504],'aux2':[951,483],
 'plate1':[765,495],'plate2':[907,484],'grille':[833,536],'lip':[834,561]}),
'O':('m30new-002',55,[-43.,6.,0.,11.,547.,307.],{
 'front2':[607,511],'rear2':[908,454],'wind1':[333,311],'wind2':[702,318],
 'jet1':[387,315],'jet2':[547,321],
 'mark':[260,405],'seam':[269,390],'joint1':[175,387],'joint2':[397,396],
 'cap2':[477,401],'cap1':[119,385],
 'foot2':[365,444],'tip2':[429,445],'foot1':[119,432],'tip1':[88,428],
 'line':[224,448],'washer2':[384,462],'washer1':[96,446],
 'flash1':[96,468],'flash2':[374,483],'aux1':[98,496],'aux2':[377,515],
 'plate1':[149,497],'plate2':[294,508],'grille':[226,547],'lip':[228,572]}),
'J':('m30new-022',52,[1.,6.,0.,5.2,940.,89.],{
 'wind1':[473,208],'mark':[982,300],'joint1':[683,279],'cap1':[502,286],
 'tip1':[537,371],'foot1':[671,370],'line':[987,389],'washer1':[613,405],
 'flash1':[629,451],'aux1':[630,518],'plate1':[805,507]}),
'K':('m30new-023',50,[6.,4.,0.,3.6,1300.,4.],{
 'wind1':[436,156],'glass1':[645,359],'eyebrow1':[754,187],'joint1':[794,319],
 'foot1':[757,504],'tip1':[515,500],'washer1':[656,572],'flash1':[693,660]})}
def X(name,p):
 key=name.rstrip('12')
 x,y,z=p[list(features).index(key)]
 return [x,y,-z if name.endswith('2') else z]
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
   lens=[*u[:4],f/u[3],*u[4:],536.,362.5 if k=='D'else 357.5]
   t=np.float64(list(targets.values()))
   diff=pixels(stations,targets,lens)-t
   views[k]=dict(photo=file+'.jpg',lens=lens,refW=1072,size=[1072,725 if k=='D'else 715],
      deltas=diff,errors=dict(zip(targets,np.linalg.norm(diff,axis=1).round(3))))
  return stations,views
 def delta(v):
  st,cam=decode(v)
  parts=[((st-priors)/dev).ravel()]
  for k,item in cam.items():
   labels=list(measure[k][3])
   weights=np.array([{'roof':6.,'wind1':4.,'wind2':4.,'corner1':4.,'corner2':4.}.get(t,1.83)for t in labels])*(1.65 if k in ('J','K','M') else 1.25 if k=='Q' else 1.)
   parts.append((item['deltas']/weights[:,None]).ravel())
   parts.append([item['lens'][2]/.55])
  for a,b,error in [('joint','cap',[24,8,500]),('foot','tip',[24,7,500]),('seam','joint',[10,8,500]),('aux','flash',[11,300,4]),('glass','eyebrow',[12,200,500])]:
   parts.append((np.array(X(a,st))-X(b,st))/error)
  return np.concatenate(parts)
 opt=least_squares(delta,first,x_scale='jac',loss='soft_l1',f_scale=1.4)
 st,cam=decode(opt.x)
 for k in cam:cam[k].pop('deltas')
 return st,cam

def secondary(st):
 out={}
 for k,file,mm,sensor,seed,obs in [
  ('A','p44rose-039',105.,35.6,[0.,-1.,0.,7.9,536.,320.],
    [[535,126],[237,270],[835,269],[537,358],[535,339],[334,342],[742,340],
      [264,429],[806,426],[272,461],[798,459],[536,551]]),
  ('B','p44rose-040',105.,35.6,[0.,-.8,0.,7.8,536.,320.],
    [[534,122],[228,272],[840,272],[537,360],[535,340],[332,343],[743,339],
      [260,433],[812,426],[271,465],[803,459],[536,558]]),
  ('C','p44rose-001',70.,35.6,[0.,-3.,0.,6.5,527.,350.],
    [[526,220],[289,330],[767,332],[536,391],[535,376],[367,379],[703,377],
      [307,450],[762,448],[317,477],[753,475],[535,570]]),
  ('E','p44rose-009',70.,35.6,[0.,-2.,0.,6.5,527.,350.],
    [[521,193],[274,315],[789,318],[534,392],[534,374],[355,378],[713,376],
     [290,455],[776,454],[300,484],[767,483],[532,584]]),
  ('F','rm944g-002',38.,35.9,[1.,5.,0.,5.7,523.,412.],
    [[509,280],[356,368],[675,369],[527,458],[527,443],[408,444],[645,443],
     [368,504],[690,503],[375,524],[684,524],[528,589]]),
  ('G','rm944r-002',34.5,35.9,[1.,5.,0.,5.4,540.,417.],
    [[544,279],[389,365],[711,365],[557,449],[557,435],[437,436],[674,435],
     [395,496],[720,496],[401,516],[714,515],[556,581]]),
  ('H','rm944s-002',39.,35.9,[1.,5.,0.,5.8,525.,421.],
    [[517,290],[366,377],[685,379],[535,462],[535,448],[418,448],[650,448],
     [378,506],[694,507],[384,527],[689,527],[536,593]])]:
  names='roof wind1 wind2 mark seam joint1 joint2 washer1 washer2 flash1 flash2 grille'.split()
  def camera(x):return [*x[:4],1072*mm/sensor/x[3],*x[4:],536.,357.5]
  def resid(x):
   return np.r_[(pixels(st,names,camera(x))-np.float64(obs)).ravel(),
     x[2]*1.8,(x[0]-seed[0])*.43]
  r=least_squares(resid,seed,x_scale='jac',loss='soft_l1',f_scale=2.3)
  diff=r.fun[:-2].reshape(-1,2)
  out[k]=dict(photo=file+'.jpg',size=[1072,715],refW=1072,lens=camera(r.x),
   errors=dict(zip(names,np.linalg.norm(diff,axis=1).round(3))))
 return out
def solve():
 st,cam=estimate()
 cam.update(secondary(st))
 for k in ['pgc','pgd','pge','pgf','pgg','pgh','pgi']:
  data=json.loads((root/(k+'-lenses.json')).read_text())['8']
  lens=data['camera']
  cam[k]=dict(photo=data['ref'],refW=800,lens=lens,size=[800,round(lens[-1]*2)])
 for k,p in cam.items():p['raised']=k in ['U','K','A','B','pgd']
 details={
  'lid':('J',597,332,264),'flip':('K',638,356,589),'glass':('K',648,358,461),
  'holder':('U',751,378,225),'head':('U',523,397,708),
  'crest':('J',957,309,229),'aux':('J',627,515,315),'lamp':('J',624,451,304),
  'valance':('J',696,601,485),'air':('U',519,557,565),
  'jet':('K',657,575,203),'housing':('pgd',264,338,175),
  'sides':('O',418,439,304),'front':('N',670,452,302),
  'lights':('A',269,353,309),'beam':('B',803,336,278),'closed':('E',331,418,343),
  'shut':('C',758,415,288),'bumper':('G',559,524,478),'fog':('F',375,539,163),
  'tabs':('H',675,544,152),'line':('D',541,395,733),
  'corner':('pgd',166,400,214),'nose':('pgg',215,323,277),
  'profile':('pgh',645,347,278),'other':('pge',186,364,246),
  'rear':('pgf',513,336,397),'cut':('U',750,393,295)}
 return dict(stations=dict(zip(features,st.round(3).tolist())),views=cam,details=details)
def draw_model(path,dst,keys):
 data=json.loads((base/'docs/Type951Cameras.json').read_text())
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
 else:(base/'docs/Type951Cameras.json').write_text(json.dumps(solve(),indent=1)+'\n')
