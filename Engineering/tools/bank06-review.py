"""Compare workshop the first two infield corners, with aligned close-ups.
Original photographs appear in the private Drive edition only.
"""
from pathlib import Path as P
import json,sys,shutil
from PIL import Image
tag='2027-01-01-0546-17'
directory=P('dev/circuit06')
media=P('media/track/06/bank')
photo={i['key']:i for i in json.loads(P('docs/CircuitLibrary06.json').read_text())['references']}
spec=json.loads(P('docs/Bank06Cameras.json').read_text())
obs=json.loads(P('docs/Bank06Study.json').read_text())
def resolution(name):
 return (1620,837) if name=='bankreg' else (1560,1040)
def path(name,id):
 return media/(name+'-'+id+'.jpg')
if '--capture' in sys.argv or '17' in sys.argv:
 media.mkdir(exist_ok=True,parents=True)
 for key,pose in spec.items():
  for stage in ['b','c']:
   f=directory/(stage+'06bank')/(pose.replace('=','').replace('/','_')+'.jpg')
   if stage=='b' and key in ('gerhigh','gerphoto','bkclose','banklate'):
    f=directory/'b06extra'/f.name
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
 for id in ['b','c']:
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
tests=json.loads(P('docs/Bank06Checks.json').read_text())
galleries=[
 setof('01    Hugenholtzbocht    /    The line under the stand',[
   piece('bankreg','n087','T3   ·   fitted camera',(.491,.257,.855)),
   detail('bankreg','n087','Radius of the inside line',438,680,591),
   detail('bankreg','n087','Roof and terrace',896,342,732)]),
 setof('02    Gerlachbocht    /    Entry and braking',[
   piece('gerhigh','e005','T2   ·   raised view over the catch fence',(.5,.332,1)),
   piece('gerreg','e005','T2   ·   fitted camera with safety fence',(.5,.332,1)),
   detail('gerreg','e005','Kerb spacing and the first low board',695,346,419),
   detail('gerreg','e005','The near board and Dutch colours',1334,575,425)]),
 setof('03    Track furniture    /    Details that still differ',[
   detail('gerreg','e005','Shelter and crowd',1398,133,430),
   detail('gerreg','e005','Wall and sign',1100,256,496),
   detail('gerreg','e005','Tyre marks',538,668,564),
   detail('gerreg','e005','First raised block',229,879,449)],True),
 setof('04    Turn 2    /    From the driving line',[
   piece('lowcut','e004','Exit view'),
   piece('gerphoto','e005','Opposite approach'),
   piece('braking','e004','Braking and kerbs'),
   piece('gerexit','e005','Exit · reverse photo')],True),
 setof('05    The bank    /    Changes in height',[
   piece('heli','e073','Aerial   ·   different positions'),
   piece('bowlwide','n087','Looking across the bowl'),
   piece('highrail','e007','Outside rail   ·   reverse angle')]),
 setof('06    Crossing the banking    /    The turning point',[
   piece('huein','e006','T3   ·   entry'),
   piece('hueband','e006','Shoulder and wall'),
   piece('insider','n087','Low racing line'),
   piece('hueout','e007','Uphill exit')],True),
 setof('07    Painted panels and the new surface    /    Moving through the bend',[
   piece('bkclose','e006','944   ·   track study only'),
   piece('banklate','n087','Sunset · day photo')]),
 setof('08    Hunserug    /    Looking up and over the rise',[
   piece('climb','e007','Climb · reverse view'),
   piece('crestdip','e008','To Slotemakerbocht')],True)]
chart=dict(title='Survey    /    Crossfall, paint and road height',rows=[
 ['Hugenholtz at 795 m','AHN6','Road model','Difference'],
 *[[label,f'{a:.2f}°',f'{b:.2f}°',f'{b-a:+.2f}°']for label,(n,a,b) in zip(['Inside','Centre','Outside'],obs['slopes']['795.0'])],
 ['Surface','Earlier','Revised','Checked against'],
 ['Gerlach pair','4.72 m','1.64 m','Aerial photography'],
 ['Hugenholtz pair','4.72 m','1.66 m','Aerial photography'],
 ['Paint offset RMS','0.290 cycles','0.040 cycles','362 paint centres'],
 ['T2 inside crest','44 mm','11–39 mm','Seven lidar windows']],
 legend='The angles come from local plane fits over a five metre length of the surveyed and modelled road. The paint residual is measured on the same aerial photograph used for fitting. It describes a fraction of the length of an orange and white pair.')
notes=[['CHECKS','18 out of 29 paint strips passed the sampling tests. The new material coordinates cover all 169 terrain tiles. The driving tests checked 266,902 points and eight mixed races.'],
 ['OPEN','The high sign and fences still differ from the Gerlach photo. The outside banking is a little shallow. Beside the kerb centre, the contact surface and mesh differ by up to 6.6 mm after allowing for draw clearance.'],
 ['NEXT','Refine the bank, kerb flanks, vegetation, structures and the later turns. Continue with the 17 cars, driving and engine work. Keep the working website on 05 while testing.']]
sheet=dict(id=tag,title='Gerlach and the banking',date='01 JAN 2027',range='04:48 – 05:16',
 first='Workshop 06 B',last='Workshop 06 C',pairLabels=['06 B  /  Earlier','06 C  /  Revised'],
 galleries=galleries,chart=chart,rows=[],notes=notes,
 credit='Both game views use the same camera and light. Drive centre panels come from the combined Circuit Zandvoort and Dutch GP selection. Only n087 and e005 are fitted to the scene. Other photos show material and location, often from different directions. The game uses a full race crowd. There are no vehicle changes in this set.',
 footer='Checkpoint 05 stays live. Each playable checkpoint includes a full Three.js project ZIP in Drive.')
print(sum(len(g['items'])for g in galleries),'pairs')
P('dev/reports').mkdir(exist_ok=True,parents=True)
P('dev/reports',tag+'.json').write_text(json.dumps(sheet,indent=1)+'\n')
