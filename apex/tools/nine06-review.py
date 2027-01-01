"""Review Turn 9 and the bank at Slotemakerbocht, with aligned close-ups.
Original photographs appear in the private Drive edition only.
"""
from pathlib import Path as P
import json,sys,shutil
from PIL import Image
tag='2027-01-01-0716-17'
directory=P('dev/circuit06')
media=P('media/track/06/nine')
photo={i['key']:i for i in json.loads(P('docs/CircuitLibrary06.json').read_text())['references']}
spec=json.loads(P('docs/TurnNine06Cameras.json').read_text())
obs=json.loads(P('docs/TurnNine06Survey.json').read_text())
def resolution(name):
 return (1350,900)
def path(name,id):
 return media/(name+'-'+id+'.jpg')
if '--capture' in sys.argv or '17' in sys.argv:
 media.mkdir(exist_ok=True,parents=True)
 for key,pose in spec.items():
  for stage in ['e','f']:
   f=directory/(stage+'06coast')/(pose.replace('=','').replace('/','_')+'.jpg')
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
 for id in ['e','f']:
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
tests=json.loads(P('docs/TurnNine06Checks.json').read_text())
fit=json.loads(P('docs/TurnNine06Fit.json').read_text())
def above(title,x=390,y=219.5,w=730,name='t9drone'):
 # The 439 px tall aerial fits the middle of the 520 px working frame.
 return piece(name,'e013',title,(x/780,(y+40.5)/780,w/780),(x/780,y/780,w/780))
def fence(title,x=390,y=260,w=780):
 return piece('t9slope','e012',title,(x/780,y/780,w/780))
galleries=[
 setof('01    Turn 9    /    Same aerial camera',[
   above('From the west   ·   road and inside rail'),
   above('Paved access taper',597,329,356),
   above('Apex paint and the sandy path',487,260,227),
   above('New gravel boundary',239,345,312)]),
 setof('02    Above the turning point    /    Surface and surroundings',[
   above('Dune and dry stems',296,174,374),
   above('End of the service lane',147,188,223),
   above('Outside kerb and dry margin',667,192,211),
   above('Exit line and tyre marks',123,179,244)],True),
 setof('03    View over the fence    /    Second fitted camera',[
   fence('Track width and bank'),
   fence('Apron seen end-on',637,301,270),
   fence('Inner kerb and cabinet',305,290,302),
   piece('t9wide','e012','A wider angle, above the fence')]),
 setof('04    Through the corner    /    From the road',[
   piece('t9in','e013','Outside on approach'),
   piece('t9edge','e012','Turn-in'),
   piece('t9paint','e013','Kerb spacing and end paint',ref=(.616,.355,.292)),
   piece('t9exit','e013','Across the exit'),
   piece('t9left','e012','Outer gravel side'),
   piece('t9under','e013','Transverse paint')],True),
 setof('05    Behind the rail    /    Access, scrub and gravel',[
   piece('t9verge','e012','Looking back along the wall'),
   piece('t9ridge','e013','Looking over the dune'),
   piece('t9branch','e013','Across the access road'),
   piece('t9back','e013','Back toward the inside rail')],True),
 setof('06    Slotemaker    /    Another check at the club',[
   piece('slotroof','e008','The terrace above the darker bank'),
   piece('slotroof','e008','Canopy and bank',(.245,.149,.463)),
   piece('booth','e008','Marshal position',ref=(.504,.254,.336)),
   piece('slottest','e008','Slope and clubhouse from the road')]),
 setof('07    Dawn    /    Compare the same sun angle in both builds',[
   above('Early light   ·   daytime reference',name='t9sun')])]
chart=dict(title='Survey check    /    Height error at the kerb in millimetres',rows=[
 ['Ground samples','Earlier RMS','Held out','Game engine'],
 *[[label,f"{q['old']['rms_mm']:.2f}",f"{q['holdout']['rms_mm']:.2f}",f"{r['rms_runtime_mm']:.2f}"]for label,q,r in zip(['Approach, 6,105','Inside, 696','Exit, 1,310'],fit['zones'],tests['ranges'])],
 ['Road edges','Samples','Median','Maximum'],
 *[[label,str(q[0]),f"{q[1]:.2f} px",f"{q[2]:.2f} px"]for label,q in [(name+' '+side,obs[k]['errors'][side])for k,name in [('e013','Air'),('e012','Bank')]for side in ['outer','inner']]]],
 legend='Heights use AHN6 2026 ground points. The middle test leaves out 3.5 m strips during the local shoulder fit. The last column uses the development WebAssembly interface with all local data fitted. Camera readings use a 780 px working width.')
notes=[['CHECKS','Traced the road and guardrail against two photographs. Adjusted 29 kerb width rows and 578 surface material cells. Verified 1,561 rendered kerb points and 277 sunlight groups. Added 14,238 grass clumps across both bends.'],
 ['OPEN','The reference shows a quieter day. The game keeps racing crowds and a different paint scheme. The skyline, grass colour and the exact shapes of tyre marks and paths still differ.'],
 ['GAME','The new launcher requests all the files together. The initial test held the last one. Further testing of the packaged lighting and disconnected play is in progress. The site remains at 05 until a tested checkpoint is published. No car meshes changed in this review.']]
sheet=dict(id=tag,title='Turn 9 from two angles',date='01 JAN 2027',range='06:10 – 06:35',
 first='Workshop 06 E',last='Workshop 06 F',pairLabels=['06 E  /  Earlier','06 F  /  Revised'],
 galleries=galleries,chart=chart,rows=[[str(media/'startup05.png'),str(media/'startup06.png'),'Full download before the garage','05 counted the early scene files. The new screen counts every asset, including race and detailed models. The test held the last 4K file to check the gate.']],notes=notes,
 credit='The first aerial and fence views use fitted cameras. Close-ups use the same crop in both builds. Additional angles are for inspection. Centre photographs in the private copy come from the circuit operator.',
 footer='Development review. Every numbered release includes a complete Three.js ZIP in Drive.')
print(sum(len(g['items'])for g in galleries),'pairs')
P('dev/reports').mkdir(exist_ok=True,parents=True)
P('dev/reports',tag+'.json').write_text(json.dumps(sheet,indent=1)+'\n')
