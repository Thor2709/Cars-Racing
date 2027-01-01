"""Check the steering line at Gerlach and the Hugenholtz banking, with aligned close-ups.
Original photographs appear in the private Drive edition only.
"""
from pathlib import Path as P
import json,sys,shutil
from PIL import Image
tag='2027-01-01-0616-17'
directory=P('dev/circuit06')
media=P('media/track/06/bowl')
photo={i['key']:i for i in json.loads(P('docs/CircuitLibrary06.json').read_text())['references']}
spec=json.loads(P('docs/Bowl06Cameras.json').read_text())
obs=json.loads(P('docs/Bowl06Study.json').read_text())
def resolution(name):
 return (1620,837) if name=='bankreg' else (1560,1040)
def path(name,id):
 return media/(name+'-'+id+'.jpg')
if '--capture' in sys.argv or '17' in sys.argv:
 media.mkdir(exist_ok=True,parents=True)
 for key,pose in spec.items():
  for stage in ['c','d']:
   f=directory/(stage+'06bank')/(pose.replace('=','').replace('/','_')+'.jpg')
   if stage=='c' and key in ('eraised','eanchor','equip','subrail','eyebank','outpaint','bankgrid','eoutside'):
    f=directory/'c06extra'/f.name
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
 for id in ['c','d']:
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
tests=json.loads(P('docs/Bowl06Checks.json').read_text())
galleries=[
 setof('01    Gerlachbocht    /    The two low boards and the suspended case',[
   piece('gerreg','e005','T2   ·   fitted camera with safety fence',(.5,.332,1)),
   detail('gerreg','e005','Cable, support and sign face',1335,365,339),
   detail('gerreg','e005','Far marker and grass shoulder',828,355,391),
   detail('gerreg','e005','Near marker and wall',1338,543,396)]),
 setof('02    Trackside    /    Equipment and service area',[
   piece('gerhigh','e005','Over the fence'),
   detail('gerreg','e005','Marshal shelter',1401,100,318),
   piece('equip','e005','PA and blue canopy',ref=(.894,.076,.241)),
   piece('eanchor','e005','Low angle on bracket',ref=(.849,.245,.254))],True),
 setof('03    At the apex    /    From the tyres to the fence',[
   piece('braking','e004','Braking'),
   piece('eraised','e005','Kerb at wheel height',ref=(.722,.383,.27)),
   piece('gerexit','e005','Reverse of photo'),
   detail('gerreg','e005','Taper and paint',1175,561,343)],True),
 setof('04    Hugenholtzbocht    /    A lift across the road',[
   piece('eyebank','e006','Lift now stands clear of the track'),
   piece('bankgrid','e073','Above the bank   ·   location reference'),
   piece('heli','e073','The two corners from the air')]),
 setof('05    Turn 3    /    Across the camber',[
   piece('bankreg','n087','T3   ·   fitted camera',(.491,.257,.855)),
   detail('bankreg','n087','Light on the inside rail',919,646,496),
   piece('subrail','e007','Steel from behind   ·   angle differs')]),
 setof('06    The outside line    /    Two bands of green and blue',[
   piece('hueband','e006','Low line'),
   piece('outpaint','e006','Paint on tarmac'),
   piece('eoutside','e006','Uphill exit'),
   piece('highrail','e007','Opposite direction')],True),
 setof('07    Turn-in to exit    /    A driver’s view',[
   piece('huein','e006','Turn-in'),
   piece('insider','n087','Between the rails'),
   piece('hueout','e007','Toward the rise'),
   piece('bkclose','e006','944 for scale')],True),
 setof('08    Late light    /    Orange and white edge',[
   piece('banklate','n087','Sunset with a daylight reference')])]
chart=dict(title='Slope and height    /    Comparing the same road windows',rows=[
 ['Bank at 795 m','AHN6','Earlier','Revised'],
 *[[label,f'{a:.2f}°',f'{b:.2f}°',f'{c:.2f}°']for label,(n,a,b,c) in zip(['Inside','Centre','Outside'],obs['crossfall']['795.0'])],
 ['Difference','Earlier','Revised','Compared with'],
 ['Road height','23.22 mm','21.34 mm','Ground points'],
 ['Outer height','24.19 mm','22.97 mm','Ground points'],
 ['Cross slope','0.717°','0.225°','Residual gradient'],
 ['Surface triangles','5.49 mm','1.37 mm','Rust at centres']],
 legend='Height and slope rows show RMS errors when five metre strips are left out of the correction fit. The original road used the same AHN6 survey. The triangle row gives maximum deviation from the new continuous surface before and after increasing mesh density.')
notes=[['CHECKS','The new road mesh has 184,240 triangles. All 680 pairs of edges at sector boundaries meet. Tested the barriers, 266,902 surface samples and eight full grids. All 64 cars finished.'],
 ['OPEN','The long lens still catches a fence near the camera. The temporary equipment and crowd reflect one possible race setup. Vegetation, shadows and the far skyline still need work.'],
 ['NEXT','Continue up the rise toward the dunes. Compare the outer corners, trees, road markings and equipment before combining the circuit with the revised cars.']]
sheet=dict(id=tag,title='A closer look at the bank',date='01 JAN 2027',range='05:16 – 05:43',
 first='Workshop 06 C',last='Workshop 06 D',pairLabels=['06 C  /  Earlier','06 D  /  Revised'],
 galleries=galleries,chart=chart,rows=[],notes=notes,
 credit='Left and right use matching game cameras and light. The private comparison includes operator and event photos. Only e005 and n087 have a fitted game camera. Other photographs show the location and material from different positions. The vehicle is unchanged.',
 footer='Checkpoint 05 stays live. Each playable checkpoint includes a full Three.js project ZIP in Drive.')
print(sum(len(g['items'])for g in galleries),'pairs')
P('dev/reports').mkdir(exist_ok=True,parents=True)
P('dev/reports',tag+'.json').write_text(json.dumps(sheet,indent=1)+'\n')
