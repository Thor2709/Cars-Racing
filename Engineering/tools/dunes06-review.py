"""Review Scheivlak, Masters and the coast, with aligned close-ups.
Original photographs appear in the private Drive edition only.
"""
from pathlib import Path as P
import json,sys,shutil
from PIL import Image
tag='2027-01-01-0746-17'
directory=P('dev/circuit06')
media=P('media/track/06/dunes')
photo={i['key']:i for i in json.loads(P('docs/CircuitLibrary06.json').read_text())['references']}
spec=json.loads(P('docs/Scheivlak06Cameras.json').read_text())
obs=json.loads(P('docs/Scheivlak06Survey.json').read_text())
def resolution(name):
 return (1320,880)
def path(name,id):
 return media/(name+'-'+id+'.jpg')
if '--capture' in sys.argv or '17' in sys.argv:
 media.mkdir(exist_ok=True,parents=True)
 for key,pose in spec.items():
  for stage in ['f','g']:
   f=directory/(stage+'06dunes')/(pose.replace('=','').replace('/','_')+'.jpg')
   if not f.exists():
    print('Pending',stage,key)
    continue
   assert Image.open(f).size==resolution(key)
   target=path(key,stage)
   if not target.exists() or f.stat().st_mtime_ns>target.stat().st_mtime_ns:
    shutil.copy2(f,target)
 if '--capture' in sys.argv:sys.exit()
def crop(pos,aspect):
 # [horizontal centre, vertical centre, width] normalised by the full width.
 # Work in floating point until the CSS viewport is composed at output resolution.
 x,y,w=pos
 a=min(w,1,aspect/.6)
 x=max(0,min(x-.5*a,1-a))
 y=max(0,min(y-.3*a,aspect-.6*a))
 return [100/a,-100*x/a,-100*y/(.6*a)]
def piece(name,k,title,area=(.5,.321,1),ref=None):
 images=[]
 w,h=resolution(name)
 for id in ['f','g']:
  output=path(name,id)
  assert output.exists(),output
  images.append(dict(camera=[str(output),*crop(area,h/w)]))
 r=photo[k]
 f=directory/r['file']
 if not f.exists():f=P('refs/zandvoort')/r['file']
 if ref is None:ref=area
 return [*images,*crop(ref,r['height']/r['width']),str(f),title]
def detail(name,ref,label,x,y,w):
 W,H=resolution(name)
 return piece(name,ref,label,(x/W,y/W,w/W))
def setof(name,items,compact=False):
 return dict(heading=name,items=items,compact=compact)
tests=json.loads(P('docs/Scheivlak06Checks.json').read_text())
fit=json.loads(P('docs/Scheivlak06Fit.json').read_text())
def air(title,x=657,y=433,w=1314):
 return piece('allsea','n276',title,(x/1314,y/1314,w/1314))
def outer(name,title):
 return piece(name,'n276',title,ref=(.778,.51,.341))
def lower(name,title):
 return piece(name,'n276',title,ref=(.459,.517,.294))
galleries=[
 setof('01    From the dunes to the sea    /    Fitted camera',[
   air('Circuit and North Sea'),
   air('Beach and hotel',345,197,689),
   air('Paddock and pit grandstand',689,327,587),
   air('Inland pools and golf course',286,541,431)]),
 setof('02    The same aerial    /    A closer look',[
   air('Scheivlak and the outside gravel',997,663,492),
   air('Masters with Turn 9 behind it',611,664,432),
   air('The spectator bank',697,718,336),
   air('Exit from the banking',696,406,319)],True),
 setof('03    Scheivlak    /    Inside and outside',[
   outer('reserve','Above the barriers'),
   outer('scdune','The sand on the inside slope'),
   outer('sclow','Approach at road height'),
   outer('scin','Turning point'),
   outer('scright','Inside kerb at the apex'),
   outer('sclook','Looking back')],True),
 setof('04    Toward Masters    /    Beyond the white line',[
   outer('scfinal','Exit kerb and paint'),
   outer('scouter','Outside of the curve'),
   lower('masterair','Two right turns and the ponds'),
   lower('pond','View back toward Scheivlak'),
   lower('scbridge','Along the exit kerb'),
   lower('scover','Grass at the transition')],True),
 setof('05    Masters    /    Paint, braking and grip',[
   piece('masterfront','e011','Road markings and tyre shadows'),
   piece('masterpaint','e011','Masters kerb',ref=(.683,.136,.317)),
   lower('masterpit','Across the gravel'),
   piece('masterback','e009','Spectator colours'),
   lower('masterexit','Gravel on the left')],True),
 setof('06    Lighting on the same ground    /    Daytime references',[
   outer('scgold','Sunset at Scheivlak'),
   lower('masterglow','Masters at night')])]
chart=dict(title='Ground checks    /    Local height errors in millimetres',rows=[
 ['Section','Earlier RMS','Held out','Game engine'],
 *[[label,f"{q['old']['rms_mm']:.2f}",f"{q['holdout']['rms_mm']:.2f}",f"{r['rms_runtime_mm']:.2f}"]for label,q,r in zip(['Approach','Inside','Exit','Outer lip','Masters'],fit['zones'],tests['ranges'])],
 ['Road trace','Samples','Median','Maximum'],
 *[[label,str(q[0]),f"{q[1]:.2f} px",f"{q[2]:.2f} px"]for label,q in [(n,obs['errors'][k])for n,k in [('Scheivlak','descending'),('Masters','masters')]]]],
 legend='The comparison uses AHN6 2026 ground points outside the white lines. Held-out tests reserve 3.5 m strips. The last column uses the fitted runtime model. The aerial road trace uses 1,314 pixels across.')
notes=[['CHECKS','Adjusted five shoulder profiles, 201 kerb width rows and 156 material cells. Updated the exit gravel, tyre marks, paint, inner bank, water, tree cover and visibility over the coast.'],
 ['OPEN','The circuit operator photograph shows quieter grounds. The game retains event crowds. Some trees, distant buildings and temporary signs differ. The colour and position of the ponds need more attention.'],
 ['SITE','The private site is on 05. In a separate test build I packed 17 cars, added two automatic transmissions and a new Wagons tab, revised the grid and passed 22 Rust tests. Work continues on calibration, controls and the full download. No new car geometry in this review.']]
sheet=dict(id=tag,title='Scheivlak to the sea',date='01 JAN 2027',range='06:35 – 07:00',
 first='Workshop 06 F',last='Workshop 06 G',pairLabels=['06 F  /  Earlier','06 G  /  Revised'],
 galleries=galleries,chart=chart,rows=[],notes=notes,
 credit='The first eight views use a single fitted camera. Later references guide surfaces and materials at other angles. The private copy includes photographs from the circuit operator.',
 footer='Development review. Every numbered release includes a complete Three.js ZIP in Drive.')
print(sum(len(g['items'])for g in galleries),'pairs')
P('dev/reports').mkdir(exist_ok=True,parents=True)
P('dev/reports',tag+'.json').write_text(json.dumps(sheet,indent=1)+'\n')
