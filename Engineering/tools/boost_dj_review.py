"""Two individual car proof sheets for the 19:16 update.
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
def boost():
 data=read('docs/BoostMeasurement.json')
 whole=[line('front left port roof','Front, left, rear and roof'),
        line('nose right wide rear','Right side and lower cameras')]
 rows=[
  row('led','LEDs','Amber domes sit on individual sockets in the dark red insert. There are three rows in the horizontal strip.'),
  row('bracket','Plate frame','Four studs, a black shield and a bent purple light pipe. The bottom edge now sits inside the bumper.'),
  row('bars','Road lights','The low blade carries the second line of alternating red and blue lamps. The plate has a separate feed.',True),
  row('regular-brake','Braking','A separate stop circuit raises the intensity of the amber centres. The plate stays at its normal level.',True),
  row('sidejet','Outlets','New ceramic pods, rolled lower skirts and a thinner curved carbon bridge over each nozzle.'),
  [str(root/'fx-fast-boost2-bars.jpg'),str(root/'fx-fast-boost3-bars.jpg'),'Race detail','Race mesh only. Shallow caps replace the flat amber dots in the first race export. The new lamps add 6,864 triangles.'],
  row('low-jet','Flame check','Both exhausts still fire from the two physical sockets. The flame shader itself is unchanged.',True)]
 galleries=[
  dict(heading='01    Whole car and rear wing    /    Three.js night test',items=[
   shot('press','Front    /    Group 022',True),shot('wing','Wing, lamps and plate    /    2274',True)]),
  dict(heading='02    Light and material    /    Fixed cameras',items=[
   shot('tanks','Three sleeves    /    2272',True),shot('vent-jet','Twin outlets    /    2277',True),
   shot('plate','Backlighting    /    2277',True)]),
  dict(heading='03    Neutral studio    /    The same details without bloom',items=[
   shot('near','Near stencil    /    2272'),shot('print','Centre and far stencil    /    2272'),
   shot('guide','Wing cut and lamp positions    /    2274'),shot('skirt','Carbon apron    /    2277')])]
 table=[['Film view','Sample','05 live','06 test','Change']]
 cases=[('2277 · low','4 lamp marks',data['sides'][0]),('2274 · high','4 lamp marks',data['sides'][1]),('2272 · top','3 ink centres',data['tanks']),('2274 · upper','6 wing heights',data['wing']['redTop']),('2274 · lower','6 wing heights',data['wing']['redBase'])]
 for label,point,q in cases:
  a=q['live']['mean'];b=q['proposed']['mean']
  table.append([label,point,f'{a:.2f}',f'{b:.2f}',f'{b-a:+.2f}'])
 chart=dict(title='Mean offset in film pixels    /    Lower is closer',rows=table,
  legend='The plate corners set the rear cameras. The lamp comparison improved in all 128 trials with the corners moved by up to 2 px. Wing heights assume that the two lit stripes follow the trailing edges. These frames guided the changes. They are design checks, not physical measurements.')
 notes=[['BUILD','Two new wing profiles, coloured cells, moulded lenses, narrower lettering, new outlet shrouds and a 2,048 px sleeve weave. The body uses the existing 4K finish.'],
  ['CHECK','437,356 triangles in the master and 219,627 in the race mesh. Both pass the glTF checks. Camera 2272 reached the minimum distance. The far logo remains 32 px out.'],
  ['NEXT','The top blade is still low. Check its mounts, window lighting, front lip, intake depth, wheel spacing and nitrous flame shape in the driving view.']]
 return dict(title='Boost   /   Wing, lights and nitrous',first='Before    /    05 live master',last='After    /    06 test master',pairLabels=['05  /  Live master','06  /  Test master'],whole=whole,galleries=galleries,rows=rows,notes=notes,chart=chart)
def dj():
 data=read('docs/DJLightRevision.json')
 whole=[line('front side port roof','Front, side, rear and roof'),line('nose other wide rear','Opposite side and lower cameras')]
 galleries=[
  dict(heading='01    Whole car    /    Three.js night exposure',items=[
   shot('press','Front    /    Promo 061',True),shot('tail','Rear control    /    Promo 064',True)]),
  dict(heading='02    Lights through the side glass    /    Three fixed views',items=[
   shot('macro','Chosen view    /    2260',True),
   shot('track','Five frames earlier    /    2255',True),
   shot('small','Separate moving shot    /    2320',True)]),
  dict(heading='03    The hardware    /    Neutral studio without the lens effects',items=[
   shot('macro','Split centres    /    2260'),shot('press','Front body control    /    061')])]
 rows=[
  row('otherstack','Both sides','The closer violet and cyan mix also applies to the opposite side of the car. The two banks share their wiring.',True),
  row('wires','Detail','The new caps are wider. The narrow separating slot and recessed braces still move with the basket.'),
  row('wide','Night view','The rear outline, green blades and lower speaker bank remain on their previous settings.',True),
  [str(root/'fx-web-e-macro.jpg'),str(root/'fx-fast-e-macro.jpg'),'Race detail','Revision E on both sides. The master is on the left, the racing mesh on the right. The two colours remain distinct.'],
  row('plate-off','Switched off','The cover, supports and black rubber lips are still visible. The side and rear lights are off.',True)]
 table=[['Frame','Centres D','Centres E','Rings D','Rings E']]
 for ob in data['observations']:
  v=ob['checks'][0]['difference']
  table.append([ob['image'][-8:-4],*[f'{v[tag][part]:.2f}'for part in ['centre','rim']for tag in ['D','E']]])
 chart=dict(title='Colour difference    /    Lower is closer to the film',rows=table,
  legend='The comparison combines the median colour, the proportion of nearly white pixels and the area covered by the expected colour. Smaller and larger masks give the same direction in all three views. These are screen colours under fixed exposure, not measured lamp output.')
 notes=[['BUILD','Tested 18 colour combinations through the game lens. Used a wider split cyan centre, a slimmer rim, a more saturated violet and reduced emission. The 63 moving speaker parts remain.'],
  ['RESULT','Near-white pixels in the four centres fell from 25.3% to zero in the close view. Violet changed from 220 / 57 / 251 to 122 / 4 / 247. The film median is 128 / 6 / 243.'],
  ['NEXT','The closest ring covers 38% of the sample against 51% in the film. The centre still needs more cyan. Match the window dots, moving reflections and gold band.']]
 return dict(title='DJ   /   Colour through glass',first='Before    /    06 test D',last='After    /    06 test E',pairLabels=['D  /  First rebuild','E  /  New lights'],whole=whole,galleries=galleries,rows=rows,notes=notes,chart=chart)
for i in map(int,sys.argv[1:]):
 root=P('dev/film06')/['boost','dj'][i]
 shots=read(root/'views.json')
 versions=[('live','boost2'),('final','e')][i]
 target='2026-12-31-1916-%02d'%i
 d=[boost,dj][i]()
 d.update(id=target,date='31 DEC 2026',range='18:46 – 19:16',
  credit='Cars (2006) and promotional artwork by Disney and Pixar. The night views use the game renderer with the same lamps, exposure and lens code on a separate stage. The central column shows the source framing where available. Frame numbers identify the fixed collection. All model views are renders of the exported files.',
  footer='Apex Run    /    Checkpoint 05 remains live. References belong to their respective owners.')
 P('dev/reports',target+'.json').write_text(json.dumps(d,indent=1)+'\n')
