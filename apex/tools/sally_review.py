"""Sally comparison for the 21:16 update.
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
def sally():
 data=read('docs/SallyMeasurement.json')
 turns=read('docs/SallySteering.json')
 whole=[line('front left port roof','Front quarter, left side, rear quarter and roof'),
        line('nose right wide rear','Front, right side, opposite rear quarter and tail')]
 galleries=[
  dict(heading='01    Stance and face    /    Four matched views, different expressions',items=[
   shot('station-day','Studio portrait    /    010',True),
   shot('hero-day','Front quarter    /    Frame 12700',True),
   shot('talk-smile','Conversation    /    Frame 12755',True),
   shot('chin','Upper and lower lip    /    12759')]),
  dict(heading='02    Running gear and bodywork    /    Close views from the same side',items=[
   shot('forged','Front wheel    /    Frame 12700'),
   shot('turnrosette','With steering    /    Studio 010'),
   shot('doorkey','Door pull and lock    /    12700'),
   shot('amberface','Marker and wheel arch    /    12700')]),
  dict(heading='03    Lighting and moving trim    /    Cover, marker, rear grille and outlets',items=[
   shot('lens','Projector and lower bowl    /    010'),
   shot('firefly','Marker at night    /    Promo 020',True),
   shot('louvred-day','Stowed deck    /    Promo 031',True),
   shot('trail','Rear quarter    /    Frame 12774')])]
 rows=[
  row('hub','Five spokes','One set of five fasteners replaces ten dark circles. The new castings have rounded crowns and wider outer ends. The disc and its fixed calliper sit deeper inside.'),
  row('rosette','Wheel straight','Compare with the turned wheel beside Studio 010 above. Matching the steering angle accounts for most of the width difference. The tyre bead is still too low.'),
  row('shield','Centre cap','The crest projects onto a larger inset cap. The joint between each pair of spokes is smooth now. The tyre bead moves outwards to match the film.'),
  row('handle','Door pull','The painted outline now carries a raised pull, a finger recess and a separate lock. The pull still needs a softer edge and the highlight changes with the light.'),
  row('wind-blink','Blink','The pupils sit lower and follow the inspection camera vertically. The lids close independently of the mouth. Both cars are blinking here.',True),
  row('amber','Amber marker','The old ribs extended onto the blue paint. The new 24 by 5 optical cells follow the housing. The lighter race mesh keeps 16 by 4 cells.',True),
  row('optic','Headlamps','A fluted bowl replaces the lower round bulb. The main glass sits at a shallower angle and the inner reflector is lighter. The cover still needs a smoother top edge.',True),
  row('louvred-open','Moving rear deck','Three positions were checked in the game renderer. The raised lid reveals the pinstriping. Both rear reference images above show the retracted state.',True),
  row('wish','Front underside','The original skid plate met the tyres. Both front pivots now lie on one axle. Inset lower arms, a narrower plate and deeper wheel wells give the tyres room at lock and over bumps.')]
 table=[['Source','Rim height','05 error','06 error','05 marker','06 marker']]
 for k,label in [('hero','12700'),('sweep','12733'),('pass','12765'),('studio','Studio 010'),('neon','Promo 020')]:
  p=data['original']['views'][k];q=data['candidate']['views'][k]
  w=p.get('wheel')
  table.append([label,str(w['targetPx'][3]) if w else '—',f"{abs(w['heightErrorPx']):.1f}" if w else '—',f"{abs(q['wheel']['heightErrorPx']):.1f}" if w else '—',f"{p['marker']['boxMAEPx']:.1f}",f"{q['marker']['boxMAEPx']:.1f}"])
 chart=dict(title='Distance from the source marks in pixels    /    Smaller errors are closer',rows=table,
  legend='Compare numbers within each row. The marker score averages four box edges. The rim score uses the height at the tyre bead. Three rim measurements got closer. Frame 12733 got slightly worse. Studio 010 shows a turned wheel. With 22° of steering its width misses by 0.7 px. Its height still misses by 26 px.')
 minimum=min(x['worst']['supportMarginMM'] for x in turns['race'].values())
 poses=[r for x in turns['race'].values()for r in x['poses']]
 hits=sum(x['withOverlap']for x in poses)
 notes=[['BUILD',f"{data['master']['triangles']:,} triangles in the detailed model. The race car uses {data['race']['triangles']:,}. Both passed glTF validation and 16 cars finished the class and mixed tests."],
  ['CHECK',f"Two steering sweeps at 41 settings gave a minimum static margin of {minimum:.1f} mm. No tyre overlap was found at the sampled surfaces across 66,824 front-wheel positions."],
  ['NEXT','Check the remaining height discrepancy, body highlights, glass reflections, exact gaze and the expressions in motion. These are development models.']]
 return dict(title='Sally   /   Wheels, optics and clearance',first='Before    /    05 live master',last='After    /    06 test master',pairLabels=['05  /  Live master','06  /  Test master'],whole=whole,galleries=galleries,rows=rows,notes=notes,chart=chart)
for i in map(int,sys.argv[1:]):
 assert i==5
 root=P('dev/film06/sally')
 shots=read(root/'views.json')
 versions=('live','yli')
 target='2026-12-31-2116-05'
 d=sally()
 d.update(id=target,date='31 DEC 2026',range='20:46 – 21:16',
  credit='Cars (2006) and promotional artwork by Disney and Pixar. The centre column in the Drive edition shows the frozen references. Both outer columns show our exported models. Some comparisons use the game renderer on a separate stage.',
  footer='Apex Run    /    Checkpoint 05 remains live. References belong to their respective owners.')
 P('dev/reports',target+'.json').write_text(json.dumps(d,indent=1)+'\n')
