"""Review the new Slotemakerbocht and the climb to Scheivlak, with aligned close-ups.
Original photographs appear in the private Drive edition only.
"""
from pathlib import Path as P
import json,sys,shutil
from PIL import Image
tag='2027-01-01-0646-17'
directory=P('dev/circuit06')
media=P('media/track/06/crest')
photo={i['key']:i for i in json.loads(P('docs/CircuitLibrary06.json').read_text())['references']}
spec=json.loads(P('docs/Crest06Cameras.json').read_text())
obs=json.loads(P('docs/Crest06Survey.json').read_text())
def resolution(name):
 return (1488,992)
def path(name,id):
 return media/(name+'-'+id+'.jpg')
if '--capture' in sys.argv or '17' in sys.argv:
 media.mkdir(exist_ok=True,parents=True)
 for key,pose in spec.items():
  for stage in ['d','e']:
   f=directory/(stage+'06crest')/(pose.replace('=','').replace('/','_')+'.jpg')
   if stage=='d' and key in ('slotroof','slotair','slottest','slotdusk','slotdeck'):
    f=directory/'d06extra'/f.name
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
 for id in ['d','e']:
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
tests=json.loads(P('docs/Crest06Checks.json').read_text())
def zoom(name,ref,caption,x,y,w):
 return piece(name,ref,caption,(x/955,y/955,w/955))
galleries=[
 setof('01    Slotemakerbocht    /    The clubhouse behind the bend',[
   piece('slotroof','e008','Road and roof   ·   fitted camera'),
   zoom('slotroof','e008','Red canopy and shutters',272,116,526),
   zoom('slotroof','e008','Roof terrace and trees',540,100,302),
   zoom('slotroof','e008','Marshal opening',476,243,295)]),
 setof('02    The two sides of the bend    /    At the rail',[
   zoom('slotroof','e008','Inside wall',811,335,272),
   zoom('slotroof','e008','Kerb spacing',426,419,260),
   piece('slotreg','e008','Fit using road lines'),
   piece('slottest','e008','From the apex')],True),
 setof('03    The club    /    Higher and closer',[
   piece('slotair','e008','3DBAG footprint   ·   looking from above'),
   piece('slotdeck','e008','On the terrace   ·   reverse angle',ref=(.228,.112,.451)),
   piece('sunshade','e008','High bank and the crest')]),
 setof('04    Beside the racing line    /    Ground and equipment',[
   piece('booth','e008','At the opening',ref=(.491,.246,.344)),
   piece('wires','e008','Sightline to the rail',ref=(.745,.214,.402)),
   piece('slope','e008','Dry slope',ref=(.254,.172,.461)),
   piece('slotline','e008','Into the left-hander'),
   piece('slotrail','e008','Inside shoulder'),
   piece('cutout','e010','Toward the summit')],True),
 setof('05    The uphill junction    /    From the higher camera',[
   piece('cresthigh','e010','Road shape   ·   approximate camera'),
   zoom('cresthigh','e010','Low sign and the inner access lane',688,297,373),
   zoom('cresthigh','e010','Lead-in, tricolour and black tyre marks',376,258,399),
   zoom('cresthigh','e010','Outside of the bend',557,136,449)]),
 setof('06    Short track junction    /    Changing direction',[
   piece('crestnear','e010','Shorter lens'),
   piece('centregap','e010','Beside the low sign'),
   piece('lsummit','e010','From the side'),
   piece('crossing','e010','Looking uphill')],True),
 setof('07    From overhead and at sunset    /    Light on the new surfaces',[
   piece('service','e010','Above the junction   ·   different angle'),
   piece('slotdusk','e008','Sunset   ·   daytime reference')])]
chart=dict(title='Survey and checks    /    From the roof to the guardrail',rows=[
 ['Slotemaker','Traces','Median','Largest offset'],
 *[[n,str(r[0]),f'{r[1]:.2f} px',f'{r[2]:.2f} px']for n,r in [(k,obs['line_and_roof']['errors'][k])for k in ['left white','kerb','wall']]],
 ['Geometry','Earlier','Revised','Scope'],
 ['Surfaces','101,029','107,043','Scenery quads'],
 ['People','87,999','88,046','Whole circuit'],
 ['Daylight groups','264','272','Geometry and people'],
 ['New clumps','0','2,638','Grass below the club']],
 legend='Measured in a 955 px working frame using photo e008. The roof ties have an RMS offset of 7.89 px. At the uphill junction the low camera is blocked by a barrier. The raised view has median offsets of 20.62 and 16.60 px along the two lines in e010.')
notes=[['CHECKS','Decoded the building and matched 39 surveyed points in the new local coordinates. Tested 6,014 new panels, 47 people and 2,638 clumps. Verified the lighting file for 272 groups.'],
 ['OPEN','The canopy shape, temporary equipment, grass colour, people and exact wall ends are interpretations. Compare the two camera angles at the uphill junction before judging distance.'],
 ['NEXT','Follow the crest out to Scheivlak. Continue through the dunes and remaining corners, then repeat the lap under the other lighting settings.']]
sheet=dict(id=tag,title='The hill above Slotemaker',date='01 JAN 2027',range='05:44 – 06:10',
 first='Workshop 06 D',last='Workshop 06 E',pairLabels=['06 D  /  Earlier','06 E  /  Revised'],
 galleries=galleries,chart=chart,rows=[],notes=notes,
 credit='Earlier and revised game frames share each camera and time of day. Centre photographs in the private copy come from the circuit operator. Only the first camera and its close-ups use the joint road and roof fit. Other views include alternate angles and daylight. No cars were revised in this set.',
 footer='Checkpoint 05 stays live. Each playable checkpoint includes a full Three.js ZIP in Drive.')
print(sum(len(g['items'])for g in galleries),'pairs')
P('dev/reports').mkdir(exist_ok=True,parents=True)
P('dev/reports',tag+'.json').write_text(json.dumps(sheet,indent=1)+'\n')
