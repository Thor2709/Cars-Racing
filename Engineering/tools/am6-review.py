"""Matched current production Vantage body comparisons. Source photos are confined to the owner's review."""
import json,os,sys,subprocess
from pathlib import Path as P
def get(f):return json.loads(P(f).read_text())
tag='2027-01-01-0416-13'
base=P('dev/aston06')
raw=base/'control13';new=base/'d136'
C=get('docs/AM6Cameras.json')
if '--renders' in sys.argv:
 # The public review is reproducible without any photograph.
 for glb,out in [('road/output/13.glb',raw),('road/revision06/13-master.glb',new)]:
  subprocess.run([sys.executable,'road/am6_view.py',glb,str(out),*C['views'],*C['details']],check=True,env=dict(os.environ,PX='1870'))
def frame(key,label):
 if key in C['details']:
  k,x,y,w=C['details'][key]
 else:
  k=key;cf=C['views'][k]
  sw,sh=cf['size'];x,y,w=cf.get('frame',[sw/2,sh/2,sw])
 cam=C['views'][k];w0=cam['refW']
 source=base/'source13'/cam['photo'];before=raw/(key+'.jpg');after=new/(key+'.jpg')
 for p in [before,after]:assert p.exists(),p
 if os.environ.get("OWNER_REVIEW")=="1":assert source.exists(),source
 return [str(before),str(after),100*w0/w,50-100*x/w,50-100*y/(.6*w),str(source),label]
def group(name,ls,small=True):return dict(heading=name,compact=small,items=[frame(k,label)for k,label in ls])
spec=[
 ["01    Vantage    /    4.0 twin turbo",[["G","Front, higher camera"],["A","Front three-quarter"]],False],
 ["02    Front lights    /    Clear cover, three cells, two projectors",[["lamp","Complete lamp"],["rail","Daytime strip"],["dip","Projector modules"],["chute","Upper optics"],["arc","Prismatic edge"],["opposite","Far wing"],["outer","Clear cover outline"],["driver","Near side lamp"],["wipers","Seen across the bonnet"],["chips","Cell spacing"],["profile","Outer tip and shut line"],["on","Bramley UK"]]],
 ["03    Cooling    /    Five bars and corner inlets",[["intake","Radiator and lower cover"],["fins","Stays and rolled edges"],["sensor","Inner proximity sensor"],["bar","Grille depth"],["cap","Wing sensor"],["chin","Radar and splitter"],["slot","Intake vanes"],["lip","Blade and intake radius"],["wings","Crest on bonnet"],["grille","Mouth and front panel"]]],
 ["04    Bonnet    /    Cover and wing relief",[["K","Tighter face view"],["L","From above"],["B","Long lens from the other side"],["H","Lower camera"],["P","Low quarter"],["Q","Higher quarter"],["U","Wing profile"],["vtf","Bramley head-on"]]],
 ["05    Sides    /    Air outlets and forged wheels",[["vent","Bonnet air outlet"],["ridge","Bonnet ridge"],["cowl","Base of windscreen"],["gill","Side strake"],["blade","Outlet and wing"],["mirror","Mirror and foot"],["rim","Two-tone wheel"],["wheel","Rear rim"],["filler","Fuel door"],["handle","Door handle"]]],
 ["06    Silhouette    /    Second set of cameras",[["S","Profile, one side"],["T","Profile, opposite side"],["M","Front with wheel"],["V","Rear three-quarter"],["vta","Bramley profile"],["vtb","Opposite flank"],["vtc","Bramley near wing"],["vte","Looking across nose"],["vti","Ion Blue press car"],["vtk","Yellow press car"]]],
 ["07    Rear    /    Curved lamp rail and diffuser",[["R","Raised camera"],["C","Rear three-quarter"]],False],
 ["08    Tail    /    Guide strip and lettering",[["strip","Lens split"],["glass","Tip and quarter panel"],["kick","Inner sweep"],["edge","Outer end"],["smoke","Opposite side"],["badge","Enamel inlay"],["letter","Raised letters"],["third","Centre stop strip"],["deck","Glass to lip"],["track","Signature curve"],["tag","Plate frame"],["prism","Reflector"]]],
 ["09    Apron    /    Screened outlets and tailpipes",[["outlet","Outer exhaust"],["mesh","Mesh beneath crest of bumper"],["park","Sensor on black arch"],["tailpipe","Left pair"],["aero","Diffuser"],["black","Right outlet"]]],
 ["10    Rear and checks    /    Tight, wide and high angles",[["N","Lettering and wing detail"],["J","Rear vent and reflector"],["W","Rear, lower camera"],["D","Opposite corner"],["vtd","Bramley rear"],["vtg","UK rear elevation"],["vth","UK front quarter"],["vtj","UK upper rear"]]]]
