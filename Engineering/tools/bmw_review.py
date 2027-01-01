from pathlib import Path as P
import json,numpy as np,sys
sys.path.insert(0,'road')
from bmw_detail import details
def get(p):return json.loads(P(p).read_text())
root=P('dev/road05')
for i in [14]:
 tag='2026-12-31-1816-%02d'%i
 def folder(s):return root/s/str(i)
 def triple(s,region,label):
  p=folder(s);lens=get('road/'+s+'-lenses.json')[str(i)]
  c0=lens['camera']
  if region in get(p/'framing.json'):
   c1=get(p/'framing.json')[region]
   sc=c1[4]/c0[4]
   left=c1[7]-c0[7]*sc;top=c1[8]-c0[8]*sc
  else:
   _,_,x,y,w=next(a for a in details[i]if a[0]==s and a[1]==region)
   sc=500/w;left=250-x*sc;top=150-y*sc
  return [str(p/('after-'+region+'.jpg')),str(p/('revB-'+region+'.jpg')),sc*160,left/5,top/3,str(p/'ref.jpg'),label+'   /   '+s.upper()]

 data=get('docs/BMWOpenings.json')['views']
 def shot(k,label,region='car'):return triple('bm'+k,region,label)
 def overlap(s,tag):return s['trials'][0][tag]['iou']
 def trace(k,name,caption):
  return [str(folder('bm'+k)/(key+'-panes.png'))for key in ('live','trial')]+[name,caption]
 def light(a,b,name,caption):
  return [str(folder('bm'+k)/'lights.png')for k in (a,b)]+[name,caption]
 galleries=[
  dict(heading='01    Full car    /    London and two parked xDrive cars',items=[
   shot('c','London · front three-quarter'),shot('r','Left side · nose left'),shot('s','Right side · nose right'),shot('i','Low rear three-quarter'),shot('m','August 2016 · rear'),shot('l','August 2016 · front')]),
  dict(heading='02    New bodywork    /    Separate glass, seals and pillar caps',items=[
   shot('s','Roof, posts and beltline','glass'),shot('s','Rear door divider','quarter'),shot('r','Mirror and window base','mirror'),shot('u','Wide rear windscreen','glass')]),
  dict(heading='03    More viewpoints    /    Four more ends and eleven side or corner views',compact=True,items=[
   shot(k,label)for k,label in zip('abdefghjknopqtu',['London left','London right','Rear quarter','Garage','Head-on','Rear','Front, low','White, left','White, rear left','White, right','White, rear right','Studio left','Studio right','Blue, front','Blue, rear'])]),
  dict(heading='04    Inspection    /    Lighting, trim, wheel and exhaust still on the work list',compact=True,items=[
   shot('l','Twin kidneys','grille'),shot('t','Headlamp','lamp'),shot('l','Intake and fog','intake'),shot('u','Tail light','rear'),shot('m','Exhaust','outlet'),shot('j','Air Breather','breather'),shot('j','Wheel','wheel'),shot('g','Long rear view','screen')])]
 rows=[
  trace('r','Profile   /   83.1% to 88.6%','Cyan traces the photograph. Amber follows the glass mesh. The black strip used to sit over a continuous panel. The new divider has its own metal return and seals.'),
  trace('m','2016 rear   /   73.7% to 91.7%','The wider window follows the roof surface. The side posts, rear deck and heater lines meet a larger opening. All three primary rear views improved.'),
  trace('k','Unresolved   /   81.7% to 73.5%','The side glass shifts toward the tail in this close view. Check its curvature and the camera model. The opposite rear quarter also loses one percentage point.'),
  light('f','l','05 lamps   /   Moving and parked','The lower light strips are too short in all 27 camera trials. The main lamp widths are closer. Check their internal guides before changing the mouldings.'),
  light('g','u','05 tail   /   Moving and parked','The rear clusters are too narrow. The bumper reflectors are too wide. The exhaust height varies with the camera estimate. Cyan marks the photo and amber marks the mesh.')]
 table=[['View','05 glass','06 glass','Change','Better fits','05 area','06 area']]
 all_views={}
 for s in data:
  k=s['study'][-1];v=s['trials']
  a,b=[overlap(s,t)*100 for t in ('live','trial')]
  dif=b-a
  better=sum(t['trial']['iou']>t['live']['iou']for t in v)
  item=[s['study'].upper()+'  ·  '+s['region'],f'{a:.1f}%',f'{b:.1f}%',f'{dif:+.1f} pp',str(better)+' / '+str(len(v))]+[f"{v[0][k]['area']*100:.1f}%"for k in ('live','trial')]
  all_views[k]=item
 for k in 'abepqrscdhijknofltgmu':table.append(all_views[k])
 assert len(table)==22
 chart=dict(title='05 and 06    /    Glass overlap against each marked photograph',rows=table,legend='Overlap is the shared area divided by the union. Area is the mesh area as a percentage of the marked glass area. Better fits counts the camera trials that favour 06. The 114 trials reuse 21 views. There are no measured camera intrinsics. The three front windscreens are unchanged.')
 notes=[['REFERENCES','259 photos added. 34 meet or exceed 3,840 × 2,160 pixels. Checked 82,215 pairs across all 406 BMW files. Similar shots remain linked for manual checking.'],
        ['BODY','Two physical builds. The second has eight glass sections and 3,012 checked seal edges. All seven profiles improved. Mean side overlap rose from 73.4% to 76.9%.'],
        ['NEXT','Check both rear quarters, the thick front post, mirror base and door cuts. Refine rear lamps, lower strips and reflectors. Recheck at race distance before release.']]
 d=dict(id=tag,title='BMW 730d xDrive   /   Recutting the glass',date='31 DEC 2026',range='17:46 – 18:16',
   first='Before    /    05 live master',last='After    /    06 second test body',pairLabels=['05  /  Live master','06  /  Test body'],
   galleries=galleries,rows=rows,chart=chart,notes=notes,
   credit='BimmerToday London press set and AutoScout24 listings for August 2016, November 2015 and January 2017. Related cars differ in trim, colour, tyres and suspension position. Photograph IDs and assumptions are in the BMW study.',
   footer='Working comparison   /   Rendered from the actual 05 and 06 master meshes. Checkpoint 05 remains live. Photo rights stay with each creator.')
 P('dev/reports',tag+'.json').write_text(json.dumps(d,indent=1)+'\n')
