"""DB5 coupé. Manual tie points on 1070 px working copies.
Fit pose and common stations, then freeze for both comparison cars.
Several cars in the set have different side lamps, mirrors or bumpers.
"""
from type930_view import root,base,project,crop
from pathlib import Path
from scipy.optimize import least_squares
import numpy as np,os,sys,json
def xyz(points):
 x,y,z=np.float64(points).T
 return np.stack([-z,y,2032.5-x],axis=-1)*.001
features={
 'roof':([2320,1320,0],[135,.6,.001]),'wind':([1625,941,657],[60,24,39]),
 'front':([788,337,800],[.01,6,20]),'rear':([3277,337,795],[.01,6,20]),
 'foot':([788,1,686],[55,.3,.01]),'gill':([1430,697,824],[56,40,8]),
 'crest':([264,793,0],[79,35,.001]),'hood':([417,842,0],[74,40,.001]),
 'edge':([419,832,363],[75,41,28]),'duct':([564,879,209],[106,31,17]),
 'pilot':([97,515,654],[49,38,28]),'top':([267,815,654],[58,42,28]),
 'tab':([107,589,657],[36,33,28]),'in':([169,702,548],[51,38,23]),
 'out':([195,702,758],[53,38,23]),'lamp':([236,680,656],[63,36,26]),
 'peak':([93,711,0],[37,43,.001]),'waist':([102,470,0],[37,30,.001]),
 'rim':([124,537,514],[35,44,26]),'shoulder':([121,652,352],[40,46,29]),
 'lobe':([64,526,477],[17,30,23]),'wrap':([399,365,807],[37,36,13]),
 'tip':([30,320,479],[16,39,21]),'guard':([38,380,0],[14,30,.001]),
 'oil':([123,283,0],[36,24,.001]),'port':([121,291,229],[45,31,14]),
 'arch':([788,723,831],[40,18,4])}
