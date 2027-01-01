"""Matched V8 Vantage body comparisons. Source photos are confined to the owner's review."""
import json,os,sys,subprocess
from pathlib import Path as P
def get(f):return json.loads(P(f).read_text())
tag='2027-01-01-0316-11'
base=P('dev/aston06')
raw=base/'control11';new=base/'d116'
C=get('docs/V540Cameras.json')
if '--renders' in sys.argv:
 # The public review is reproducible without any photograph.
 for glb,out in [('road/output/11.glb',raw),('road/revision06/11-master.glb',new)]:
  subprocess.run([sys.executable,'road/v540_view.py',glb,str(out),*C['views'],*C['details']],check=True,env=dict(os.environ,PX='1870'))
def frame(key,label):
 if key in C['details']:
  k,x,y,w=C['details'][key]
 else:
  k=key;cf=C['views'][k]
  sw,sh=cf['size'];x,y,w=cf.get('frame',[sw/2,sh/2,sw])
 cam=C['views'][k];w0=cam['refW']
 source=base/'source11'/cam['photo'];before=raw/(key+'.jpg');after=new/(key+'.jpg')
 for p in [before,after]:assert p.exists(),p
 if os.environ.get("OWNER_REVIEW")=="1":assert source.exists(),source
 return [str(before),str(after),100*w0/w,50-100*x/w,50-100*y/(.6*w),str(source),label]
def group(name,ls,small=True):return dict(heading=name,compact=small,items=[frame(k,label)for k,label in ls])
spec=[
 ["01    1977 V8 Vantage    /    Production trim",[["P","Bumpers and plate"],["R","Open lower ducts"]],False],
 ["02    Front assembly    /    Main and additional lamps",[["lamp","Recessed outer beam"],["extra","Driving light"],["ring","Main beam surround"],["light","Recess and outer ring"],["rib","Chrome shell"],["flute","Painted tunnel"]]],
 ["03    Below the bumper    /    Apertures and brightwork",[["apron","Opening without the plate"],["intake","Outer duct"],["corner","Combined lenses"],["rail","Bumper blade"],["guard","Rubber pad"],["return","Wing return"],["spat","Valance corner"],["blade","Auxiliary mounts"],["plate","Black plate and lettering"],["turn","Amber and clear lenses"]]],
 ["04    Upper panels    /    Bonnet, script and surround",[["blank","Painted centre"],["bonnet","Closed scoop"],["badge","Wings"],["seal","Cap joint"],["sweep","Bonnet perimeter"],["peak","Production car"],["edge","Chrome surround"],["repeat","Side repeater"]]],
 ["05    Side details    /    GKN casting and side outlet",[["hub","Cast alloy centre"],["wheel","Profile and dish"],["side","Outlet blade"],["sill","Lower strip"],["spoke","Different wheels fitted"],["track","Alloy wheel on manual"]]],
 ["06    Check views    /    Production and prototype",[["G","Red manual"],["S","Silver prototype"],["B","Blue production manual"],["A","Front quarter"],["Q","Elevated quarter"],["W","Opposite side"],["K","Low camera"],["T","Close view of the nose"],["D","Elevated front"],["C","Profile of the headlight"],["hma","Left profile"],["hmb","Right profile"]]],
 ["07    Air dam    /    Compare with plate removed in photos",[["block","Prototype grille"],["vent","Outer air duct"],["valance","Lower panel"],["bright","Bumper curvature"]]],
 ["08    Rear assembly    /    Bolt-on spoiler and tail lamps",[["L","Prototype from behind"],["F","1977 manual at close range"]],False],
 ["09    Tail details    /    Trim and exhaust outlets",[["pair","Integrated panel"],["socket","Pipe through rear apron"],["badge2","Wings on the lip"],["letter","Vantage script"],["stack","Reverse, indicator and stop"],["seam","Separate spoiler ends"],["cove","Recessed lock panel"],["chrome","Production guard"],["valance2","Under the blade"],["plate2","Plate and lights"]]],
 ["10    Final angles    /    Different spoilers and wheel finishes",[["H","Production car"],["U","Prototype from above"]]]]
