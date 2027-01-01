"""06/A circuit proof. Exact camera pairs, optical references in the owner's edition only.
Invoke in apex/. All game stills are real captures of the WebGL renderer.
"""
from pathlib import Path as P
import json,sys,shutil
from PIL import Image
tag='2027-01-01-0446-17'
directory=P('dev/circuit06')
media=P('media/track/06/straight')
photo={i['key']:i for i in json.loads(P('docs/CircuitLibrary06.json').read_text())['references']}
spec=json.loads(P('docs/Straight06Cameras.json').read_text())
obs=json.loads(P('docs/Straight06Study.json').read_text())
# This step only stages unmodified game screenshots.
if '--capture' in sys.argv or '17' in sys.argv:
 media.mkdir(exist_ok=True,parents=True)
 for key,pose in spec.items():
  for stage,name in [('c05','05'),('a06','06')]:
   if stage=='c05'and key=='wheel':continue
   f=directory/stage/(pose.replace('=','').replace('/','_')+'.jpg')
   if not f.exists():
    print('Pending',key);continue
   assert Image.open(f).size==(1740,1158)
   target=media/(key+'-'+name+'.jpg')
   if not target.exists():shutil.copy2(f,target)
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
 for id in ['05','06']:
  path=media/(name+'-'+id+'.jpg')
  assert path.exists(),path
  images.append(dict(camera=[str(path),*crop(area,1158/1740)]))
 r=photo[k]
 f=directory/r['file']
 if not f.exists():f=P('refs/zandvoort')/r['file']
 if ref is None:ref=area
 return [*images,*crop(ref,r['height']/r['width']),str(f),title]
def corner(label,x,y,w):
 return piece('tarzan','e003',label,(x/1740,y/1740,w/1740))
def setof(name,items,compact=False):
 return dict(heading=name,items=items,compact=compact)
galleries=[
 setof('01    Tarzanbocht    /    Looking back towards the grid',[
  piece('tarzan','e003','Circuit Zandvoort   ·   Tarzanbocht',(.5,.317,1)),
  corner('Wheel, cantilever and timing line',1180,213,675),
  corner('New lattice towers and repositioned signals',989,286,566)]),
 setof('02    Straight    /    Checks against the long lens',[
  corner('Wheel location',1173,177,303),corner('Main grandstand',1385,174,416),
  corner('Support masts',960,196,327),corner('Bridge and displays',1095,302,495),
  corner('Flags and catch fence',1592,235,420),corner('Repeater panels',1460,517,568),
  corner('Shaded terrace',301,366,586),corner('Awning',358,177,613),
  corner('Service walk',731,611,452),corner('Balcony structure',407,553,393),
  piece('tarzan','n003','Pit exit and rubber',(.709,.383,.397),(.474,.38,.446)),
  piece('tarzan','n277','Grass strip and boards',(.817,.319,.32),(.639,.386,.338))],True),
 setof('03    Main grandstand    /    Curved canopy, lettering and seating',[
  piece('seat','e113','Pit wall   ·   permanent structure',(.5,.298,1),(.5,.323,1)),
  piece('roof','e115','Down the straight   ·   permanent structure',(.5,.292,1),(.5,.322,1))]),
 setof('04    Canopy and seating    /    Angles vary across the real photographs',[
  piece('seat','e113','Painted underside',(.253,.263,.535),(.403,.203,.52)),
  piece('seat','e114','Panel joints',(.663,.249,.383),(.637,.195,.464)),
  piece('roof','e115','End panel',(.84,.134,.392),(.812,.154,.387)),
  piece('seat','n013','Fans, railings and aisles',(.537,.425,.412),(.477,.458,.615))],True),
 setof('05    Driver height    /    Launch, timing and braking',[
  piece('gantry','n275','Approach to the gantry   ·   wider view',(.5,.34,1),(.5,.38,1)),
  piece('line','n050','Timing bridge   ·   elevated race view',(.5,.35,1),(.632,.248,.666)),
  piece('first','n003','Turn 1 entry   ·   reverse view',(.5,.341,1),(.539,.402,.895))]),
 setof('06    Asphalt, track limits and hardware',[
  piece('gantry','e113','Chequers and paint',(.575,.446,.491),(.499,.601,.455)),
  piece('gantry','n023','Barriers and grass',(.217,.453,.423),(.491,.455,.699)),
  piece('line','n050','Gantry lettering',(.523,.175,.659),(.795,.151,.384)),
  piece('first','n003','Racing rubber',(.495,.478,.554),(.487,.334,.435))],True),
 setof('07    From above    /    Aerial cross-checks',[
  piece('drone','e073','Gerlach   ·   Dutch GP aerial',(.5,.337,1),(.5,.335,1)),
  piece('paddock','e073','Hospitality and paddock   ·   oblique view',(.5,.334,1),(.526,.346,.84))])]
chart=dict(title='Measurements    /    Camera fixed to the start straight',rows=[
 ['Check','Before','After','Basis'],
 ['Wheel centre','455 px','1.0 px','965 px wide fit'],
 ['2025 photo check','652 px','10 px','1274 px transfer'],
 ['Wheel extent','Outside view','1.45 to 2.90 px','Top and sides'],
 ['Canopy artwork','One flat label','Six joined faces','Five seam checks'],
 ['Transfer of motion','34 cabins','28 cabins','7,000 updated poses'],
 ['Grid and brake paths','General wear','Added 640 m','137,208 bytes lossless'],
 ['Photo selection','127 initial files','123 selected files','33 at 3,840 px or wider']],
 legend='The 2025 check transfers the camera scale from six roof and skyline points. Wheel height, depth, cabin count and temporary installations remain estimates. The circuit survey is unchanged.')
notes=[['EVIDENCE','Studied 309 files including alternate encodings. Retained 61 from the earlier set or larger versions of those views and 62 new selections.'],
 ['STILL VISIBLE','Wheel contrast, pit-lane shadow depth, near fencing, repeated crowd poses and the light-coloured areas under the awnings need more work.'],
 ['NEXT','Check the reverse view and then continue round the lap. Look at the banked turn, kerbs, dune cover, barriers, surrounding skyline and lighting.']]
sheet=dict(id=tag,title='The grid and Tarzanbocht',date='01 JAN 2027',range='03:55 – 04:21',
 first='Checkpoint 05',last='Workshop 06',pairLabels=['05  /  Earlier','06  /  Revised'],
 galleries=galleries,chart=chart,rows=[],notes=notes,
 credit='Before and after use identical in-game cameras. Centre images in the Drive edition are from Circuit Zandvoort and Dutch GP. The Tarzan and Gerlach cameras are fitted. Other photo views illustrate individual details from different positions and dates.',
 footer='The public site still runs checkpoint 05. A complete Three.js ZIP and updated site link accompany each numbered release.')
print(sum(len(g['items'])for g in galleries),'pairs')
P('dev/reports').mkdir(exist_ok=True,parents=True)
P('dev/reports',tag+'.json').write_text(json.dumps(sheet,indent=1)+'\n')
