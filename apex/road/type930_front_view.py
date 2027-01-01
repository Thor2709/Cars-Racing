"""Common physical coordinates for the LE nose from independent angles.
Fits hand landmarks to EXIF-constrained photographs, not to a mesh outline.
Coordinates on 1120-pixel reproductions. Positions in millimetres."""
from type930_view import project,xyz,root,base,crop
from scipy.optimize import least_squares
from pathlib import Path
import json,sys,os,numpy as np
measure={
 'U':('le89-008',5710,[2.,5.,0.,5.71,526.,265.],{
   'roof':[520,131],'wind1':[310,264],'wind2':[756,266],
   'glass1':[290,371],'glass2':[823,372],'outer1':[240,372],'outer2':[870,372],
   'mark':[561,410],'joint1':[384,443],'joint2':[740,444],
   'washer1':[277,458],'washer2':[843,458],'flash1':[281,489],'flash2':[838,490],
   'plate1':[441,535],'plate2':[683,535],
   'c1':[392,571],'c2':[730,571],'fog1':[345,562],'fog2':[775,563],
   'lip':[558,615],'corner1':[229,459],'corner2':[883,460],
   'jet1':[451,266],'jet2':[630,267],'strip':[558,449]}),
 'V':('le89-000',5651,[1.2,16.,0.,5.96,547.,203.],{
   'roof':[542,101],'wind1':[336,252],'wind2':[769,252],
   'glass1':[319,407],'glass2':[824,407],'outer1':[271,408],'outer2':[869,408],
   'mark':[577,447],'joint1':[409,482],'joint2':[744,481],
   'washer1':[309,498],'washer2':[839,499],'flash1':[314,530],'flash2':[835,530],
   'plate1':[462,574],'plate2':[688,574],
   'c1':[418,607],'c2':[735,607],'fog1':[375,595],'fog2':[773,595],
   'lip':[574,643],'corner1':[259,500],'corner2':[878,500],
   'jet1':[470,262],'jet2':[648,262],'strip':[573,490]})}
# X measured from frontmost rubber, Y from ground and Z from centre plane.
# Last column is uncertainty for each free parameter. In the initial
# straight-on fit, height is better constrained than depth.
features={
 'roof':([2330.,1280.,0.],[149.,.001,.001]),
 'wind':([1680.,862.,643.],[66.,36.,34.]),
 'glass':([263.,674.,609.],[40.,49.,41.]),
 'outer':([273.,674.,723.],[40.,49.,37.]),
 'mark':([412.,584.,0.],[75.,40.,.001]),
 'joint':([274.,518.,406.],[57.,52.,55.]),
 'washer':([122.,483.,622.],[58.,49.,44.]),
 'flash':([93.,416.,625.],[55.,35.,43.]),
 'plate':([7.,313.,260.],[7.,59.,2.]),
 'c':([70.,243.,365.],[43.,63.,48.]),
 'fog':([109.,242.,479.],[44.,56.,44.]),
 'lip':([88.,139.,0.],[74.,47.,.001]),
 'corner':([179.,462.,745.],[67.,41.,35.]),
 'jet':([1364.,829.,237.],[100.,68.,52.]),
 'strip':([199.,502.,0.],[54.,48.,.001])}
