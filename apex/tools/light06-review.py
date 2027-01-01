"""Compare workshop lighting on all 14 turns, with aligned close-ups.
Original photographs appear in the private Drive edition only.
"""
from pathlib import Path as P
import json,sys,shutil
from PIL import Image
tag='2027-01-01-0516-17'
directory=P('dev/circuit06')
media=P('media/track/06/light')
photo={i['key']:i for i in json.loads(P('docs/CircuitLibrary06.json').read_text())['references']}
spec=json.loads(P('docs/Skylight06Cameras.json').read_text())
obs=json.loads(P('docs/Skylight06B.json').read_text())
def around(name):
 return name[0]=='t' and name[1:].isdigit()
def resolution(name):
 return (1210,745) if around(name) else (1740,1158)
def path(name,id):
 return media/(name+'-'+id+'.jpg')
if '--capture' in sys.argv or '17' in sys.argv:
 media.mkdir(exist_ok=True,parents=True)
 for key,pose in spec.items():
  for stage in ['a','b']:
   f=directory/(stage+'06'+('all' if around(key) else ''))/(pose.replace('=','').replace('/','_')+'.jpg')
   if stage=='b' and key in ('t11','t12'):
    f=directory/'b06'/f.name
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
 for id in ['a','b']:
  output=path(name,id)
  assert output.exists(),output
  images.append(dict(camera=[str(output),*crop(area,h/w)]))
 r=photo[k]
 f=directory/r['file']
 if not f.exists():f=P('refs/zandvoort')/r['file']
 if ref is None:ref=area
 return [*images,*crop(ref,r['height']/r['width']),str(f),title]
def corner(label,x,y,w):
 return piece('tarzan','e003',label,(x/1740,y/1740,w/1740))
def setof(name,items,compact=False):
 return dict(heading=name,items=items,compact=compact)
meter=json.loads(P('docs/Skylight06Readings.json').read_text())
vis=meter['observation_wheel'];seams=meter['western_sky']
def delta(k):
 return str(vis[k]['difference'])
def light(name):
 return [f'{100*v:.1f}%' for v in obs['groups']['Crowd · '+name][2:]]
def join(name):
 return [str(seams[name][k])for k in ['previous','revised']]
def bend(j,i,t):
 return piece(f't{j:02d}',f'e{i:03d}',f'T{j:02d}   ·   {t}',(.5,.31,1),(.5,.338,1))
galleries=[
 setof('01    Reverse straight    /    Distant detail and shade',[
   piece('tarzan','e003','Tarzanbocht   ·   reverse view',(.5,.317,1)),
   corner('The wheel against the sky',1172,184,464),
   corner('Warm and shaded parts of the main stand',1498,263,527)]),
 setof('02    Pit terraces    /    Where the light reaches',[
   corner('People in the gallery',354,298,419),
   corner('Service terrace',128,462,327),
   corner('Side of the pit building',540,307,395),
   corner('Barrier panels and approach',1148,692,428)],True),
 setof('03    Grandstand    /    Direct and indirect light',[
   piece('seat','n013','Crowd   ·   under the canopy',(.5,.311,1),(.5,.33,1)),
   piece('roof','e115','Rear beams and blue seating',(.5,.319,1),(.5,.318,1)),
   piece('wheel','n002','Observation wheel   ·   event photograph',(.5,.33,1),(.671,.19,.66))]),
 setof('04    Main straight    /    Road and barriers',[
   piece('gantry','n275','Bridge and brake marks',(.5,.34,1),(.5,.38,1)),
   piece('line','n050','View from the start stripe',(.5,.345,1),(.632,.248,.666)),
   piece('first','n003','Entry to turn one   ·   reverse photo',(.5,.341,1),(.539,.402,.895))]),
 setof('05    The first four turns    /    Driver height',[
   bend(1,2,'Tarzanbocht'),bend(2,4,'Gerlachbocht'),
   bend(3,6,'Hugenholtzbocht'),bend(4,7,'Hunserug')]),
 setof('06    Coast and dunes    /    Climbing to Scheivlak',[
   bend(5,8,'Slotemakerbocht'),bend(6,9,'Approach to Scheivlak'),
   bend(7,10,'Scheivlak'),bend(8,11,'Mastersbocht   ·   tree line only')]),
 setof('07    East side    /    Gravel, seating and the Arena',[
   bend(9,12,'Turn 9'),bend(10,14,'Turn 10'),
   bend(11,16,'Hans Ernst entry'),bend(12,17,'Hans Ernst exit')]),
 setof('08    Return    /    Kerbs and verge in the banking',[
   bend(13,19,'Turn 13'),bend(14,20,'Arie Luyendykbocht')]),
 setof('09    Surface details    /    Soil, metal, paint and rubber',[
   piece('t03','e006','Inner rail and kerbing',(.196,.392,.381),(.29,.478,.575)),
   piece('t07','e010','Gravel edge',(.391,.348,.441),(.371,.382,.638)),
   piece('t12','e017','Rubber at the exit',(.343,.48,.432),(.59,.384,.638)),
   piece('t14','e020','Final banking',(.701,.356,.386),(.4,.496,.517))],True),
 setof('10    Above the circuit    /    Permanent and temporary structures',[
   piece('drone','e073','Gerlach   ·   Dutch GP aerial',(.5,.337,1),(.5,.335,1)),
   piece('paddock','e073','View over the paddock',(.5,.334,1),(.526,.346,.84))])]
chart=dict(title='Checks    /    Rendered image and simulated sun access',rows=[
 ['Image check','Earlier','Revised','Test'],
 ['Wheel disc to sky',delta('previous'),delta('revised'),'Photo '+delta('photo')],
 ['T11 sky seam',*join('t11'),'Less is better'],
 ['T12 sky seam',*join('t12'),'Less is better'],
 ['Direct sun','Midday','Sunset','Dawn'],
 ['Main grandstand',*light('Main')],
 ['Ben Pon',*light('Ben Pon')],
 ['Arena north',*light('Arena north')]],
 legend='Image checks use 8-bit brightness values. The seam metric compares adjacent columns. The last three rows give the percentage of spectator positions with a direct path to the sun through the modelled structures.')
notes=[['EVIDENCE','The Rust tracer sampled 100,204 quads and 87,997 spectator positions. The packed table uses 245,049 bytes. Two tests cover occlusion and 6,912 ray checks.'],
 ['OPEN','The sky brightness, colours and shadow directions still differ between seasons. Some banks have sparse planting. The festival area and the city behind it need work.'],
 ['NEXT','Check the banking, tyre wear, wall positions, grass and spectator banks using more views from the combined selection. Continue 17-car integration and night testing.']]
sheet=dict(id=tag,title='Daylight around all 14 turns',date='01 JAN 2027',range='04:23 – 04:48',
 first='Workshop 06 A',last='Workshop 06 B',pairLabels=['06 A  /  Earlier','06 B  /  Revised'],
 galleries=galleries,chart=chart,rows=[],notes=notes,
 credit='Identical WebGL cameras on the left and right. Drive centre panels show selected Circuit Zandvoort and Dutch GP photographs. Most show other positions and events. The reverse straight and aerial have matched perspective. The Turns 11 and 12 sky seam is corrected in the revised frames.',
 footer='Checkpoint 05 stays live. New game builds include a full Three.js ZIP and the current site link in Drive.')
print(sum(len(g['items'])for g in galleries),'pairs')
P('dev/reports').mkdir(exist_ok=True,parents=True)
P('dev/reports',tag+'.json').write_text(json.dumps(sheet,indent=1)+'\n')
