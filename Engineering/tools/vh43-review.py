"""Matched V8 Vantage body comparisons. Source photos are confined to the owner's review."""
import json,os,sys,subprocess
from pathlib import Path as P
def get(f):return json.loads(P(f).read_text())
tag='2027-01-01-0346-12'
base=P('dev/aston06')
raw=base/'control12';new=base/'d126'
C=get('docs/VH43Cameras.json')
if '--renders' in sys.argv:
 # The public review is reproducible without any photograph.
 for glb,out in [('road/output/12.glb',raw),('road/revision06/12-master.glb',new)]:
  subprocess.run([sys.executable,'road/vh43_view.py',glb,str(out),*C['views'],*C['details']],check=True,env=dict(os.environ,PX='1870'))
def frame(key,label):
 if key in C['details']:
  k,x,y,w=C['details'][key]
 else:
  k=key;cf=C['views'][k]
  sw,sh=cf['size'];x,y,w=cf.get('frame',[sw/2,sh/2,sw])
 cam=C['views'][k];w0=cam['refW']
 source=base/'source12'/cam['photo'];before=raw/(key+'.jpg');after=new/(key+'.jpg')
 for p in [before,after]:assert p.exists(),p
 if os.environ.get("OWNER_REVIEW")=="1":assert source.exists(),source
 return [str(before),str(after),100*w0/w,50-100*x/w,50-100*y/(.6*w),str(source),label]
def group(name,ls,small=True):return dict(heading=name,compact=small,items=[frame(k,label)for k,label in ls])
spec=[
 ["01    V8 Vantage    /    2005 manual",[["G","Low viewpoint"],["P","Front three-quarter"]],False],
 ["02    Headlights    /    Twin projectors and washer cover",[["lamp","Whole unit"],["chrome","Barrels and the lens rims"],["washer","Washer cut-out"],["cells","Return of the bright strip"],["lamp2","Opposite side"],["dip","Placement of inner beam"],["sideL","Wing and lamp profile"],["sideR","Washer angle"],["returnF","From the wing"],["returnB","Outer contour"],["glint","UK car with lights on"],["upright","Projector centres"]]],
 ["03    Nose    /    Slats, chin and plate height",[["intake","Eight grille bars"],["fins","Mounts and corner"],["low","Diamond wire"],["tow","Towing eye"],["arch","Continuity of cuts"],["chin","Bottom lip"],["wings","Bonnet badge"],["grille","UK plate fitted"]]],
 ["04    Front surfaces    /    Two angles and both sides",[["K","Detail of nose"],["H","Higher viewpoint"],["A","Below the belt line"],["B","Opposite quarter"],["Q","Higher than the wing"],["vtf","UK manual"]]],
 ["05    Body    /    Wing slot, mirrors and wheels",[["vent","Bonnet outlet"],["valley","Ridge toward the nose"],["rake","Cowl"],["gill","Side vent"],["spine","Blade and repeater"],["mirror","Housing and stalk"],["rim","Different wheel option"],["wheel","Silver wheels on UK car"],["filler","Fuel door on the left"],["handle","Flush door handle"]]],
 ["06    Silhouette    /    Review cameras",[["S","Right profile"],["T","Left profile"],["vta","UK car left"],["vtb","UK car right"],["vtc","Quarter"],["vtd","Rear quarter"],["vte","From driver side"],["vti","Low view"]]],
 ["07    Rear    /    Second set of cameras",[["R","Rear elevation"],["N","Close view of rear wing"]],False],
 ["08    Lamps    /    Contours, optics and raised lettering",[["band","Wrap to the side"],["glass","Reversing lens"],["upturn","Outer frames"],["wingJoint","Corner into the wing"],["blade","Painted strip"],["retrace","Paired rows"],["tag","Raised Vantage lettering"],["badge","Wings"],["third","High brake light"],["deck","Top lip"],["back","Panel gaps"],["prism","Reflector and sensor"]]],
 ["09    Rear apron    /    Exhaust and screen",[["outlet","Tube and polished end"],["sonar","Sensor supports"],["tailpipe","Return inside bumper"],["lower","Lower screen"],["pipeL","Side and edge"],["plate","Plate and open recess"]]],
 ["10    Final views    /    Australian and UK cars",[["C","Below the rear glass"],["W","Full rear"],["D","Left rear angle"],["L","Right rear angle"],["vtg","UK car"],["vth","Three-quarter"]]]]
