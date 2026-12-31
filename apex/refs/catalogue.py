"""Register downloaded photo candidates separately from selected evidence.

Run from apex with python refs/catalogue.py after photostudy.py. A documented
URL is an acquisition candidate. Only named observations describe the part
that might be useful. A source file cannot by itself validate an entire model.
"""
from pathlib import Path
import collections,csv,json,re
from qualify import initial,here,dest
subjects=['Boost','DJ','Wingo','Snot Rod','Lightning McQueen','Sally','Doc Hudson','The King','944 Turbo S','911 Turbo S 930','DB5','V8 Vantage 1977','V8 Vantage 2005','Vantage 2025','730d xDrive M Sport','V70 R P2','Commodore VF SS V Redline Sportwagon']
group_names={32:'press and secondary photography',35:'manufacturer and independent collections',36:'exterior, press and auction samples',37:'auction galleries and road test',39:'auction, UK press and German show collections',42:'publicity stills',43:'film frames',44:'film detail frames',47:'French publicity gallery',48:'character illustrations',51:'UK auction vehicle, illustration and press',52:'UK auction vehicle details',53:'additional film frames',55:'Holden Redline sedans, shared equipment',57:'Redline lights, bay, hinges and trim',62:'NZ Holden test vehicles',64:'Australian VF II launch photography'}
which={8:'p1988b early944',9:'p1989 pr1989 p1987b',10:'launch5',11:'maker77 bolt aft77',12:'a66pc a66pe press43 aston43',14:'mSport g11uk g11iaa g11launch',15:'p2press p2vc v70auto',16:'vfr ssv1 ssv2 ssvfS ssvfS2 reviewVF ssvauto ssvman vf16cat vfNZ465 vfNZ744 vfAU402 vfAU234 vfAU158 vfAU253'}
import porsche_views
group_names.update({74:'944 Turbo S, 1988 US',76:'Two 944 and 930 related models and three other 930s',78:'Porsche gallery detail and mechanical assemblies'})
which[8]+=' p44rose m30new'
which[9]+=' le89 pr88r pr87l pr89r'
import aston_views
group_names.update({91:'Gooding, manual V8 and 3995 cc DB5',81:'DB5 and 1977 V8 Vantage, whole vehicles',84:'Works and RS Williams, external checks',85:'DB5 and 1977 details, hardware and cabin',88:'DB5 press, restoration, V8 Vantage production car'})
which[10]+=' db63 db64 db65 dbworks rdb64 rdb65 db60th dbpress dbrest good65'
which[11]+=' dbbolt vb77 good77'
import vantage_views
group_names.update({93:'Early UK 4.3, 2024 dealer and press views',94:'4.3 details',95:'Current coupe and component views',97:'Australian 4.3 and Dubai coupe'})
which[12]+=' av2005 bm05 avnsw'
which[13]='bm24 avpress1 avpress2 avpress3 avpress4 avmaker dubai25'
import bmw_views
group_names.update({99:'G11 trim and lighting, European xDrive cars',101:'G11 walkarounds and cabin selection',102:'G11 detail, trim and B57'})
which[14]+=' '+' '.join(z for z in bmw_views.limits if z not in which[14].split())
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
ssvauto={
 0:'Front three-quarter',1:'Head-on',2:'Front three-quarter',3:'Side left',4:'Rear three-quarter',5:'Rear',6:'Opposite rear',7:'Side right',8:'Low front quarter',
 9:'Grille and bumper',10:'Headlight, top grille',11:'Opposite grille side, LS3 script',12:'Lower lamp strip and aperture',
 13:'Headlight, right',14:'Centre grille and emblem',15:'Headlight and LS3 script',16:'Headlight, left',17:'Lower lamp strip, chrome return',18:'Lower aperture, nose',19:'Bonnet vents, both',
 20:'Bonnet and shoulder',21:'Vent detail',22:'Windscreen lower corner',24:'Front three-quarter',25:'Front wheel, arch and vents',26:'Sedan tail lamp and flank',
 27:'Sedan exhaust and boot spoiler',28:'Rear fascia',35:'Sedan rear lamp',42:'Rear window',49:'Rear corner and wheel',56:'Door and badge',63:'Door pillars and mirror',
 64:'Rear rim',65:'Front rim, side vent',66:'Opposite front corner',67:'Front door and mirror',68:'Rear door, wheel and brake',69:'Front vent, mirror, corner',70:'Wheel and vent',
 77:'Five-spoke wheel and Brembo script',84:'Rear wheel',91:'Front wheel',98:'Brake detail',105:'Tyre detail',112:'Dash and seat',119:'Glovebox and trim',
 126:'Gauges',133:'Pedals',140:'Selector',147:'Rear cabin',154:'Rear bench',161:'Rear bench, headrests',168:'Driver seat',175:'Sill',182:'Door handle',189:'Rear door',196:'Window switch',197:'Door controls',198:'Speaker grille',199:'Door jamb',200:'Door sill',
 202:'LS3 full bay, elevated',203:'LS3 through open hood, nose latch',204:'Engine cover ribs, V8 relief',
 205:'Engine cover in perspective',206:'Suspension tower and brake reservoir',207:'Opposite angle on brake lines',
 208:'Electrical box and cap',209:'Front housing and yellow cap',210:'Radiator cap and latch',211:'Accessory pulley, front',
 212:'Belt and idler behind intake',213:'Resonator, ribbed duct',214:'Filter box and cold air inlet',215:'Blue cap and radiator',216:'Radiator and left support',224:'Underside and sill',231:'Exhaust tips and rear silencer'}
