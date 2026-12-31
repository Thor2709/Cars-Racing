"""Register downloaded photo candidates separately from selected evidence.

Run from apex with python refs/catalogue.py after photostudy.py. A documented
URL is an acquisition candidate. Only named observations describe the part
that might be useful. A source file cannot by itself validate an entire model.
"""
from pathlib import Path
import collections,csv,json,re
from qualify import initial,here,dest
subjects=['Boost','DJ','Wingo','Snot Rod','Lightning McQueen','Sally','Doc Hudson','The King','944 Turbo S','911 Turbo S 930','DB5','V8 Vantage 1977','V8 Vantage 2005','Vantage 2025','730d xDrive M Sport','V70 R P2','Commodore VF SS V Redline Sportwagon']
group_names={32:'press and secondary photography',35:'manufacturer and independent collections',36:'exterior, press and auction samples',37:'auction galleries and road test',39:'auction, UK press and German show collections',42:'publicity stills',43:'film frames',44:'film detail frames',47:'French publicity gallery',48:'character illustrations',51:'UK auction vehicle, illustration and press',52:'UK auction vehicle details',53:'additional film frames'}
which={8:'p1988b early944',9:'p1989 pr1989 p1987b',10:'launch5',11:'maker77 bolt aft77',12:'a66pc a66pe press43 aston43',14:'mSport g11uk g11iaa g11launch',15:'p2press p2vc v70auto',16:'vfr ssv1 ssv2 ssvfS ssvfS2 reviewVF'}
owner={v:k for k,V in which.items()for v in V.split()}
p2views={
 1:'high front three-quarter',2:'front three-quarter',3:'front three-quarter',4:'side facing left',5:'rear three-quarter',6:'high rear',7:'rear',
 8:'rear three-quarter',9:'side facing right',10:'front three-quarter',11:'front',12:'front',13:'front grille and chin',14:'near headlamp and hood',15:'opposite headlamp and hood',16:'lamp internals',17:'other lamp internals',18:'grille and R badge',19:'intake',20:'intake',21:'hood seams',22:'paint',23:'paint',24:'windscreen',
 31:'front overhang',32:'profile and front wheel',33:'front rim',34:'R wheel marking',35:'hub, brake caliper',36:'front arch',37:'tyre tread',38:'rear overhang',39:'rear wheel profile',40:'rear wheel angle',41:'rim and rotor',42:'rear tyre',43:'tread',44:'rear corner finish',45:'front finish',46:'lower door',
 47:'engine, diagonal',48:'engine bay with hood raised',49:'engine, head-on',50:'engine and inlet manifold',51:'R manifold embossing',52:'engine cover',57:'pulleys and auxiliary belt',59:'upper strut mounting',60:'opposite upper strut mounting',62:'bonnet insulation and struts',
 80:'cabin, RHD',81:'instruments and steering',82:'wheel',83:'wheel centre',84:'left wheel switches',85:'right wheel switches',101:'centre stack',107:'automatic selector',110:'cupholders',124:'pedals',126:'rear seat',142:'rear door moulding',147:'roof console',149:'sunroof',150:'sunroof open',153:'rear aperture',154:'cargo space',155:'underfloor compartment',156:'spare wheel recess',162:'tailgate inside',163:'rear left quarter',164:'rear right quarter',165:'tailgate script',166:'R AWD and lamp',167:'dual tailpipes',168:'exhaust barrel',169:'roof spoiler',170:'tailgate badge',171:'near side front overhang',172:'near side front wheel',173:'wheel',174:'R wheel inscription',175:'wheel centre',176:'brakes',177:'tyre',178:'tread',179:'rear arch',180:'rear rim',181:'rear rim',182:'sidewall',183:'tread',184:'fuel door'}
def filmposes():
 shots=collections.defaultdict(list)
 with (here/'film-checks.psv').open()as f:
  for q in csv.DictReader(f,delimiter='|'):
   k=q.pop('photo')+'.jpg'
   q['slot']=int(q['slot'])
   assert q['slot'] in range(8)
   shots[k].append(q)
 return shots
