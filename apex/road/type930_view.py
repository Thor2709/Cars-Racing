"""Compare the upright Type 930. Input points are millimetres in body space.
Camera observations are manually placed on 1050-pixel copies, without sampling
or embedding any photograph in the model. Fit once, lock for both meshes."""
from pathlib import Path
import os,sys,json
import numpy as np
from scipy.optimize import least_squares
from estate_view import base,crop
from match import project
root=base/'road'
def xyz(p):
 x,y,z=np.float64(p).T
 return np.stack([-z,y,2068.-x],axis=-1)*.001
# View, photo ID, width before resampling, wheel contact U at rear, ground V,
# roof U,V, near fender tangents (U), plate left / top / right / bottom.
scenes={
 'L':('le89-004',5800,[294,731],529,[505,186],[253,767],[431,442,607,480]),
 'H':('le89-011',6000,[300,711],506,[506,152],[268,747],[436,463,599,497]),
 'S':('pr89r-014',7934,[293,753],550,[528,186],[260,789],[430,474,612,515])}
def fit(k):
 ref,src,tyres,y0,(xr,yr),edges,(l,t,r,b)=scenes[k]
 studio=k=='S'
 w,h=1050,656 if studio else 700
 foc=50.*w*(8256./(35.9*src)if studio else 6000./(35.6*src))
 def cam(v):
  yaw,pitch,roll,d,u,v=v[:6]
  return [yaw,pitch,roll,d,foc/d,u,v,w/2,h/2]
 def res(x):
  c=cam(x)
  def uv(*p):return project(xyz(p),c)
  # The intermediate rear plane of the number plate is used for
  # horizontal scale only. Its actual height is one of the unknowns.
  tyres2=uv((3204.,2,-746.),(3204.,2,746.))
  roof=uv((2420.,1280.,0.))[0]
  shoulders=uv((3400.,560.,-887.5),(3400.,560.,887.5))
  marker=uv((4196.,x[6],-260.),(4196.,x[6],260.))
  return np.r_[ (tyres2[:,0]-tyres)/6,(tyres2[:,1]-y0)/2.3,(roof-[xr,yr])/[6,2.5],
   (shoulders[:,0]-edges)/3.1,(marker[:,0]-[l,r])/3.4,(marker[:,1]-.5*(t+b))/1.5,x[2]/.65,(x[6]-300.)/54.]
 seed=[180.,14. if k=='H' else 3.,0.,7.2,xr,yr+104,300.]
 solve=least_squares(res,seed)
 return dict(photo=ref+'.jpg',refW=w,size=[w,h],lens=cam(solve.x),focalPx=foc,
  plateHeightEstimate=float(solve.x[6]),normalized=solve.fun.round(3).tolist())