ssvman={
 0:'Front three-quarter right',1:'Head-on',2:'Front three-quarter left',3:'Side, facing right',4:'Rear three-quarter',5:'Rear',6:'Rear three-quarter',7:'Side facing left',8:'Front and bonnet',
 9:'Grille and lamp housings',10:'Projector and inner lens',11:'Opposite headlamp',12:'Wheel arch and blade',13:'Grille mesh and chin',14:'LS3 script',
 15:'Bonnet vent',16:'Other bonnet vent',17:'Rear lens',18:'Rear lens',19:'Rear spoiler',20:'Dual pipe termination',21:'Other exhaust tips',22:'Mirror cap',23:'Mirror glass',24:'Mirror base',
 33:'Door handle',44:'Gear lever',55:'Air conditioning',66:'Rear seats',77:'Speaker',88:'Door latch',99:'Front door',110:'Boot interior',112:'Boot sill',113:'Boot hinge',114:'Opposite boot hinge',
 115:'Wide LS3 engine compartment',116:'V8 relief',117:'Filler cap',118:'Hydraulics',119:'Brake reservoir and tower',120:'Jump post',121:'Yellow cap and fuse box',122:'Electrical box',
 123:'Radiator and washer',124:'Support label',125:'Bonnet striker',126:'Latch',128:'Bonnet raised, gas spring and tower',129:'Spring on opposite side',130:'Bonnet hinge',131:'Pivot and spring',132:'Bonnet hinge, upper',143:'Underside'}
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
  if z in bmw_views.limits:grouping,view,limit=bmw_views.classify(z,num)
  if z in vantage_views.limits:grouping,view,limit=vantage_views.classify(z,num)
  if z in aston_views.limits:grouping,view,limit=aston_views.classify(z,num)
  if z in porsche_views.limits:grouping,view,limit=porsche_views.classify(z,num)
  if z=='p1988b':limit='Silver Rose car. Do not transfer paint colour, decals or every market-specific feature.'
  if z=='p2vc':
   grouping='detail'if num>=13 else 'observed'
   view=p2views.get(num,'exterior mirror'if 26<=num<=29 else 'cabin detail')
   limit='Single dark-blue 2004 UK right-hand-drive automatic car. Confirm standard suspension, wheels and market equipment. Do not reproduce its registration.'
  if z=='reviewVF':
   view={1:'Right front full wagon',3:'Right rear full wagon',5:'V8, brake modulator, yellow dipstick',7:'Brembo detail'}[num]
   grouping='observed' if num<5 else 'related'
   limit='2016 wagon road test. Below Full HD. Do not infer paint colour from shadow.' if num<5 else 'Inset detail, trim shared across body styles. Photo subject may differ from the road test.'
   if num==5:limit+=' Same photograph as vfAU253-004. Count once.'
  if z in ('ssvauto','ssvman'):
   view=(ssvauto if z=='ssvauto'else ssvman)[num]
   grouping='related'
   limit=('2017 automatic, black.' if z=='ssvauto'else '2016 manual, blue.')+' VF II Redline sedan. Use only shared equipment after cross-check. No wagon roof, doors aft of B pillar, hatch, rear suspension or taillamp evidence.'
  if z=='vf16cat' or z.startswith(('vfNZ','vfAU')):
   grouping='related'
   limit='Confirm body style and detail in a separate view. Do not use a sedan roof, tail, tray or boot to define the wagon.'
   view='VF II sedan, trim or press view'
   if z=='vf16cat':view='Small catalogue frontal view'
   if z=='vfNZ465':view={0:'Red sedan, moving',4:'Hood at sunset',5:'Sedan rear',6:'Sedan on road',7:'Wheel',11:'Red front lamp and lower chrome',13:'Tail and exhaust'}[num]
   if z=='vfNZ744':view='Green sedan, '+({5:'dash and wheel',6:'tachometer',7:'seat',12:'auto selector',13:'tachometer and trim',14:'display',16:'comfort switches',17:'gearchange paddle',18:'brake calliper and rim',19:'trim stitching',20:'SS script',21:'side vent',24:'boot badge',27:'wheel and tyre'}.get(num,'whole exterior'))
   if z=='vfAU253' and num==4:
    view='LS3 cover and dipstick'
    limit='Same photo as reviewVF-005. Wider frame, a shared detail only.'
   if z=='vfAU234' and num==8:view='LS3 bay, angled'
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