def select(n,row,poses):
 p=row['photo'];z=p.split('-')[0];num=int(p.rsplit('-',1)[1].split('.')[0])
 grouping='review';slots=[];view='awaiting visual review';limit='Confirm year, trim, ride height and visible part before use.'
 if p in poses:
  slots=sorted({q['slot']for q in poses[p]})
  view=' / '.join(dict.fromkeys(q['pose']for q in poses[p]))
  limit='See notes for each visible subject. Repeated frames do not count as new angles.'
  grouping='observed'
 elif z in owner:
  slots=[owner[z]]
  if z in ('press43','pr1989','p1987b','p1989','a66pe','a66pc','vfr','ssv1','ssv2','ssvfS','ssvfS2','g11iaa','g11launch','g11uk','mSport','early944','aft77'):
   grouping='related'
   limit='Model year, market, transmission or appearance may differ. Confirm any shared part independently.'
  if z=='p1988b':limit='Silver Rose car. Do not transfer paint colour, decals or every market-specific feature.'
  if z=='p2vc':
   grouping='detail'if num>=13 else 'observed'
   view=p2views.get(num,'exterior mirror'if 26<=num<=29 else 'cabin detail')
   limit='Single dark-blue 2004 UK right-hand-drive automatic car. Confirm standard suspension, wheels and market equipment. Do not reproduce its registration.'
  if z=='reviewVF':
   view='2016 wagon road test'
   limit='Check Series II trim. The original image is below Full HD.'
  if z=='v70auto':
   view=['front moving','rear moving','tilted front','side profile','nose detail','dashboard','cutaway'][num]
   limit='Early press vehicle. Confirm details against stationary 2004 shots.'
 elif z=='character':
  slots=[num]
  view='isolated character artwork'
  grouping='supplementary'
  limit='Small secondary source. Similar studies may have appeared earlier. Use for identification only.'
 elif z=='disney7' or p=='promo06-019.jpg':
  view='different livery or later production';grouping='excluded'
  limit='Do not treat alternate blue Lightning McQueen artwork as The King.'
 else:
  grouping='unassigned'
  limit='Gallery item without a selected detail or vehicle. Do not use as model evidence.'
 return dict(row,group=n,subject=' & '.join(subjects[v] for v in slots) or 'Unassigned',slots=slots,status=grouping,view=view,restriction=limit)
def safe(n):
 names={q.split(' ',1)[0].split('/')[-1]for q in(here/f'motor{n}').read_text().splitlines()}
 for r in json.loads((here/'parsed'/f'photo{n}.json').read_text()):
  if r['photo']in names:yield r
def main():
 rows=list(initial())
 poses=filmposes()
 for n in group_names:
  for row in safe(n):rows.append(select(n,row,poses))
 byname={}
 digests={}
 for r in rows:
  assert r['photo']not in byname,r['photo']
  if r['photo']in poses:r['observations']=poses[r['photo']]
  if r['sha256']in digests:
   r['sameBytesAs']=digests[r['sha256']]
  else:digests[r['sha256']]=r['photo']
  byname[r['photo']]=r
 assert set(poses)<=set(byname),sorted(set(poses)-set(byname))
 counts=dict(files=len(rows),distinctContent=len(digests),largerThanHD=sum(q['width']>1920 and q['height']>1080 for q in rows),atLeastUHD=sum(q['width']>=3840 and q['height']>=2160 for q in rows),filesWithFilmNotes=len(poses),filmObservations=sum(map(len,poses.values())),byStatus=dict(collections.Counter(q['status']for q in rows)))
 register=dict(scope='Reference search for 17 vehicles. Counts include unsuitable photos, related trims and repeated angles. File resolution includes the background. Refer to subject-specific notes before drawing conclusions. No redistribution rights are implied.',counts=counts,roster=subjects,photos=rows)
 (dest/'ReferenceLibrary.json').write_text(json.dumps(register,ensure_ascii=False,indent=1)+'\n')
 print(json.dumps(counts))
if __name__=='__main__':main()
