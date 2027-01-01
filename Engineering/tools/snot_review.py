"""Snot Rod comparison for the 20:16 update.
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
def snot():
 data=read('docs/SnotMeasurement.json')
 whole=[line('front left port roof','Front quarter, left side, rear quarter and roof'),
        line('nose right wide rear','Front, right side, opposite rear quarter and tail')]
 galleries=[
  dict(heading='01    On the road    /    Four cameras, identical game settings on each side',items=[
   shot('stance-lift','Throttle lift    /    2327',True),shot('press','Arched mouth    /    Promo 022',True),
   shot('track-jet','Roof and rear deck    /    Promo 060',True),shot('burst-jet','Full boost    /    2331',True)]),
  dict(heading='02    Supercharger    /    One front plate with three moving valves',items=[
   shot('intake-part','Part throttle    /    2280',True),shot('butterfly','Disc and spindle    /    2280'),
   shot('flange','Braided hose    /    2280')]),
  dict(heading='03    Header pipes    /    Same speed and crank timing in each pair',items=[
   shot('fire-lift','Three lit outlets    /    2284',True),shot('header-lift-1.27','Changing pulses    /    2287',True),
   shot('lip','Front pipe angle    /    2287'),shot('bend','Collector sweep    /    2284')])]
 rows=[
  row('face','Expression','The lower bumper follows the arched opening in the road shots. Its corners and recessed lining still move with the two expression controls.'),
  row('braces','Blower face','A shallow rolled edge surrounds a common insert. All three bores now show through the opening. The six screws turn with the spindle.'),
  row('intake','Night colour','Amber shading follows the discs. The darker outer edge stays visible under low light as the plates begin to turn.',True),
  row('intake-jet','Full throttle','The plates swing from closed to nearly horizontal. The 12,960 sampled rim positions cleared the bore and rear wall.',True),
  row('pipes','Cut angle','The new lips are oblique cuts in round pipes. The tubes run parallel for the last section and the exits face up and back.'),
  row('leftbank-jet','Opposite bank','The tests use the same clock for both models. The new Rust code sends a separate pulse to each tip over two crank revolutions.',True),
  row('tail-brake','Brake lights','The rear fixtures are unchanged. This is a check on the lighting after the changes to the reflection near the rear tyres.',True)]
 table=[['Source','Sample','05 live','06 test','Change']]
 for label,sample,key in [('2280','8 rim points','mouth of scoop'),('2284','4 centres','fire'),('2284','First cut','fire first cut'),('2287','4 centres','sweep'),('2287','First cut','sweep first cut'),('2327','4 centres','run'),('2331','4 centres','blast')]:
  a,b=data['views'][key]['meanPx']
  table.append([label,sample,f'{a:.2f}',f'{b:.2f}',f'{b-a:+.2f}'])
 chart=dict(title='Mean distance to the marked reference in pixels    /    Lower is closer',rows=table,
  legend='Each view has its own scale. First cut measures the two end points relative to the centre of the opening. These frames informed the design. Motion blur, an estimated camera and partly hidden rims limit the precision.')
 notes=[['BUILD','345,698 triangles on the master and 156,707 on the race car. Both passed glTF checks. The four revised tuners raced on eight grids. All 64 cars finished.'],
  ['TEST','19 Rust tests passed. In 58 low pulse frames at least one pipe was dark and another was bright. All eight lit together on boost. The V8 firing order is an assumption.'],
  ['NEXT','In frame 2327 the ports still sit too low and too far back. Check suspension pose, wheels, eyes and the shape of the flame tips against the same library.']]
 return dict(title='Snot Rod   /   Blower and side pipes',first='Before    /    05 live master',last='After    /    06 test master',pairLabels=['05  /  Live master','06  /  Test master'],whole=whole,galleries=galleries,rows=rows,notes=notes,chart=chart)
for i in map(int,sys.argv[1:]):
 assert i==3
 root=P('dev/film06/snot')
 shots=read(root/'views.json')
 versions=('live','sd')
 target='2026-12-31-2016-03'
 d=snot()
 d.update(id=target,date='31 DEC 2026',range='19:46 – 20:16',
  credit='Cars (2006) and promotional artwork by Disney and Pixar. Night comparisons use the game renderer on a separate stage. The centre column in the Drive edition uses the original framing. Numbers refer to the frozen reference library. Both outer columns show the exported models.',
  footer='Apex Run    /    Checkpoint 05 remains live. References belong to their respective owners.')
 P('dev/reports',target+'.json').write_text(json.dumps(d,indent=1)+'\n')