galleries=[group(*r)for r in spec]
assert sorted(v[0]for _,rows,*_ in spec for v in rows)==sorted([*C['views'],*C['details']])
stat=get('docs/AM6Study.json')
items=stat['changes']['master']
z=items['result']
chartrows=[['Part','Count','Before','Trial 1','Trial 3','Current','Improved']]
for k,name in [('clear','Headlight rims'),('beam','Inner optics'),('drive','Outer optics'),
  ('gate','Grille rim'),('duct','Air inlets'),('crest','Front wings'),
  ('tail','Rear lamps'),('name','Raised name'),('reflector','Reflectors'),
  ('inner','Inner tailpipes'),('outer','Outer tailpipes'),('wings','Rear wings'),
  ('slot','Plate recess'),('rearVent','Corner outlets'),('wind','Windscreen'),
  ('lamps','Front lights'),('front','Front assembly'),('rearLamps','Rear lighting'),
  ('rear','Rear assembly'),('close','Tight shots'),('wide','Wider shots'),('all','All outlines')]:
 group='parts' if k in z['parts'] else 'totals'
 item=z[group][k];first=stat['trials']['da13'][group][k];third=stat['trials']['dc13'][group][k]
 chartrows.append([name,str(item['n']),f"{item['before']:.2f}",f"{first['after']:.2f}",f"{third['after']:.2f}",f"{item['after']:.2f}",str(item['improved'])])
chart=dict(title='11    Outline checks    /    Mean distance in pixels',rows=chartrows,
 legend='The last seven rows regroup existing traces. The cropped photos K, L, N and J show the nose, lights, badge and exhausts. Plate, finish and equipment vary across the photographs. All numerical checks use fixed cameras on 1,070 px wide frames. Green shows the manual trace, orange the exported surface. A gain must exceed 0.01 px.')
def plot(key):
 output=[]
 for scratch,history in [('control13','controls'),('13-master','revised')]:
  p=base/scratch/('focus-'+key+'.png')
  if not p.is_file():p=P('dev/am6check/master',history,p.name)
  assert p.is_file(),p
  output.append(str(p))
 return output
rows=[[*plot('K'),'Front   /   Light modules and cooling','Covers, inner and outer projectors, corner inlets, badge and grille. The traces include hidden parts of the projected geometry.'],
 [*plot('R'),'Rear   /   Clusters and four tailpipes','Inner and outer outlets, reflectors, lettering, badge, plate surround, lamp recesses and air exits.']]
a=z['totals']['all'];m=z['totals']['lamps']
notes=[['BODY','New lamp covers, triple cells, two projectors, corner vanes, grille, radar and carbon lip. Changes to the glass, wheels, side blade, rear light rail, cut lettering, diffuser and tailpipes.'],
 ['CHECKS',f"The master improves on {a['improved']} of {a['n']} contours. Mean front lighting error falls from {m['before']:.2f} to {m['after']:.2f} pixels across {m['n']} traces. Take the narrow rear details as approximate."],
 ['NEXT','Check upper reflections, tail trim, wheel arches, cabin, engine bay and the side strake in motion. Inspect the far-side lamps, exhaust shape and dark trim under changing lighting.']]
sheet=dict(id=tag,title='Vantage    /    Current V8',date='01 JAN 2027',range='03:28 – 03:51',
 first='Checkpoint 05',last='Workshop 06',pairLabels=['05  /  Earlier','06  /  Revised'],
 galleries=galleries,chart=chart,rows=rows,notes=notes,
 credit='Collecting Cars Dubai, Bramley UK and Aston Martin press photos. Equipment, colours, wheel options, registration and camera height vary. No photograph is used as a model texture.',
 footer='The two studio renders use identical lighting and cameras for each of the 80 comparisons. Circuit and night trials are pending. Checkpoint 05 remains live.')
assert sum(len(g['items'])for g in galleries)==80
assert a['n']==134
P('dev/reports').mkdir(exist_ok=True,parents=True)
P('dev/reports',tag+'.json').write_text(json.dumps(sheet,indent=1)+'\n')
