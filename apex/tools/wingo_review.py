"""Wingo comparison for the 19:46 update.
Use the private library only while building the owner's Drive edition.
"""
from pathlib import Path as P
import json,sys
from PIL import Image
read=lambda p:json.loads(P(p).read_text())
def path(key,fx=False):
 tag='fx-web-' if fx else ''
 result=[str(root/(tag+k+'-'+key+'.jpg'))for k in versions]
 for name in result:
  assert P(name).is_file(),name
  with Image.open(name)as image:a,b=image.size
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
def row(key,title,txt,fx=False):return path(key,fx)+[title,txt]
def line(keys,title):return [title,*[[path(k)[i]for k in keys.split()]for i in range(2)]]
def wingo():
 data=read('docs/WingoMeasurement.json')
 whole=[line('front left port roof','Front quarter, left side, rear quarter and roof'),
        line('nose right wide rear','Front, right side, opposite rear quarter and tail')]
 galleries=[
  dict(heading='01    On the road    /    Night lighting in Three.js',items=[
   shot('press','Whole car    /    2320',True),shot('face','Visor and lamps    /    2301',True)]),
  dict(heading='02    Under the glass    /    Same settings on both models',items=[
   shot('head','Projector bank    /    2301',True),shot('inside','Fender and rim    /    2297',True),
   shot('rearbank','Amber LEDs    /    2291',True),shot('jets-jet','Flame and plate    /    2291',True)]),
  dict(heading='03    Wing and side view    /    Check the joints and the paint',items=[
   shot('span','Blade undersides    /    2294',True),shot('ladder','Wing spacing    /    Promo 064'),
   shot('door','Roof, mirror and fender    /    2297'),shot('heel','Corner intake    /    2297')])]
 rows=[
  row('eyes','Expression','The amber irises are lower and closer together. A flatter green lid and a thin crease move together during a blink.'),
  row('visor','Roof guides','Two green diffusers sit on curved bases above the windshield. The visible mirror loop now faces the rear.',True),
  row('otherhead','Reflectors','One main source per side, four crescent masks per bank and a lower shelf. A second fit used both camera angles.'),
  [str(root/'fx-web-pre-head.jpg'),str(root/'fx-web-wc-head.jpg'),'Light spread','Same new model in both views. The right view adds scattering in the cover around the two primary sources. The lamp housings stay fixed.'],
  row('rim','Wheel lights','A second thin inner strip and a hub ring sit inside the wider rim light. All four turn with the wheels.'),
  row('joins','End plates','Five new blade sections follow the taper on each side. All ten ends pass the sampled fit check inside the upright walls.'),
  row('bars','Tail panel','Alternating columns of amber domes replace the circular pattern. A new green feed lights the plate.',True),
  row('pipe','Outlet','The single rolled sleeve and its flame origin move down together. The shape of the flame still needs work.')]
 table=[['View','Sample','05 live','06 test','Change']]
 for label,sample,key in [('2301 · left','13 centres','front left'),('2301 · right','13 centres','front right'),('2297 · angle','12 centres','quarter right'),('2291 · near','6 lenses','near rear'),('2291 · far','6 lenses','far rear'),('2320 · road','10 ends','road edge'),('064 · rear','10 ends','gallery edge'),('2294 · front edge','4 ends','stair leading'),('2294 · back edge','3 ends','stair trailing')]:
  a,b=data['views'][key]['meanPx']
  table.append([label,sample,f'{a:.2f}',f'{b:.2f}',f'{b-a:+.2f}'])
 chart=dict(title='Mean distance to the reference in pixels    /    Lower is closer',rows=table,
  legend='Each row uses its own source image at native resolution. These views guided the design. The close wing camera has a 32 px error at the points used to align it, so the small gain on the back edge is uncertain.')
 notes=[['BUILD','30 front optics, two roof guides, tinted fender flashes, luminous bumper mesh, 14 tail lenses and five revised wing blades. The body keeps its existing 4K paint.'],
  ['CHECK','The master has 424,342 triangles and the race car has 208,211. Both pass the glTF checks. Each lamp group improves in 64 trials per camera with up to 2 px of marking error.'],
  ['NEXT','Refine the side windows, silhouette, wing curve and green spill on the road. The night comparison uses a test stage. The film has different lighting and motion blur.']]
 return dict(title='Wingo   /   Light, paint and wing',first='Before    /    05 live master',last='After    /    06 test master',pairLabels=['05  /  Live master','06  /  Test master'],whole=whole,galleries=galleries,rows=rows,notes=notes,chart=chart)
for i in map(int,sys.argv[1:]):
 assert i==2
 root=P('dev/film06/wingo')
 shots=read(root/'views.json')
 versions=('live','wc')
 target='2026-12-31-1946-02'
 d=wingo()
 d.update(id=target,date='31 DEC 2026',range='19:16 – 19:46',
  credit='Cars (2006) and promotional artwork by Disney and Pixar. Night comparisons use the game renderer on a separate stage. The centre column in the Drive edition uses the original framing. Numbers refer to the frozen reference library. Both outer columns show the exported models.',
  footer='Apex Run    /    Checkpoint 05 remains live. References belong to their respective owners.')
 P('dev/reports',target+'.json').write_text(json.dumps(d,indent=1)+'\n')