measure.update({
'N':('le89-007',5886,[30.,2.,0.,6.9,463.,328.],{
 'front1':[445,501],'rear1':[236,447],'wind1':[391,343],'wind2':[661,340],
 'glass1':[568,410],'glass2':[851,404],'joint1':[646,455],'joint2':[828,449],
 'mark':[729,431],'washer1':[593,467],'washer2':[886,458],'plate1':[701,510],
 'plate2':[823,501],'flash1':[596,487],'flash2':[886,476],'c1':[670,537],
 'c2':[842,524],'fog1':[637,535],'fog2':[860,520],'jet1':[523,344],
 'jet2':[630,345],'corner1':[524,468]}),
'O':('le89-014',6000,[31.,10.,0.,6.9,455.,288.],{
 'front1':[443,474],'rear1':[231,384],'wind1':[392,312],'wind2':[648,292],
 'glass1':[560,406],'glass2':[828,372],'joint1':[633,442],'joint2':[805,418],
 'mark':[711,411],'washer1':[585,461],'washer2':[858,420],'plate1':[685,495],
 'plate2':[801,475],'flash1':[587,480],'flash2':[860,439],'c1':[656,520],
 'c2':[820,494],'fog1':[624,521],'fog2':[835,483],'jet1':[512,312],
 'jet2':[615,301],'corner1':[521,461]}),
'P':('le89-015',6000,[46.,18.,0.,6.7,464.,278.],{
 'front1':[480,500],'rear1':[176,366],'wind1':[386,316],'wind2':[639,273],
 'glass1':[628,443],'glass2':[849,376],'joint1':[696,479],'joint2':[838,424],
 'mark':[758,433],'washer1':[660,505],'washer2':[883,428],'plate1':[750,527],
 'plate2':[845,494],'flash1':[661,524],'c1':[721,554],'c2':[854,504],
 'fog1':[693,559],'fog2':[863,496],'jet1':[518,314],
 'jet2':[613,294],'corner1':[588,506]}),
'Q':('le89-017',6000,[33.,9.,0.,5.,327.,128.],{
 'front1':[258,446],'wind1':[182,182],'wind2':[594,155],
 'glass1':[450,366],'glass2':[874,301],'joint1':[571,434],'joint2':[846,382],
 'mark':[698,373],'washer1':[489,471],'washer2':[924,385],'plate1':[652,524],
 'plate2':[841,482],'flash1':[492,503],'flash2':[932,413],'c1':[605,567],
 'c2':[857,529],'fog1':[556,566],'fog2':[881,496],'jet1':[377,185],
 'jet2':[542,174],'corner1':[382,469]}),
'J':('le89-018',5760,[0.,10.,0.,3.8,791.,-6.],{
 'wind1':[523,130],'glass1':[551,289],'outer1':[462,292],
 'joint1':[727,419],'mark':[1036,356],'washer1':[542,448],'plate1':[848,592],
 'flash1':[550,504],'c1':[756,652],'fog1':[664,631],'jet1':[745,122],
 'jet2':[1025,120],'corner1':[446,433]}),
'K':('le89-022',6000,[0.,21.,0.,4.,330.,-62.],{
 'glass2':[556,290],'outer2':[630,292],'joint2':[407,416],'mark':[141,353],
 'washer2':[562,450],'plate2':[298,573],'flash2':[554,487],'c2':[382,609],
 'fog2':[455,593],'jet1':[107,2],'jet2':[373,9],'corner2':[642,406]}),
'M':('le89-020',6000,[-20.,18.,0.,4.,520.,-12.],{
 'wind2':[337,36],'glass2':[562,288],'outer2':[620,285],'joint2':[476,420],
 'mark':[213,411],'washer2':[616,420],'plate2':[436,604],'flash2':[633,460],
 'c2':[492,613],'fog2':[540,574],'jet2':[193,66],'corner2':[648,407]})})