# Bundle all three rear views. The dimensions of the tyres and the overall
# height constrain the pose. The plate width is a nominal UK width. Its
# offset from the bumper and the small changes in ride height are uncertain.
def camera_set():
 keys=['L','H','S']
 init={k:fit(k)for k in keys}
 seed=[363.,510.,420.,42.,892.,591.,4095.]
 def make(x,k,j):
  p=x[7+j*7:14+j*7]
  a,b,r,d,u,v=p[:6]
  cam=init[k]['lens'].copy()
  cam[:7]=[a,b,r,d,init[k]['focalPx']/d,u,v]
  return cam,p[-1]
 def res(x):
  plate,ctr,width,hh,wing,wingz,wingx=x[:7]
  out=list((x[:7]-seed)/[80,80,22,9,100,33,58])
  for j,k in enumerate(keys):
   c,h=make(x,k,j)
   ref,src,tyres,y0,(xr,yr),edges,(l,t,r,b)=scenes[k]
   def uv(*p):return project(xyz(p),c)
   def pair(ax,ay,z):return uv((ax,ay,-z),(ax,ay,z))
   wheel=pair(3204.,2.,746.)
   # The tyre contact patch and the bottom of its silhouette separate
   # at higher camera elevations. Correct the latter to first order.
   ground=y0-312.*(1.-np.cos(np.deg2rad(c[1])))*.27
   roof=uv((h,1280.,0.))[0]
   shoulders=pair(3400.,563.,887.5)
   reg=pair(4201.,plate,260.)
   bar=pair(4117.,ctr,width)
   # Roof run, camera levelling and the UK plinth.
   out.extend(np.r_[(wheel[:,0]-tyres)/7.5,(wheel[:,1]-ground)/2.5,(roof-[xr,yr])/[6,2.6],(shoulders[:,0]-edges)/3.4,(reg[:,0]-[l,r])/3.3,(reg[:,1]-.5*(t+b))/1.85,c[2]/.65,(h-2390.)/185.])
   L,R,T,B,A,C,D={'L':[373.,660.,403.,432.,316.,705.,283.],'H':[382.,647.,424.,450.,328.,692.,322.],'S':[374.,670.,429.,459.,320.,727.,310.]}[k]
   top,bottom=uv((4145.,ctr+hh,0.),(4145.,ctr-hh,0.))[:,1]
   wall=pair(wingx-69.,wing-11.,wingz)
   lip=uv((wingx,wing,0.))[0,1]
   out.extend(np.r_[(bar[:,0]-[L,R])/2.,(np.array([top,bottom])-[T,B])/2.,(wall[:,0]-[A,C])/4.,(lip-D)/3.])
  return np.array(out)
 X=np.r_[seed,*[[*init[k]['lens'][:4],*init[k]['lens'][5:7],2370.]for k in keys]]
 solve=least_squares(res,X,loss='soft_l1',f_scale=1.4)
 estimates=['plate centre','panel centre','panel half span','panel half height','rubber trailing edge height','wing half span','wing trailing station']
 out={}
 for j,k in enumerate(keys):
  c,r=make(solve.x,k,j)
  q=init[k]
  q.pop('plateHeightEstimate')
  q.update(lens=c,roofStation=r,normalized=solve.fun[7+j*21:28+j*21].round(3).tolist(),
   sharedMM=dict(zip(estimates,solve.x[:7].round(2))))
  out[k]=q
 return out