galleries=[group(*r)for r in spec]
assert sorted(v[0]for _,rows,*_ in spec for v in rows)==sorted([*C['views'],*C['details']])
stat=get('docs/V540Study.json')
items=stat['changes']['master']
z=items['result']
chartrows=[['Part','Count','Before','Trial 1','Trial 3','Current','Improved']]
for k,name in [('beam','Main lights'),('drive','Driving pair'),('amber','Indicators'),('clear','Side lights'),
   ('gate','Grille rim'),('blade','Front blade'),('plate','Front plate'),('crest','Front wings'),
   ('tail','Rear frames'),('backup','Reverse'),('amberBack','Rear amber'),('ruby','Red lenses'),
   ('reflector','Reflectors'),('outlet','Exhaust tips'),('strip','Rear blade'),('wings','Boot wings'),('rearPlate','Rear plate'),('wind','Windscreen'),
   ('frontBody','Front parts'),('lamps','Front lighting'),('rear','Rear assembly'),('shared','Core parts'),('all','All outlines')]:
 group='parts' if k in z['parts'] else 'totals'
 item=z[group][k];first=stat['trials']['da11'][group][k];third=stat['trials']['dc11'][group][k]
 chartrows.append([name,str(item['n']),f"{item['before']:.2f}",f"{first['after']:.2f}",f"{third['after']:.2f}",f"{item['after']:.2f}",str(item['improved'])])
chart=dict(title='11    Outline checks    /    Mean distance in pixels',rows=chartrows,
 legend='The last five rows regroup existing traces. Front parts omit the badge and windscreen. Core parts omit both sets of wings, the windscreen and exhausts. Measurements use 1,070 px wide photographs with fixed cameras. Green shows a manual trace and orange the mesh. Improvements must exceed 0.01 px.')
def plot(key):
 output=[]
 for scratch,history in [('control11','controls'),('11-master','revised')]:
  p=base/scratch/('focus-'+key+'.png')
  if not p.is_file():p=P('dev/v540check/master',history,p.name)
  assert p.is_file(),p
  output.append(str(p))
 return output
rows=[[*plot('P'),'Production front    /    First blue manual','Plate and bumper guards fitted. The photographs of the red manual show the whole opening with those parts removed.'],
 [*plot('L'),'Rear    /    Automatic prototype','The rear comparison checks the lights, spoiler badge, bumper and lower fittings. The manual model has additional guards.']]
a=z['totals']['all'];m=z['totals']['lamps']
notes=[['BODY','Recessed main beams, separate driving lights, painted radiator blank and open ducts. GKN wheels, separate spoiler ends, combination lights, raised Vantage script and exhaust tips through the apron.'],
 ['CHECKS',f"The master improves on {a['improved']} of {a['n']} outline comparisons. Mean front lighting error falls from {m['before']:.2f} to {m['after']:.2f} pixels across {m['n']} traces. The five windscreen comparisons remain a control."],
 ['NEXT','Review the tail in profile, roof and glazing, mirror stems, cabin and engine bay. Some lamps and trim differ between individual cars. The silver automatic supplies exterior evidence only.']]
sheet=dict(id=tag,title='V8 Vantage    /    1977',date='01 JAN 2027',range='02:36 – 03:00',
 first='Checkpoint 05',last='Workshop 06',pairLabels=['05  /  Earlier','06  /  Revised'],
 galleries=galleries,chart=chart,rows=rows,notes=notes,
 credit='Étienne Dricot for Dylan Miles, Gooding 2019 and Collecting Cars. The grey model takes the blue production car’s bumper fittings and the red manual’s wheel design. No photograph is used as a texture.',
 footer='Studio views of the detailed GLBs. All 62 pairs retain the same camera and lighting between renders. Road, cabin and night trials are pending. Checkpoint 05 remains live.')
assert sum(len(g['items'])for g in galleries)==62
assert a['n']==161
P('dev/reports').mkdir(exist_ok=True,parents=True)
P('dev/reports',tag+'.json').write_text(json.dumps(sheet,indent=1)+'\n')