galleries=[group(*r)for r in spec]
assert sorted(v[0]for _,rows,*_ in spec for v in rows)==sorted([*C['views'],*C['details']])
stat=get('docs/VH43Study.json')
items=stat['changes']['master']
z=items['result']
chartrows=[['Part','Count','Before','Trial 1','Trial 3','Current','Improved']]
for k,name in [('clear','Headlight rims'),('beam','Dipped beam'),('drive','High beam'),
  ('gate','Grille rim'),('lower','Chin aperture'),('crest','Front wings'),
  ('tail','Rear lamps'),('backup','Reverse'),('third','High stop lamp'),
  ('reflector','Reflectors'),('outlet','Exhaust recess'),('wings','Rear wings'),
  ('slot','Plate recess'),('val','Valance'),('wind','Windscreen'),
  ('lamps','Front lights'),('front','Front assembly'),('rearLamps','Rear lighting'),
  ('rear','Rear assembly'),('close','Tight shots'),('wide','Wider shots'),('all','All outlines')]:
 group='parts' if k in z['parts'] else 'totals'
 item=z[group][k];first=stat['trials']['da12'][group][k];third=stat['trials']['dc12'][group][k]
 chartrows.append([name,str(item['n']),f"{item['before']:.2f}",f"{first['after']:.2f}",f"{third['after']:.2f}",f"{item['after']:.2f}",str(item['improved'])])
chart=dict(title='11    Outline checks    /    Mean distance in pixels',rows=chartrows,
 legend='The final seven rows regroup existing traces. Tight shots cover one nose and two rear views. Beside the camera framing, different wheel and plate options on the Australian car explain some differences. Measurements use 1,070 px wide photographs with fixed cameras. Green shows a manual trace and orange the mesh. Improvements must exceed 0.01 px.')
def plot(key):
 output=[]
 for scratch,history in [('control12','controls'),('12-master','revised')]:
  p=base/scratch/('focus-'+key+'.png')
  if not p.is_file():p=P('dev/vh43check/master',history,p.name)
  assert p.is_file(),p
  output.append(str(p))
 return output
rows=[[*plot('K'),'Front    /    Fitted reference','Grille, lower opening, clear lamp housing and both projectors. The lens masks show projected geometry independent of occlusion.'],
 [*plot('N'),'Right rear    /    Combination lamp','The light unit, brake strip, badge, reverse lens, reflector, plate opening and exhaust rim are checked separately.']]
a=z['totals']['all'];m=z['totals']['lamps']
notes=[['BODY','Twin dark projectors, seven stepped prisms, washer caps, eight grille bars, diamond mesh and bonnet vents. The rear has red bands, clear reversing optics, raised script, a parking sensor screen and exhaust returns.'],
 ['CHECKS',f"The master improves on {a['improved']} of {a['n']} outline comparisons. Mean front lighting error falls from {m['before']:.2f} to {m['after']:.2f} pixels across {m['n']} traces. The windscreen is a control."],
 ['NEXT','The washer cover, far headlight and side shoulders still need inspection under track lighting. Check quarter glass, cabin, wheels, underbody and engine bay. This model uses the original 4.3 manual and a UK plate.']]
sheet=dict(id=tag,title='V8 Vantage    /    2005',date='01 JAN 2027',range='03:02 – 03:26',
 first='Checkpoint 05',last='Workshop 06',pairLabels=['05  /  Earlier','06  /  Revised'],
 galleries=galleries,chart=chart,rows=rows,notes=notes,
 credit='Photographs via Collecting Cars. Australian and UK manual variants with different wheels, plates and trim. No reference photograph is used as a texture.',
 footer='Studio views of both detailed GLBs. All 72 pairs retain the same lighting and camera. Road and night trials are pending. Checkpoint 05 remains live.')
assert sum(len(g['items'])for g in galleries)==72
assert a['n']==124
P('dev/reports').mkdir(exist_ok=True,parents=True)
P('dev/reports',tag+'.json').write_text(json.dumps(sheet,indent=1)+'\n')