def registration():
 # Additional angles calibrated against the same fixed millimetre frame.
 # Detector points are hand measurements, not feature matches on the mesh.
 anchors={
 'tl':(4120.,556.,-425.),'tr':(4120.,556.,425.),
 'bl':(4120.,471.,-425.),'br':(4120.,471.,425.),
 'lu':(4196.,436.,-258.),'ru':(4196.,436.,258.),
 'lb':(4196.,330.,-258.),'rb':(4196.,330.,258.),
 'L':(4106.,512.,-522.),'R':(4106.,512.,522.),
 'r1':(4125.,512.,443.),'r2':(4100.,512.,550.),'r3':(3987.,515.,674.),
 'btr':(4122.,555.,442.),'bend':(3991.,558.,668.),'lowend':(3975.,471.,670.),'eye':(4133.,384.,543.),
 'turbo':(4052.,625.,0.),'left':(4141.,513.,-282.),'right':(4141.,513.,282.),
 'e1':(4148.,513.,-232.),'e2':(4148.,513.,232.),
 'p1':(4291.,381.,-381.),'p2':(4291.,381.,381.),
 'keep':(4143.,557.,0.),'mid':(4143.,470.,0.),
 'seal1':(3933.,689.,-418.),'seal2':(3933.,689.,418.),
 'f1':(932.,315.,-799.),'f2':(932.,315.,799.),
 'w1':(3204.,314.,-834.),'w2':(3204.,314.,834.),
 'b1':(4196.,383.,-272.),'b2':(4196.,383.,272.),
 'tag1':(4196.,374.,-535.),'tag2':(4196.,374.,535.),
 'rr':(4087.,900.,0.),'lip1':(4066.,885.,-539.),'lip2':(4066.,885.,539.),
 'lower1':(3560.,904.,-456.),'lower2':(3560.,904.,456.)}
 cases={
  'A':('le89-005',5786,50,[149.,6.,1.,7.2,461.,249.],{
   'tl':[169,282],'tr':[332,304],'bl':[169,302],'br':[332,323],'lu':[182,313],'ru':[282,327],'lb':[177,340],'rb':[279,353],
   'turbo':[252,275],'L':[157,292],'R':[353,316],'w2':[512,351],'f2':[647,316],
   'seal1':[195,256],'seal2':[349,269],'b1':[178,326],'tag2':[381,344],'left':[191,294],'right':[298,311],
   'lower1':[238,212],'lower2':[368,213]}),

  'W':('le89-003',5581,50,[-147.,4.,0.,8.,456.,320.],{
   'tl':[594,426],'tr':[794,416],'bl':[594,451],'br':[794,438],'lu':[650,456],'ru':[774,447],'lb':[652,489],'rb':[775,478],
   'turbo':[691,399],'L':[565,438],'R':[807,428],'w1':[375,477],'f1':[221,423],'seal1':[575,385],'seal2':[768,380],
   'tag1':[583,477],'b1':[645,471],'left':[635,439],'right':[761,430],'lip1':[520,336],'lip2':[811,336]}),
  'Q':('le89-012',6000,50,[147.,13.,-.1,7.9,552.,284.],{
   'tl':[253,383],'tr':[453,415],'bl':[253,404],'br':[453,438],'lu':[277,423],'ru':[397,443],'lb':[273,450],'rb':[395,475],
   'turbo':[355,373],'L':[238,391],'R':[481,430],'w2':[661,448],'f2':[827,345],
   'seal1':[284,341],'seal2':[470,369],'tag2':[461,470],'left':[282,400],'right':[413,423],'lip1':[235,305],'lip2':[535,328],
   'lower1':[346,269],'lower2':[549,289]}),
  'J':('pr89r-028',8042,48,[148.,-.2,0.,3.35,1544.,131.],{
   'tl':[240,245],'tr':[975,256],'bl':[240,316],'br':[972,349],'left':[321,289],'right':[794,296],
   'e1':[352,282],'e2':[745,296],'turbo':[560,173],'lu':[285,358],'ru':[716,396],'lb':[274,460],'rb':[712,515],
   'b1':[268,401],'b2':[741,464],'tag1':[112,393]}),
  'D':('le89-054',6000,50,[-160.,32.,0.,3.82,224.,-175.],{
   'tl':[518,374],'bl':[516,421],'left':[597,409],'right':[966,480],'e1':[629,411],'e2':[930,465],
   'turbo':[785,362],'lu':[604,475],'ru':[939,528],'lb':[598,539],'rb':[925,602],'b1':[588,503],
   'seal1':[558,270],'L':[464,383],'p1':[499,491],'tag1':[436,473]}),
  'E':('pr89r-059',7934,48,[128.,23.,0.,3.37,1705.,-338.],{
   'tr':[338,284],'br':[338,394],'right':[212,297],'e2':[158,269],
   'R':[456,365],'r1':[356,352],'r2':[493,375],'r3':[779,346],
   'bend':[774,289],'lowend':[811,389],'eye':[338,580]})}
 out={}
 for name,(file,src,mm,seed,points)in cases.items():
  W=800 if name=='A' else 1050
  H=533 if name=='A' else 700 if file.startswith('le')else 656
  focal=W*mm*(6000./(35.6*src)if file.startswith('le') else 8256./(35.9*src))
  p=xyz([anchors[q]for q in points]);r=np.asarray(list(points.values()))
  def lens(x):return [*x[:4],focal/x[3],*x[4:],W/2,H/2]
  def test(x):return project(p,lens(x))-r
  def cost(x):return np.r_[test(x).ravel(),x[2]*2.5]
  guess=seed.copy()
  # Initialise off-axis close-ups at the aim point implied by all
  # correspondences, including magnification from the near plane.
  for _ in range(8):
   lab=lens(guess)
   dx,dy=test(guess).mean(0)*(.91-.82*1.88/guess[3])
   guess[4]-=dx;guess[5]-=dy
  fit=least_squares(cost,guess,loss='soft_l1',f_scale=5.,max_nfev=600,
   bounds=([seed[0]-32.,-22.,-25.,2.38,-1e4,-1e4],[seed[0]+32.,55.,25.,20.,1e4,1e4]))
  err=np.linalg.norm(test(fit.x),axis=1)
  out[name]=dict(photo=file+'.jpg',lens=lens(fit.x),size=[W,H],refW=W,
    medianPx=round(float(np.median(err)),2),maximumPx=round(float(max(err)),2),errors=dict(zip(points,err.round(2))))
 return out