measure={
 'G':('good65-007',158.,[0.,-1.4,0.,14.6,536.,274.],{
 'roof':[527,103],'wind1':[290,244],'wind2':[784,243],
 'foot1':[273,588],'foot2':[807,586],
 'crest':[539,282],'hood':[538,273],'edge1':[399,278],'edge2':[680,278],
 'duct1':[456,256],'duct2':[622,256],
 'pilot1':[281,384],'pilot2':[800,386],'top1':[282,274],'top2':[798,269],
 'tab1':[281,360],'tab2':[801,360],
 'in1':[324,316],'in2':[757,315],'out1':[239,316],'out2':[841,315],
 'lamp1':[280,323],'lamp2':[800,321],
 'peak':[541,310],'waist':[541,411],'rim1':[332,381],'rim2':[749,382],
 'shoulder1':[398,337],'shoulder2':[682,337],
 'lobe1':[348,378],'lobe2':[735,379],'tip1':[347,471],'tip2':[735,473],
 'guard':[541,442],'oil':[539,494],'port1':[444,476],'port2':[632,475]}),
 'E':('good65-008',158.,[35.,-1.1,0.,17.9,479.,283.],{
 'front1':[444,450],'rear1':[173,436],'arch1':[431,333],'gill1':[349,341],
 'wind1':[339,278],'wind2':[701,266],
 'crest':[766,314],'hood':[767,307],'edge1':[646,312],'edge2':[841,312],
 'duct1':[665,292],'duct2':[783,291],
 'pilot1':[578,398],'pilot2':[949,398],'top1':[548,305],'top2':[922,303],
 'tab1':[578,378],'tab2':[952,379],'lamp1':[561,346],'lamp2':[936,345],
 'peak':[763,338],'waist':[763,419],'rim1':[614,396],'rim2':[913,397],
 'lobe1':[635,394],'lobe2':[914,395],'tip1':[634,471],'tip2':[912,471],
 'guard':[767,448],'wrap1':[490,446],'oil':[764,485],'port1':[693,474],'port2':[832,474]}),
 'H':('good65-000',162.,[49.,-1.,0.,21.,508.,325.],{
 'front1':[604,449],'rear1':[214,453],'arch1':[604,353],'gill1':[482,363],
 'wind1':[433,309],'wind2':[693,299],
 'crest':[869,335],'duct1':[781,320],'duct2':[854,320],
 'pilot1':[753,400],'pilot2':[983,404],'top1':[717,327],'top2':[954,331],
 'tab1':[753,387],'tab2':[983,390],'lamp1':[731,360],'lamp2':[967,361],
 'peak':[868,353],'waist':[868,417],'rim1':[775,400],'rim2':[955,400],
 'lobe1':[795,397],'lobe2':[970,401],'tip1':[795,457],'tip2':[967,456],
 'guard':[867,440],'wrap1':[675,439],'oil':[868,472],'port1':[824,461],'port2':[910,461]}),
 'M':('good65-006',161.,[-48.,-1.3,0.,20.,554.,322.],{
 'front2':[464,449],'rear2':[843,448],'arch2':[465,356],'gill2':[587,363],
 'wind1':[383,301],'wind2':[626,315],
 'crest':[220,344],'duct1':[231,329],'duct2':[303,326],
 'pilot1':[108,408],'pilot2':[338,407],'top1':[143,341],'top2':[366,335],
 'tab1':[109,393],'tab2':[337,392],'lamp1':[130,369],'lamp2':[355,365],
 'peak':[221,361],'waist':[221,422],'rim1':[134,408],'rim2':[316,407],
 'lobe1':[128,403],'lobe2':[298,404],'tip1':[128,458],'tip2':[299,462],
 'guard':[223,446],'wrap2':[409,444],'oil':[222,473],'port1':[182,463],'port2':[264,463]}),
 'F':('db63-000',105.*36/35.9,[.5,1.1,0.,14.,567.,453.],{
 'roof':[568,347],'wind1':[419,438],'wind2':[719,438],
 'foot1':[407,650],'foot2':[731,650],
 'crest':[571,478],'hood':[571,472],'edge1':[480,474],'edge2':[657,474],
 'duct1':[519,460],'duct2':[621,460],
 'pilot1':[409,543],'pilot2':[737,540],'top1':[408,470],'top2':[736,467],
 'tab1':[407,527],'tab2':[735,524],
 'in1':[433,499],'in2':[710,497],'out1':[380,499],'out2':[763,497],
 'lamp1':[408,502],'lamp2':[735,500],
 'peak':[572,493],'waist':[572,557],'rim1':[441,540],'rim2':[704,539],
 'shoulder1':[483,511],'shoulder2':[662,510],'guard':[571,574]}),
 'B':('db65-001',50.*36/35.6,[-28.,-2.,0.,7.5,544.,341.],{
 'front2':[636,499],'rear2':[842,473],'gill2':[707,393],'arch2':[631,385],
 'wind1':[445,334],'wind2':[717,341],'crest':[327,378],
 'duct1':[327,361],'duct2':[423,357],
 'pilot1':[181,452],'pilot2':[496,450],'top1':[209,374],'top2':[525,362],
 'tab1':[183,436],'tab2':[497,427],'lamp1':[199,407],'lamp2':[509,397],
 'peak':[338,396],'waist':[338,471],'rim1':[217,449],'rim2':[469,448],
 'lobe1':[209,448],'lobe2':[442,445],'tip1':[208,514],'tip2':[440,516],
 'guard':[308,494],'wrap2':[577,495],'oil':[334,530],'port1':[280,516],'port2':[392,518]}),
 'Q':('db65-035',50.*36/35.6,[-29.,19.,0.,4.9,675.,556.],{
 'front2':[951,475],'arch2':[953,276],'crest':[398,271],'hood':[445,254],
 'edge1':[321,232],'edge2':[589,280],'duct1':[407,190],'duct2':[573,220],
 'pilot1':[179,333],'pilot2':[697,482],'top1':[224,192],'top2':[755,291],
 'tab1':[177,305],'tab2':[701,442],'lamp1':[217,247],'lamp2':[731,367],
 'peak':[412,309],'waist':[408,420],'rim1':[238,338],'rim2':[646,442],
 'shoulder1':[274,305],'shoulder2':[565,381],
 'lobe1':[213,343],'lobe2':[592,449],'tip1':[211,451],'tip2':[589,572],
 'guard':[366,475],'wrap2':[846,532]}),
 'K':('db63-019',72.*36/35.9,[28.,-1.6,0.,4.35,423.,140.],{
 'front1':[172,400],'gill1':[46,173],'arch1':[161,158],
 'pilot1':[498,335],'top1':[422,77],'tab1':[487,281],'lamp1':[445,188],
 'in1':[539,171],'out1':[370,176],
 'crest':[969,109],'hood':[896,88],'edge1':[670,97],
 'duct1':[700,54],'duct2':[973,56],'peak':[977,159],
 'waist':[977,374],'rim1':[577,309],'shoulder1':[732,213],'guard':[984,437]}),
 'A':('db63-010',76.*36/35.9*6720/6557,[-7.,0.,0.,4.1,698.,104.],{
 'pilot2':[590,466],'top2':[603,178],'tab2':[589,402],'lamp2':[600,302],
 'in2':[492,280],'out2':[702,286],'rim2':[459,439],'shoulder2':[286,325],
 'duct2':[185,143],'edge2':[304,199]}),
 'D':('db63-016',76.*36/35.9*6720/6374,[.5,3.,0.,4.4,530.,101.],{
 'peak':[535,255],'waist':[535,506],'rim1':[26,430],'rim2':[1048,424],
 'shoulder1':[184,318],'shoulder2':[885,312],
 'crest':[532,191],'hood':[531,164],'edge1':[192,181],'edge2':[847,181],
 'duct1':[326,123],'duct2':[711,122],'guard':[538,581]})}
