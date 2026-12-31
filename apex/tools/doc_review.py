"""Doc Hudson comparison for the 21:46 update.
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
def hudson():
 data=read('docs/DocMeasurement.json')
 turns=read('docs/DocSteering.json')
 coverage=read('docs/DocCoverage.json')
 laps=read('docs/DocLaps06.json')
 assert len(laps['laps'])==2 and all(len(d['seconds'])==8 for d in laps['laps'])
 whole=[line('front left port roof','Front quarter, left side, rear quarter and roof'),
        line('nose right wide rear','Front, right side, opposite rear quarter and tail')]
 galleries=[
  dict(heading='01    Five camera fits    /    Including the dirt-track expression and the parked car',items=[
   shot('turnstation','Chrome wheels at steering lock    /    French 033'),
   shot('still','Closed mouth    /    Promo 013'),
   shot('turnrun','Beside the number 95    /    Promo 001'),
   shot('dusk','Red wheels in the last light    /    Studio 015')]),
  dict(heading='02    Plated trim    /    Compare the feet of the V and the narrower inner arch',items=[
   shot('grille','Grille and closed mouth    /    Promo 013'),
   shot('medal','Enamel and relief    /    Promo 075'),
   shot('flute','Nine ridges and a central stud    /    075'),
   shot('glint','Sealed beam    /    Promo 013')]),
  dict(heading='03    From the fenders to the windows    /    Check tyre height and the side marker',items=[
   shot('turnwheel','Wheel and hubcap    /    French 033'),
   shot('plaque','Hornet script    /    French 033'),
   shot('vane','Open hood ornament    /    Promo 075'),
   shot('lid','Lower eyelids and split windshield    /    075')])]
 rows=[
  row('bow','Swept grille','The replacement arch and braces sit in front of a dark opening. The old teeth-like vertical ribs are gone. Look closely where the two braces meet the crest.'),
  row('seal','Cloisonné','The crest has a bright rim and a curved red face. A narrow white point divides the lettering. The tiny charges are inferred from the available pixels.'),
  row('face-smile','Moving bumper','Same smile command, rendered in Three.js. A separate steel return behind the bumper covers the chassis. The mouth and eyelids still need motion references.',True),
  row('screen-blink','Blink and gaze','New lower lids, less reflective upper lids and smaller catchlights. Check the split at the centre in both the open and closed positions.',True),
  row('hub','Chrome wheel','Four pressed rings surround a small three-sided hub badge. A blue rim band separates the metal from the cream tyre. The new arch gives the tyre room to rise.'),
  row('circuit','Red wheel','The alternate red steel wheel loses its spurious pale lettering. The tyre test covers both sets. The side medallion now has a raised body and legible type.'),
  row('nose','Lighting at night','The headlamps now illuminate across their full diameter. A separate daylight pass checks the front glass with the filaments off.',True),
  row('fab','Fabulous variant','The number and door lettering still attach to the moving body. This is a fit check. None of the five references shows a full broadside with this lettering.'),
  row('pit','Headset variant','Rechecked the radio and red-wheel configuration with the new nose and fenders. The full rear, pit equipment and roof still lack matched source views.')]
 table=[['Feature','Marks','05 median','06 median','Closer','Farther or tied']]
 for v in data['scores']:
  k=v['feature']
  name={'crest':'Crest','foot':'Brace feet','tip':'Upper joint','bar':'Lower rail','inset':'Small lamps','arc':'Arc centre','arch':'Arc feet','mast':'Hood V','hornet':'Side badge','chin':'Bumper'}[k]
  a,b=v['medianPx']
  table.append([name,str(v['count']),f"{a:.1f} px",f"{b:.1f} px",str(v['nearer']),str(v['count']-v['nearer'])])
 chart=dict(title='Projected landmark error    /    Smaller is closer to the measured source position',rows=table,
  legend='Native image pixels pooled within a feature. Compare within each row. The arc centre has one larger miss. A 26° turn brings the parked wheel width within 1 px, with a remaining height error near 15 px. These checks measure placement. They cannot establish a complete likeness.')
 minimum=min(x['worst']['supportMarginMM'] for x in turns['race'].values())
 total=sum(x['ticks']for x in coverage)
 assert not any(x['inconclusive']for x in coverage)
 notes=[['BUILD',f"{data['master']['triangles']:,} triangles including alternate equipment. The race file has {data['race']['triangles']:,}. Both passed validation. All 16 entries finished the two lap tests."],
  ['CHECK',f"Both wheel sets at 41 steering settings. The worst static margin on the race model went from about −46 mm to +{minimum:.1f} mm. Checked {total:,} moving wheel positions on sampled surfaces."],
  ['NEXT','The side crease is still too sharp. Refine the height of the cabin, glass tint, reflections, bonnet seam and front wheel placement. No matched rear or overhead image is available.']]
 return dict(title='Doc Hudson   /   Grille, lamps and wheels',first='Before    /    05 live master',last='After    /    06 test master',pairLabels=['05  /  Live master','06  /  Test master'],whole=whole,galleries=galleries,rows=rows,notes=notes,chart=chart)
for i in map(int,sys.argv[1:]):
 assert i==6
 root=P('dev/film06/doc')
 shots=read(root/'views.json')
 versions=('live','dh')
 target='2026-12-31-2146-06'
 d=hudson()
 d.update(id=target,date='31 DEC 2026',range='21:16 – 21:46',
  credit='Cars (2006) and promotional artwork by Disney and Pixar. The centre column in the Drive edition shows the frozen references. The outer columns show our models under fixed lighting. The night and expression tests use Three.js.',
  footer='Apex Run    /    Checkpoint 05 remains live. References belong to their respective owners.')
 P('dev/reports',target+'.json').write_text(json.dumps(d,indent=1)+'\n')