def views():
 out={**camera_set(),**registration()}
 for k in ['pgc','pgd','pgf','pgg','pgh','pgi']:
  data=json.loads((root/(k+'-lenses.json')).read_text())['9']
  lens=data['camera']
  out[k]=dict(photo=data['ref'],refW=800,lens=lens,size=[800,round(lens[-1]*2)])
 for k,frame in dict(L=[513,362,768],S=[526,368,774],H=[507,337,771],Q=[528,344,836],W=[525,398,880],
  pgd=[413,323,713],pgc=[403,298,656],pgf=[400,283,695],A=[400,283,695]).items():out[k]['frame']=frame
 return out
def details():
 return {'bar':('L',516,410,337),'lamps':('S',678,447,196),'left':('L',331,439,160),
  'cover':('H',510,361,423),'edges':('L',511,398,574),'valance':('L',516,479,534),
  'pipes':('H',684,487,172),'bumper':('S',360,494,218),'centre':('S',522,434,384),'rating':('J',603,295,527),
  'letters':('J',553,293,431),'socket':('E',558,354,544),'indicator':('E',616,354,439),
  'angle':('D',745,395,587),'mount':('D',477,453,303),'grille':('D',694,179,509),
  'lid':('D',779,331,369),'far':('Q',408,426,417),'right':('Q',499,453,263),
  'low':('W',576,474,240),'arch':('W',482,452,444),'joint':('pgf',367,329,157),
  'top':('H',512,275,447),'bulb':('L',320,419,88),'lit':('S',699,444,116),
  'reflector':('L',418,420,115),'family':('Q',398,367,461),'script':('S',521,404,187),
  'side':('pgd',619,349,255),'shelf':('pgc',247,290,256),'vents':('W',349,399,260)}
def generate():
 data=views()
 for k in scenes:
  row=data[k];c=row['lens']
  print(k,np.round(c,2),list(row["sharedMM"].values()),row['normalized'])
  print('centres',project(xyz([(4181.,y,0.)for y in [0.,100.,250.,350.,450.,550.,650.,750.,850.]]),c)[:,1].round(1))
 target=base/'docs/Type930Cameras.json'
 target.write_text(json.dumps(dict(views=data,details=details()),indent=1)+'\n')
def render(source,target,keys):
 spec=json.loads((base/'docs/Type930Cameras.json').read_text())
 v=spec['views'];d=spec['details']
 os.chdir(base/'cars')
 sys.path.insert(0,str(base/'cars/src'))
 from proof import draw,load,project3
 os.environ['COACHWORK']=str(source)
 model,res,pts=load(9,True)
 target.mkdir(exist_ok=True,parents=True)
 for key in keys:
  if key in d:
   k,x,y,w=d[key];c=crop(v[k]['lens'],[x,y],w)
  elif key.startswith('orb'):
   angle,pitch=map(float,key[3:].split('p'))
   lens=[angle,pitch,0.,8.7,1.,250.,150.,250.,150.]
   pix=project3(pts,lens);l=pix.min(0);r=pix.max(0)
   c=crop(lens,.5*(l+r),max((r-l)/[.908,.544]))
  else:
   info=v[key];lens=info['lens'];w,h=info['size']
   centre=np.array([.5*w,.5*h])
   width=w
   if 'frame'in info:
    x,y,width=info['frame'];centre=np.array([x,y])
   c=crop(lens,centre,width)
  draw(model,c,True).save(target/(key+'.jpg'),quality=96,subsampling=0)
  print(key,end=' ',flush=True)
 print(flush=True)
 for r in res:r.release()
if __name__=='__main__':
 if len(sys.argv)==1:generate()
 else:render(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve(),sys.argv[3:])
