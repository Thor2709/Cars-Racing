"""Lightning McQueen comparison for the 20:46 update.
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
def mcqueen():
 data=read('docs/McQueenMeasurement.json')
 whole=[line('front left port roof','Front quarter, left side, rear quarter and roof'),
        line('nose right wide rear','Front, right side, opposite rear quarter and tail')]
 galleries=[
  dict(heading='01    Original race trim    /    Where the rear fit improved and where it slipped',items=[
   shot('chase-day','Straight rear    /    Promo 068',True),
   shot('start-day','Opening lap    /    Frame 420',True),
   shot('turn','Banked turn    /    Promo 072'),
   shot('lap','Tail too low    /    Promo 071')]),
  dict(heading='02    The face and front wheels    /    Same camera on the two exports',items=[
   shot('teeth','Toothy grin    /    Frame 1276'),
   shot('haul-brake','Concentration    /    Promo 070',True),
   shot('stud-day','Wheel vents    /    Frame 1394',True),
   shot('vent','Exhaust ports    /    Frame 1394')]),
  dict(heading='03    Rear details    /    Printed lights, painted panels and the exposed pan',items=[
   shot('cap','Clear insert    /    Promo 068'),
   shot('stays','Five stays    /    Frame 420'),
   shot('yellow-day','Bumper lettering    /    Frame 420',True),
   shot('sidefill','Fuel filler    /    Promo 071')])]
 rows=[
  row('visor','Windshield','The blue irises sit lower. A stepped, flatter lid meets the centre seam. The new eye control looks up in the garage and responds to braking on track.'),
  row('hed','Printed nose','The retaining clips stay in place. The 95 graphic on the printed headlamp is larger and follows a shallower angle.'),
  row('sidewall','Pressed wheel','The new red centre has eight rounded openings, five dark nuts and an inset gold line. The stationary calliper now clears the spinning dish.'),
  row('rearpipe','Side exits','Both oval openings remain visible below the lightning bolt. Rolled lips, dark bores and a small heat shield join the sill.'),
  row('arc','Tail panel','The wing sits lower and the five stays are farther apart. The clear panels move with the body. The race car keeps printed lamps and no added beam.'),
  row('bay','Pan and cradle','Three straps now wrap the exposed pan. The diagonal supports sit inboard of the tyres. Compare the opening with frame 420 above.')]
 sweep=read('docs/McQueenHeight.json')['minimum']['meanErrorPx']
 table=[['Source','Marks','05 live','06 test','Change','86% drop']]
 for label,key in [('Promo 068','straight'),('420','opening'),('Promo 072','bank'),('Promo 049','pass'),('1394','stage'),('Promo 042','trail'),('Promo 071','graphic')]:
  q=data['summary'][key];a=q['before']['meanPx'];b=q['after']['meanPx']
  table.append([label,str(q['points']),f'{a:.2f}',f'{b:.2f}',f'{b-a:+.2f}',f'{sweep[key]:.2f}' if key in sweep else '—'])
 chart=dict(title='Distance to marked points in each original image    /    Lower is closer',rows=table,
  legend='Each row uses pixels in that original source. Across 121 marked positions, compare within a row. The last column tests a smaller drop of the tail. It helped three angles and made three worse. Camera and pitch remain uncertain.')
 notes=[['BUILD','336,333 triangles on the master and 186,424 on the race car. Both passed glTF validation. The 05 version is still live.'],
  ['CHECK','The smallest axial gap between the calliper and wheel face was 17.9 model millimetres. All 16 starters finished the two lap tests.'],
  ['NEXT','In promo 071 the tail sits too low. Only 451 of 31,827 sampled poses improved on 05 here. Check the rear glass, wing height and camera together.']]
 return dict(title='Lightning McQueen   /   Race trim',first='Before    /    05 live master',last='After    /    06 test master',pairLabels=['05  /  Live master','06  /  Test master'],whole=whole,galleries=galleries,rows=rows,notes=notes,chart=chart)
for i in map(int,sys.argv[1:]):
 assert i==4
 root=P('dev/film06/mcqueen')
 shots=read(root/'views.json')
 versions=('live','mc')
 target='2026-12-31-2046-04'
 d=mcqueen()
 d.update(id=target,date='31 DEC 2026',range='20:16 – 20:46',
  credit='Cars (2006) and promotional artwork by Disney and Pixar. The centre column in the Drive edition shows the frozen references. Both outer columns show our exported models. Some comparisons use the game renderer on a separate stage.',
  footer='Apex Run    /    Checkpoint 05 remains live. References belong to their respective owners.')
 P('dev/reports',target+'.json').write_text(json.dumps(d,indent=1)+'\n')
