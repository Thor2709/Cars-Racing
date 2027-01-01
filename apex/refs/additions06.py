"""The earlier catalog stays reproducible. Apply reviewed additions in order.
Run python refs/additions06.py from apex for validation, or --make to build
the first extension from the inspected sources and verified downloads.
"""
import hashlib,json,sys
from pathlib import Path as P
root=P(__file__).resolve().parent
base=root.parent/'docs/ReferenceLibrary.json'
out=base.with_name('RoadReference06.json')
def sha(p):
 with p.open('rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def entries():
 return [
 ('p2edin',105,15,103,'p2AU03','Same generation UK 2003 car. Keep the 2004 automatic specification and Magic Blue colour from 003527. No scale from distant images.',{
  5:'-paperwork',7:'-paperwork',23:'wheel and sidewall edge',38:'headlamp washer and seals',45:'lamp, bumper and fog aperture',56:'front end',68:'rear lettering and tailgate',88:'front cabin and door seal',101:'tail lamp, clear section and red fluting',123:'rear seats and centre console',145:'instruments',151:'-identification plate',179:'front three-quarter, side',181:'front, lower viewpoint',194:'distant rear three-quarter'}),
 ('p2cross',108,15,103,'p2AU03','Independent 2003 Edinburgh comparison. Different paint, interior trim and possible tyre and suspension changes. Distant and detail photos support only the named features.',{
  36:'optic stacks, seal, sweeping washer arm',41:'grille lattice and emblem',49:'hood curvature, grille cut, front bumper',58:'low front',59:'right profile with fuel flap',69:'rear with wing and tailgate',71:'twin tailpipe extension',76:'low underside, bumper return and tailpipes',83:'pedals, floor, seat and door seals',96:'seat embroidery',175:'left profile with doors shut',176:'left rear oblique, wing and glass',177:'straight rear',178:'high rear view',180:'high front, bumper and grille',182:'front oblique right',184:'wheel arch, side and rear glass detail',185:'-distant, too few pixels',186:'-distant, too few pixels',187:'-distant, profile duplicates larger view',188:'mirror, seal and roof',189:'glass aperture and seat headrest',191:'left front with open windows',193:'rear oblique with open windows',197:'low rear left with open windows',199:'ground-level rear and underbody'}),
 ('vfstrip',107,16,106,'vfat06_6','Modified competition wagon. Roof, glazing and shared exterior details only. Exclude tyres, suspension height, markings, exhaust, tune and engine.',{
  1:'rear quarter, tailgate and roof spoiler',7:'right front three-quarter',8:'front near head-on',9:'side profile in motion',10:'front three-quarter from elevated view',11:'-competition engine'}),
 ('vfex',107,16,106,'vfat06_7','2016 VF II Redline sedan. Front and cabin only. No wagon tail data or paint calibration.',{0:'head-on grille',1:'low front corner',2:'front three-quarter',3:'console and wheel'}),
 ('vfr15',107,16,106,'vfat06_0','2015 VF sedan. Earlier equipment may differ from VF II. No rear or wheel fit.',{0:'earlier front',5:'-sedan rear',13:'wheel and instruments'}),
 ('vfr16',107,16,106,'vfat06_2','2016 Redline sedan. Shared front panels and hardware only. No rear sheet metal or glass fit.',{0:'front three-quarter',4:'side, front doors and wheel reference',10:'dashboard',16:'rear seat materials only',23:'LS3 engine bay'}),
 ('vfr17',107,16,106,'vfat06_1','2017 Redline sedan. Check for year-specific changes. Exclude the roof and rear.',{0:'side, front wheel and lower rocker',4:'front corner',10:'front wheel, brake and fender vent',17:'dashboard and passenger seat',25:'-manual cover'}),
 ('vfsv',110,16,109,'vfC6_II','SV6 wagon. Greenhouse, lamp housing and shared rear panels only. No ride height or trim.',{77:'rear three-quarter, side glass, tailgate window and wiper',87:'-1198px below threshold'}),
 ('vfmy',110,16,109,'vfC_II','VF II Sportwagon with altered wheel and grille trim. Body and glass only.',{26:'front three-quarter body lines and side glazing'}),
 ('vfad2',110,16,65,'vfV8spec','Other VF II wagons. Check the greenhouse, shared openings and hatch only. Never set SS V trim from these.',{0:'dark wagon, forward three-quarter',5:'tailgate and roof lines',6:'-repeat of VFbody-087',7:'-repeat of VFbody-089',8:'-repeat of vfsv-077',9:'rear three-quarter, side glazing and lamps'})]
def make():
 old=json.loads(base.read_text())
 rows=[];sources={}
 for prefix,n,slot,page,index,limit,views in entries():
  source=json.loads((root/f'parsed/survey{page}.json').read_text())[index]
  sources[prefix]=dict(title=source['title'],page=source['source'],limit=limit)
  for row in json.loads((root/f'parsed/photo{n}.json').read_text()):
   name=row['photo']
   if not name.startswith(prefix+'-'):continue
   links={q for q,_ in source['photos']}
   if n==110:links.update({q.replace('thumb.wikimedia.org','upload.wikimedia.org').replace('commons/thumb/','commons/').replace('_thumb.','.') for q in links})
   assert row['url']in links,(row['url'],index)
   view=views[int(P(name).stem.split('-')[1])]
   rows.append(dict(**row,subject=old['roster'][slot],group=prefix,restriction=limit,
     status='excluded' if view.startswith('-')else 'related',view=view.lstrip('-')))
 return dict(parent=base.name,parent_sha256=sha(base),policy='Use in conjunction with the parent. Admission is specific to the listed feature. Excluded rows and different body styles do not define these vehicles. Photographic rights stay with each owner.',sources=sources,photos=rows)
def combined():
 a=json.loads(base.read_text());b=json.loads(out.read_text())
 assert sha(base)==b['parent_sha256']
 return a['photos']+b['photos']
if __name__=='__main__':
 if '--make'in sys.argv:out.write_text(json.dumps(make(),indent=1,ensure_ascii=False)+'\n')
 q=combined();supp=json.loads(out.read_text())['photos']
 assert len(q)==len({i['photo']for i in q})
 for x in supp:
  assert x['status'] in ('related','excluded') and (x['status']=='excluded' or x['width']>=1400)
  assert len(x['sha256'])==64 and x['url'].startswith('https://')
 print('Combined',len(q),'byte distinct',len(set(x['sha256'] for x in q)),'inspected additions',len(supp),'feature references',sum(x['status']=='related' for x in supp))