def X(name,p):
 key=name.rstrip('12')
 x,y,z=p[list(features).index(key)]
 return [x,y,-z if name.endswith('2') else z]
def pixels(x0,names,c):
 return project(xyz([X(k,x0)for k in names]),c)

def estimate():
 priors=np.array([k[0] for k in features.values()])
 dev=np.array([k[1] for k in features.values()])
 first=np.r_[priors.ravel(),*[q[2]+[q[1]]for q in measure.values()]]
 ptr={}
 for k,(file,mm,seed,targets)in measure.items():
  j=np.int32([list(features).index(n.rstrip('12'))for n in targets])
  sign=np.array([[1,1,-1 if n.endswith('2') else 1]for n in targets])
  weights=np.float64([{'roof':7.,'wind':5.,'front':5.,'rear':4.,'arch':6.,'foot':6.,'lamp':3.1,'gill':5.,'guard':3.5,'wrap':3.5,'tip':2.9,'shoulder':3.}.get(n.rstrip('12'),1.93)for n in targets])*(1.92 if k in ('K','A','D')else 1.55 if k=='Q' else 1.)
  ptr[k]=j,sign,np.float64(list(targets.values())),weights[:,None]
 def decode(v):
  stations=v[:priors.size].reshape(-1,3)
  views={}
  for j,(k,(file,src,_,targets))in enumerate(measure.items()):
   u=v[priors.size+j*7:priors.size+j*7+7]
   h=674 if k=='G' else 672 if k=='E'else 673 if k=='H' else 674 if k=='M' else 752 if k=='D'else 713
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
   parts.append([r/(1.98 if k in 'QAK'else .67),(a-seed[0])/7.,(b-seed[1])/4.,(item['mm']-src)/(31. if k in 'GEHM'else .81)])
  for a,b,error in [('hood','edge',[16,10,500]),('pilot','tab',[21,500,4]),('in','out',[46,4,500]),
    ('top','tab',[500,500,6]),('lamp','pilot',[500,500,6]),('lobe','tip',[50,500,3])]:
   parts.append((np.array(X(a,st))-X(b,st))/error)
  mid=(np.array(X('in',st))+X('out',st))*.5
  parts.append((mid-(np.array(X('top',st))+X('tab',st))*.5)/[6.,7.,3.])
  return np.concatenate(parts)
 opt=least_squares(delta,first,x_scale='jac',loss='soft_l1',f_scale=1.4,max_nfev=62)
 st,cam=decode(opt.x)
 for k,v in cam.items():
  err=np.linalg.norm(v.pop('deltas'),axis=-1)
  v['errors']=dict(zip(measure[k][3],err.round(3)))
 return st,cam
def solve():
 st,cam=estimate()
 for k in ['hma','hmb','hmd','hme','hmf','hmg','hmj']:
  data=json.loads((root/(k+'-lenses.json')).read_text())['10']
  lens=data['camera']
  cam[k]=dict(photo=data['ref'],refW=800,lens=lens,size=[800,round(lens[-1]*2)])
 # Crops are in the original reduced inspection frames. Keep all poses
 # locked, even where a variant has a different plate or amber lenses.
 details={"lights":["A",605,322,511],
  "pilot":["A",589,456,176],
  "catch":["A",586,361,254],
  "crown":["G",541,349,491],
  "bars":["D",623,368,569],
  "shoulders":["D",212,374,435],
  "crest":["D",533,184,270],
  "scoop":["D",527,116,477],
  "nose":["G",533,375,783],
  "cooler":["G",539,464,282],
  "wrap":["E",592,425,257],
  "rider":["E",639,425,152],
  "wheel":["E",444,441,426],
  "steel":["H",815,409,329],
  "mouth":["K",740,311,488],
  "light":["K",451,186,456],
  "pilotR":["K",488,322,189],
  "step":["K",439,444,394],
  "fender":["M",391,384,267],
  "duct":["Q",478,195,377],
  "detail":["Q",721,402,444],
  "inlet":["Q",538,423,465],
  "retainer":["Q",686,452,233],
  "blade":["Q",652,509,325],
  "sill":["H",472,383,286],
  "beam":["B",511,396,209],
  "word":["Q",680,234,198],
  "five":["H",457,444,130],
  "hub":["H",604,451,242],
  "gill":["M",583,359,220],
  "valance":["G",537,448,586]}
 return dict(stations=dict(zip(features,st.round(3).tolist())),views=cam,details=details)
def draw_model(path,dst,keys):
 data=json.loads((base/'docs/DB5Cameras.json').read_text())
 os.chdir(base/'cars')
 sys.path.insert(0,str(base/'cars/src'))
 from proof import draw,load
 os.environ['COACHWORK']=str(path)
 dst.mkdir(exist_ok=True,parents=True)
 model,res,pts=load(10,True)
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
 else:(base/'docs/DB5Cameras.json').write_text(json.dumps(solve(),indent=1)+'\n')