features.update({'front':([932.,315.95,778.],[.001,7.,19.]),
 'rear':([3204.,313.45,823.],[.001,7.,25.])})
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
   f=1120.*50.*6000./(src*35.6)
   u=v[priors.size+j*6:priors.size+j*6+6]
   lens=[*u[:4],f/u[3],*u[4:],560.,373.5]
   t=np.float64(list(targets.values()))
   diff=pixels(stations,targets,lens)-t
   views[k]=dict(photo=file+'.jpg',lens=lens,refW=1120,size=[1120,747],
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
  # Parallel parts of the headlight housing, concentric with the glass.
  parts.append((np.array(X('outer1',st)[:2])-X('glass1',st)[:2])/[18.,3.])
  return np.concatenate(parts)
 opt=least_squares(delta,first,x_scale='jac',loss='soft_l1',f_scale=1.4)
 st,cam=decode(opt.x)
 for k in cam:cam[k].pop('deltas')
 return st,cam
def secondary(st):
 # Two Richmonds cars. Transfer fixed mounting stations, registration
 # landmarks and windscreen from the LE, withholding the lights.
 out={}
 for k,ref,mm,seed,targets in [
   ('B','rs930b-002',35.9,[1.,12.,0.,5.9,555.,374.],{
     'wind1':[405,386],'wind2':[719,386],'mark':[571,496],
     'joint1':[444,518],'joint2':[699,523],'jet1':[498,387],
     'jet2':[632,388],'washer1':[368,527],'washer2':[772,534],
     'flash1':[372,548],'flash2':[771,555],'strip':[572,527]}),
   ('E','rs930e-006',36.,[-1.,7.1,0.,5.1,547.,376.],{
     'wind1':[375,382],'wind2':[732,381],'mark':[553,502],
     'joint1':[407,530],'joint2':[699,529],'jet1':[481,382],
     'jet2':[629,382],'washer1':[321,543],'washer2':[787,539],
     'flash1':[324,566],'flash2':[783,562],'strip':[554,535]})]:
  def camera(x):return [*x[:4],1120*35./mm/x[3],*x[4:],560.,373.5]
  def resid(x):
   return np.r_[(pixels(st,targets,camera(x))-np.array(list(targets.values()))).ravel(),
     x[2]*1.4,(x[0]-seed[0])*.22]
  solve=least_squares(resid,seed,x_scale='jac',loss='soft_l1',f_scale=3.)
  dif=solve.fun[:-2].reshape(-1,2)
  out[k]=dict(photo=ref+'.jpg',size=[1120,747],refW=1120,lens=camera(solve.x),
   errors=dict(zip(targets,np.linalg.norm(dif,axis=1).round(3))))
 return out
def solve():
 st,cam=estimate()
 cam.update(secondary(st))
 for k in ['pgc','pgd','pge','pgf','pgg','pgh','pgi']:
  data=json.loads((root/(k+'-lenses.json')).read_text())['9']
  lens=data['camera']
  cam[k]=dict(photo=data['ref'],refW=800,lens=lens,size=[800,round(lens[-1]*2)])
 details={'glass':('U',289,376,185),'crest':('U',561,417,186),'lower':('U',351,548,284),
  'bumper':('V',582,535,707),'rim':('V',824,412,184),'air':('U',537,256,272),
  'grids':('U',558,572,393),'gasket':('J',569,283,350),'trough':('K',331,204,657),
  'bellows':('Q',367,462,212),'badge':('M',239,396,362),
  'prisms':('K',493,499,308),'detail':('J',595,563,440),
  'left':('N',572,410,215),'right':('pgh',393,298,153),'flags':('Q',139,158,197),
  'arch':('pgd',234,391,176),'side':('pgd',286,343,378),
  'rimR':('pgd',562,392,179),'duct':('pgd',490,369,139),
  'sill':('pge',365,406,404),'handle':('pgd',455,336,109),
  'panel':('P',331,375,301),'silhouette':('pgd',394,350,666),
  'tray':('Q',605,515,580),'three':('P',704,435,503),
  'h4':('B',376,461,198),'cut':('E',773,464,199),
  'bead':('N',377,332,197),'wiper':('J',810,114,561),
  'silver':('O',434,481,246),'doors':('pgd',431,330,369),
  'hinge':('Q',279,216,428),'washer':('J',563,445,286),
  'head':('V',561,365,726),'quarter':('pgi',518,335,390)}
 # Leave a narrow framing margin for the older profile cameras.
 cam['pgd']['frame']=[406,336,694]
 cam['pge']['frame']=[418,330,727]
 return dict(stations=dict(zip(features,st.round(3).tolist())),views=cam,details=details)
def draw_model(path,dst,keys):
 data=json.loads((base/'docs/Type930FrontCameras.json').read_text())
 os.chdir(base/'cars')
 sys.path.insert(0,str(base/'cars/src'))
 from proof import draw,load,project3
 os.environ['COACHWORK']=str(path)
 model,res,pts=load(9,True)
 dst.mkdir(exist_ok=True,parents=True)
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
 else:(base/'docs/Type930FrontCameras.json').write_text(json.dumps(solve(),indent=1)+'\n')
