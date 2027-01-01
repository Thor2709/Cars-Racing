"""Matched DB5 front comparisons. Source photos are confined to the owner's review."""
import json,os,sys,subprocess
from pathlib import Path as P
def get(f):return json.loads(P(f).read_text())
tag='2027-01-01-0246-10'
base=P('dev/aston06')
raw=base/'control10';new=base/'d106'
C=get('docs/DB5Cameras.json')
if '--renders' in sys.argv:
 # The public review is reproducible without any photograph.
 for glb,out in [('road/output/10.glb',raw),('road/revision06/10-master.glb',new)]:
  subprocess.run([sys.executable,'road/db5_view.py',glb,str(out),*C['views'],*C['details']],check=True,env=dict(os.environ,PX='1870'))
def frame(key,label):
 if key in C['details']:
  k,x,y,w=C['details'][key]
 else:
  k=key;cf=C['views'][k]
  sw,sh=cf['size'];x,y,w=cf.get('frame',[sw/2,sh/2,sw])
 cam=C['views'][k];w0=cam['refW']
 source=base/'source10'/cam['photo'];before=raw/(key+'.jpg');after=new/(key+'.jpg')
 for p in [before,after]:assert p.exists(),p
 if os.environ.get("OWNER_REVIEW")=="1":assert source.exists(),source
 return [str(before),str(after),100*w0/w,50-100*x/w,50-100*y/(.6*w),str(source),label]
def group(name,ls,small=True):return dict(heading=name,compact=small,items=[frame(k,label)for k,label in ls])
spec=[["01    Silver Birch    /    Standard coupé with overriders",[["G","Low front"],["E","Front quarter"]],False],
 ["02    Assembly    /    Perspex, sealed beam and position light",[["lights","Sloping fairing"],["pilot","Clear position lamp"],["catch","Bottom clip"],["light","Opposite beam"],["pilotR","Chrome cup and rubber seal"],["beam","Second car with amber lens"]]],
 ["03    Grille    /    Aperture and brightwork",[["D","Unobstructed grille on the early car"],["crown","Crown on the silver coupé"],["bars","Eleven blades"],["shoulders","Double curve at shoulder"]]],
 ["04    Lower panels    /    Chrome blade and air ducts",[["valance","Lower front"],["cooler","Oil cooler"],["rider","Overrider"],["wrap","Blade return"],["steel","Brightwork in profile"],["step","Raised bumper corner"]]],
 ["05    High view    /    Bonnet and badges",[["Q","Elevated quarter"],["duct","Bonnet intake"],["crest","David Brown wings"],["scoop","Rolled opening"],["word","Coachbuilder script"],["inlet","Gate returns"]]],
 ["06    Side details    /    Spokes, spear and sill plate",[["wheel","Near wheel"],["hub","Three-eared spinner"],["sill","Wing outlet and plate"],["five","DB5 sill badge"],["gill","Opposite chrome spear"],["fender","Arch and wing"]]],
 ["07    Body lines    /    Silver coupé and restoration",[["H","Right quarter"],["M","Left quarter"],["K","Wheel to grille"],["A","Front wing on the early coupe"]]],
 ["08    Detail checks    /    Different trim on individual cars",[["detail","Turned lamp ring"],["retainer","Clip and pilot lamp"],["blade","Overrider and return"],["mouth","Rim and vertical supports"],["nose","Complete gate and lamps"],["F","Early silver front"]]],
 ["09    Around the car    /    Existing registered views",[["B","Green front quarter"],["hmf","Green front"],["hme","Silver quarter"],["hma","Left profile"],["hmb","Right profile"],["hmd","Rear quarter"],["hmg","Green tail"],["hmj","Silver tail"]]]]
galleries=[group(*r)for r in spec]
stat=get('docs/DB5Study.json')
items=stat['changes']['master']
z=items['result']
chartrows=[['Part','Count','Before','Trial','Current','Improved']]
for k,name in [('cover','Fairings'),('beam','Sealed beams'),('pilot','Side lamps'),('gate','Grille rim'),('blade','Bumper blade'),('oil','Cooler'),('crest','Bonnet badge'),('wind','Windscreen')]:
 item=z['parts'][k];draft=stat['trials']['da10']['parts'][k]
 chartrows.append([name,str(item['n']),f"{item['before']:.2f}",f"{draft['after']:.2f}",f"{item['after']:.2f}",str(item['improved'])])
for k,name in [('withoutBadges','Front, no badge'),('lamps','Lights together'),('all','All outlines')]:
 item=z['totals'][k];draft=stat['trials']['da10']['totals'][k]
 chartrows.append([name,str(item['n']),f"{item['before']:.2f}",f"{draft['after']:.2f}",f"{item['after']:.2f}",str(item['improved'])])
chart=dict(title='10    Projected outlines    /    Mean edge distance in pixels',rows=chartrows,legend='The last three lines regroup the same observations. Each comparison uses fixed cameras and manual traces at 1,070 pixels across. Green shows the reference. Orange shows the mesh. The gap check uses the assembled lens layers in 3D.')
def plot(key):
 output=[]
 for scratch,history in [('control10','controls'),('10-master','revised')]:
  p=base/scratch/('focus-'+key+'.png')
  if not p.is_file():p=P('dev/db5check/master',history,p.name)
  assert p.is_file(),p
  output.append(str(p))
 return output
rows=[[*plot('G'),'Silver    /    Low front','Separate checks for outer cover and sealed beam. The clear pilot lamps, exposed lower intake and chrome overriders follow the silver car.'],
 [*plot('Q'),'Green    /    Elevated quarter','Use the green car for the shape of shared panels. Its extra position lights, amber lenses, registration and paint differ.']]
a=z['totals']['all']
gap=stat['mesh']['master']['clearance']['lamps'][0]['clearanceMM']
notes=[['BODY','Reformed wings, cut lamp housings, eleven grille blades, seven supports, a rolled chrome bumper, bonnet intake, coachbuilder script and side outlets with a bright spear.'],
 ['CHECKS',f"The master improves on {a['improved']} of {a['n']} outlines. Minimum gap along the car between the clear cover and inner lamp glass is {gap:.1f} mm in this mesh. The photographs cannot confirm the physical gap."],
 ['NEXT','Refine the glazing, wing highlights, mirrors, cabin, tail and engine compartment. This is a front body revision. Different owners have fitted different mirrors, bumpers and lights.']]
sheet=dict(id=tag,title='Aston Martin DB5    /    Front body',date='01 JAN 2027',range='02:09 – 02:31',
 first='Checkpoint 05',last='Workshop 06',pairLabels=['05  /  Earlier','06  /  Revised'],
 galleries=galleries,chart=chart,rows=rows,notes=notes,
 credit='Gooding, Pebble Beach 2021 and Collecting Cars. The silver 1965 coupé sets the front trim. Two converted cars guide common exterior shapes. Twin mirrors follow the press arrangement. No photograph is used as a texture.',
 footer='Studio comparisons of the detailed models. Both use 4K artwork. Each camera remains fixed across the two renders. Checkpoint 05 remains online while the workshop revision is under test.')
assert sum(len(g['items'])for g in galleries)==48
assert a['n']==66
P('dev/reports').mkdir(exist_ok=True,parents=True)
P('dev/reports',tag+'.json').write_text(json.dumps(sheet,indent=1)+'\n')
