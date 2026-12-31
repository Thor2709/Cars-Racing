"""Build the DJ review. Local art goes only into the Drive edition."""
from pathlib import Path as P
import json,sys
from PIL import Image
read=lambda p:json.loads(P(p).read_text())
root=P('dev/film06/dj')
shots=read(root/'views.json')
checks=read('docs/DJMeasurement.json')['observations']
target='2026-12-31-1846-01'
if len(sys.argv)>1:assert sys.argv[1:] == ['1']
def path(key,fx=False):
 tag='fx-web-' if fx else ''
 result=[str(root/(tag+k+'-'+key+'.jpg'))for k in ('live','final')]
 for name in result:
  assert P(name).is_file(),name
  a,b=Image.open(name).size
  assert abs(.6*a-b)<1
 return result
def shot(key,title,fx=False):
 source=shots[key.split('-')[0]]
 pic=root.parent/'library'/source['photo']
 if 'map'in source:
  ratio,left,top=source['map']
  ratio/=5;left/=5;top/=3
 else:
  x,y,w=source['crop']
  ratio,left,top=100*Image.open(pic).width/w,-100*x/w,-100*y/(w*.60)
 return path(key,fx)+[ratio,left,top,str(pic),title]
def row(key,title,txt,fx=False):
 return path(key,fx)+[title,txt]
def pair(keys,title,txt):
 p=[path(k) for k in keys.split()]
 return [ [[a[i],lab]for a,lab in zip(p,['Near side','Opposite side'])]for i in [0,1]]+[title,txt]
whole=[
 ['Front, side, rear and roof',*[ [path(k)[i]for k in ('front','side','port','roof')] for i in range(2)]],
 ['Other side and lower cameras',*[ [path(k)[i]for k in ('nose','other','wide','rear')] for i in range(2)]]]
galleries=[
 dict(heading='01    Full car    /    Same lenses and lighting in Three.js',items=[
  shot('press','Front    /    Promo 061',True),shot('far-jet','Wing and pipes    /    Promo 064',True)]),
 dict(heading='02    Light test    /    Two colours in the glass and the rear hatch outline',items=[
  shot('macro','Quarter panel    /    Frame 2260',True),
  shot('tail','Rear cabinet    /    Promo 064',True)]),
 dict(heading='03    Studio    /    Check the shape without lens glow',items=[
  shot('macro','Quarter panel    /    Frame 2260'),shot('track','Five frames earlier    /    Frame 2255'),
  shot('small','Moving shot    /    Frame 2320'),shot('tail','Rear arch    /    Promo 064')]),
 dict(heading='04    Smaller references    /    Check layout only',compact=True,items=[
  shot('high','High view · 060'),shot('vent','Rear detail · 064')])]
rows=[
 row('plate','Night','The new strip follows the glass, steps around both amber indicators and turns down to the exhaust recess.',True),
 row('plate-off','Lights off','The coloured shells, metal rim, rubber suspension and mounting screws stay visible with the circuits off.',True),
 row('blade','Wing','A continuous pale blue guide sits in the trailing edge. A second return lights the inside of each end plate.'),
 row('bass','Lower bank','Diagonal braces, recessed fasteners, pale annular lenses and violet arcs replace the original bright rings.'),
 pair('wires otherstack','Both windows','Eight units sit behind the dotted glass. Each centre now has a pair of cyan light guides with a dark slot.'),
 row('underside','Bumper','Two short guides pick up the wheel arch line. The exhaust outlets are unchanged.')]
table=[['Source pixels','Points checked','Live 05','Test 06','Difference']]
for label,ob in zip(['2260 · close','2255 · same take','2320 · moving','064 · low rear','060 · high rear'],checks):
 a=ob['live']['meanPx'];b=ob['proposed']['meanPx']
 table.append([label,'Two small hubs' if ob['bank']=='side' else 'Eight rear marks',f'{a:.2f}',f'{b:.2f}',f'{b-a:+.2f}'])
chart=dict(title='Mean centre error   /   Smaller is closer to the marked reference',rows=table,
 legend='The large hubs and their rings set the side camera. The amber lamps and upper ten speakers set the rear camera. Only the remaining marks are scored. Differences are in the original image pixels. The first two frames come from the same shot. Frame 2255 reached the pitch limit. Small or blurred lights have greater uncertainty.')
notes=[['BUILD','21 rebuilt speaker faces, 63 moving parts and two model sizes. Revised placements, separate lenses, a lower spindle, fresh ribs, edge seals and a deeper rear cover.'],
 ['LIGHT','The new cyan centres clip toward white under the game’s lens effects. In the close view 25.3% of the centre area is nearly white, against 1.2% before and 0% in the still.'],
 ['NEXT','Tune the light output first. Check the wing outline, front lip, brows, mirror lights, dot pattern, flame colour and stance. The distant rear camera remains uncertain.']]
d=dict(id=target,title='DJ   /   Inside the sound system',date='31 DEC 2026',range='18:16 – 18:46',
 first='Before    /    05 live master',last='After    /    06 test master',pairLabels=['05  /  Live master','06  /  Test master'],
 galleries=galleries,whole=whole,rows=rows,chart=chart,notes=notes,
 credit='Cars (2006) and promotional artwork by Disney and Pixar. The night images use the game’s renderer, lights and lens effects on a test stage. Identifiers refer to the fixed reference library. The film crop may end before the edge of the comparison frame. All model views come from the exported geometry.',
 footer='Apex Run    /    DJ development comparison. Checkpoint 05 remains live. Reference rights stay with their owners.')
P('dev/reports',target+'.json').write_text(json.dumps(d,indent=1)+'\n')
