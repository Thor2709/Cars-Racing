"""New reference library, separate from the older shape measurements.
Record a visual triage of the first 195 downloads and reproducible source IDs.
Images and thumbnails stay in the local review cache. Distribute the index only.
"""
from pathlib import Path
import json,collections,sys,datetime
here=Path(__file__).resolve().parent
dest=here.parent/'docs'
def classify(row):
 tag=row['photo'].rsplit('.',1)[0]
 prefix,idx=tag.rsplit('-',1)
 k=int(idx)
 def mark(id,view,state='review',restriction='Check model year, market and equipment'):
  return dict(subject=id,view=view,status=state,restriction=restriction)
 if prefix=='studio':
  if k in (2,3,10,11,15):
   return mark({2:'McQueen',3:'McQueen',10:'Sally',11:'Sally and McQueen',15:'Doc Hudson'}[k],{2:'publicity, cropped front',3:'film, front three-quarter',10:'publicity, front three-quarter',11:'film, pair from front',15:'film, front three-quarter'}[k],'appearance','Native width 1500. Compare proportions and lighting only where visible')
  return mark('Cars','concept or production artwork','excluded','Outside the final model requirement')
 if prefix=='test13':
  view={4:'interior, seat, wheel',8:'rear, high angle',10:'front three-quarter, studio',90:'front three-quarter',91:'side, panning',92:'front three-quarter',93:'front three-quarter',94:'side three-quarter',95:'rear, elevated',96:'front, elevated',97:'interior, wheel, seat and pedals',98:'side, tyre smoke',99:'low three-quarter',100:'centre console, display, switches',101:'front, low',102:'front, low three-quarter',104:'rear, high angle',105:'rear, low angle',106:'front',107:'side',108:'distant front',109:'rear three-quarter',110:'rear lamp, bumper, exhaust and diffuser',111:'lower carbon trim',112:'mirror, carbon cap and base',113:'tail, diffuser and exhaust',114:'engine, intake, strut brace',115:'engine, front trim, ducts',116:'seats and belt outlet',117:'boot and folded shelf'}[k]
  return mark('Vantage 2025',view,'detail'if k>=110 or k in (4,97,100)else 'review','Separate optional carbon parts and trim. Check wheel and angle before tracing')
 if prefix=='maker13':
  return mark('Vantage 2025','low rear three-quarter','appearance','Portrait crop')
 if prefix=='show12':
  v={1:'Vantage lettering',2:'launch, front high',3:'launch, nose high',8:'launch, side window and mirror',10:'launch, lens',24:'front three-quarter',25:'tail, fuel filler and glass',26:'headlamp lit',27:'wheel and fender vent',31:'gear lever and console',33:'starter button',35:'side, partial',36:'interior',37:'front three-quarter',40:'lineup',42:'nose',43:'rear three-quarter',44:'lineup',45:'nose, low',46:'side',47:'front three-quarter',49:'lineup',50:'nose, low',51:'side, moving',53:'side, moving',54:'nose',55:'partial nose',56:'lineup',57:'lineup'}[k]
  return mark('V8 Vantage 2005',v,'appearance','4.3 archive, under 1080p. Use for parts identification')
 if prefix.startswith('alternate'):
  t=prefix.split('-')[0][9:]
  if t=='8':return mark('944 Turbo S',{22:'partial nose',56:'rear three-quarter',57:'front three-quarter',18:'dark front three-quarter'}[k],'related','Related Turbo. Confirm S and model year before using wheels or badges')
  if t=='9':return mark('911 Turbo S 930','rear three-quarter'if k==98 else 'front three-quarter','related','Related 930. Do not infer S specification')
  if t=='10':return mark('DB5',{126:'engine, side',127:'front, symmetrical',149:'engine, frontal',189:'show floor, side',17:'rear three-quarter'}.get(k,'front three-quarter'),'detail' if k in (126,149)else 'review','Check standard production equipment against original vehicle')
  if t=='11':return mark('V8 Vantage 1977','front three-quarter'if k!=6 else 'rear three-quarter','review' if 'bolt'in prefix else 'related','Check bolt-on hardware' if 'bolt'in prefix else 'Later fliptail. Exclude tail shape')
  if t=='12':return mark('V8 Vantage 2005','rear three-quarter' if k in (7,34,35,36) else 'front three-quarter','review','Identify 4.3 versus later cars first')
  if t=='14':
   if '11i'in prefix:return mark('730d xDrive M Sport',{0:'front three-quarter',1:'interior',2:'rear three-quarter',3:'engine cover',4:'distant rear'}[k],'related','Other trim or powertrain. Body family only')
   return mark('730d xDrive M Sport','street'if k<2 else 'rear' if k>4 else 'nose','excluded','Facelift or incomplete view')
 if prefix=='archive10':
  v={12:'engine on stand',13:'engine and fan on stand',14:'engine bay',19:'side',20:'rear three-quarter',29:'dashboard',36:'front',38:'low rear',39:'front',43:'grille',44:'interior',48:'side',49:'rear, doors open',52:'instruments',53:'race conversion'}.get(k,'front three-quarter or group')
  return mark('DB5',v,'appearance'if k not in (53,34,45,46)else 'excluded','Archive, small format. Cross-check each fitment')
 if prefix=='p2R':
  v={20:'front',22:'front',24:'front quarter',26:'front quarter, blue',28:'moving, front',30:'moving, front',38:'front quarter in motion',40:'front quarter',42:'front quarter',44:'rear left quarter',46:'front quarter',48:'side front',50:'rear right quarter',52:'front quarter',54:'front quarter at show'}[k]
  return mark('V70 R P2',v,'review','Resolve 2004 versus 2005 revisions and original wheel fitment')
 if prefix in ('VF','VFbody'):
  if prefix=='VF':return mark('Commodore VF SS V Redline Sportwagon','SS Sportwagon nose'if k==37 else 'wagon front','related','Check bumper series and exact Redline trim')
  if k in (57,59,75,91):return mark('Commodore VF SS V Redline Sportwagon','Redline sedan, rear'if k==59 else 'Redline sedan, front','related','No sedan rear or roof. Match series and equipment separately')
  return mark('Commodore VF SS V Redline Sportwagon','wagon rear'if k in (65,69,79,85,89)else 'wagon front','related','Use only after confirming common body sections. Other trim')
 raise KeyError(tag)
def save(rows):
 assert len(set(q['photo']for q in rows))==len(rows)
 out=dict(scope='New stills only. Review is pending until make, trim and visible region are confirmed. Related and excluded rows cannot set whole body shape. No rights in the originals are conveyed.',photos=rows)
 (dest/'ReferenceLibrary.json').write_text(json.dumps(out,ensure_ascii=False,indent=1)+'\n')
 print('files',len(rows),'unique bytes',len({q['sha256'] for q in rows}),'above full HD',sum(x['width']>1920 and x['height']>1080 for x in rows),'at least UHD',sum(x['width']>=3840 and x['height']>=2160 for x in rows))
 print(collections.Counter(q['status'] for q in rows))
def initial():
 for n in (27,28,30):
  for r in json.loads((here/'parsed'/('photo%d.json'%n)).read_text()):
   r.update(group=n,**classify(r));yield r
if __name__=='__main__':save(list(initial()))
