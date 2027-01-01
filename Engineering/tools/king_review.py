"""The King comparison for the 22:16 update.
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
def superbird():
 data=read('docs/KingMeasurement.json')
 turns=read('docs/KingSteering.json')
 coverage=read('docs/KingCoverage.json')
 laps=read('docs/KingLaps06.json')
 assert len(laps['laps'])==2 and all(len(d['seconds'])==8 for d in laps['laps'])
 whole=[line('front left port roof','Front quarter, left side, rear quarter and roof'),
        line('nose right wide rear','Front, right side, opposite rear quarter and tail')]
 galleries=[
  dict(heading='01    Overall fit    /    Review the windscreen, tyre height, wing and nose projection',items=[
   shot('station','Straight on, neutral mouth    /    Promo 067'),
   shot('stripe','High view at the line    /    Promo 016'),
   shot('overtake','Near side at speed    /    Promo 015'),
   shot('limelight','Sill and wing    /    Frame 01433')]),
  dict(heading='02    Lettering and trim    /    Same camera for the old and revised surfaces',items=[
   shot('number','White 43 and shadow    /    Frame 00370'),
   shot('handlebar','Riveted plate and round lock    /    Frame 00370'),
   shot('capfuel','Filler across the C    /    Frame 00392'),
   shot('scripts','Rear script, 43s and reflector    /    Frame 01429')]),
  dict(heading='03    Details at wheel height    /    The racing shots contain motion blur',items=[
   shot('garage','Dish, tread lettering and side profile    /    01374'),
   shot('markings','Fender strip and blister    /    Frame 01367'),
   shot('spindle','Projecting cap    /    Promo 066'),
   shot('othercap','Door and arch in the shadows    /    01438')]),
  dict(heading='04    Nose and expression    /    The body should still read correctly at a distance',items=[
   shot('interview','Asymmetric smile reference    /    01267'),
   shot('scrum','Nose and hood from the side    /    Promo 053'),
   shot('symbol','Hood outline and type    /    Promo 005'),
   shot('dual','Twin small numerals    /    Promo 067')])]
 rows=[
  row('door','Driver-side panel','Moved the 3 away from the plate. Look at the cut in the right lobe, the thickness of the 4 and the shadow beneath the lower edge.'),
  row('altcover','Stamped trim','The small riveted cover and circular lock now sit on the curved door. The return of the recessed panel needs a softer corner.'),
  row('sticks','Piston Cup strip','Early tests lost the beginning of the word Piston. Each strip now follows the final painted surface. Some tiny text and colours still rely on inference.'),
  row('altcap-day','Formed steel','New barrel and raised centre cap, five stud ends and a separate valve stem. The tyre lettering uses the stopped-car view to avoid baking in motion blur.',True),
  row('step','Side exhausts','The visible outlets have a darker finish and a different angle. The duplicate exhaust and axle geometry below the body has been removed.'),
  row('grin-smile','Expression in Three.js','Shorter resting slit, no white tooth strip and a separate asymmetric smile. The two faces use identical game commands.',True),
  row('eyes-blink','Blink in Three.js','Revised iris spacing, upper edge and centre notch. The animated lid must still cover the iris when fully closed.',True),
  row('rear-brake','Passive reflector','The narrow red strip above the segmented bumper reflects incident light. No powered headlamps, brake lamps or exhaust flames were inferred for this racing trim.',True),
  row('front','Body and stance','The fenders now clear the front tyres under the tested suspension loads. The softer finish, duct lips and thinner stripe alter how light travels along the shoulders.')]
 table=[['Feature','Marks','05 median','06 median','Closer','Farther or tied']]
 for v in data['scores']:
  a,b=v['medianPx']
  table.append([v['feature'],str(v['count']),f"{a:.1f} px",f"{b:.1f} px",str(v['nearer']),str(v['count']-v['nearer'])])
 chart=dict(title='Where the markings landed    /    Distance from reference in native pixels',rows=table,
  legend='Compare within each row. All 19 door samples moved closer. Both small nose marks moved farther away in the high finish view. Estimated camera fits carry their own error. These are graphic placement checks, separate from body shape, material accuracy and motion.')
 minimum=min(x['worst']['supportMarginMM'] for x in turns['race'].values())
 total=sum(x['ticks']for x in coverage)
 assert not any(x['inconclusive']for x in coverage)
 notes=[['BUILD',f"{data['master']['triangles']:,} triangles in the master and {data['race']['triangles']:,} in the race file. Both passed validation. All 16 entries finished the two lap tests."],
  ['CHECK',f"41 steer inputs per front wheel. Worst static margin changed from −47.9 mm to +{minimum:.1f} mm. Checked {total:,} moving wheel positions on sampled surfaces, including 34 direct retests."],
  ['NEXT','Check the shift of the nose digits from above, rear lettering, shadow depth, wing rake, steel reflections and shoulder height. A separate 16-race test recorded repeated car contacts despite zero barrier hits. Improve following distance.']]
 return dict(title='The King   /   43, pressed steel and trim',first='Before    /    05 live master',last='After    /    06 test master',pairLabels=['05  /  Live master','06  /  Test master'],whole=whole,galleries=galleries,rows=rows,notes=notes,chart=chart)
for i in map(int,sys.argv[1:]):
 assert i==7
 root=P('dev/film06/king')
 shots=read(root/'views.json')
 versions=('live','kg')
 target='2026-12-31-2216-07'
 d=superbird()
 d.update(id=target,date='31 DEC 2026',range='21:46 – 22:16',
  credit='Cars (2006) and promotional artwork by Disney and Pixar. The private edition includes the film reference between each pair of models. Studio renderings use fixed light and pose. Lighting and expression checks use Three.js.',
  footer='Apex Run    /    Checkpoint 05 remains live. References belong to their respective owners.')
 P('dev/reports',target+'.json').write_text(json.dumps(d,indent=1)+'\n')
