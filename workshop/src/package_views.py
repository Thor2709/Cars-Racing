from report import *
import base64,zipfile,sys
views=['hero','0','90','-90','150','180','89']
angles=['Front three-quarter','Front','Right side','Left side','Rear three-quarter','Rear','Overhead']
notes=[
'The overall contour already followed the reference closely. The revised wing is narrower at the tips. The hood has a woven finish, and the windshield now carries a lower gaze.',
'The roofline and wing sit lower, and the van is slimmer. The new windshield replaces a damaged image in the uploaded GLB that left DJ without eyes.',
'The body and wheels are narrower. The tall ladder wing has its own height correction. The brows and two-tone finish follow the reference.',
'The roof is lower and the rear stance is less exaggerated. The big rear tires and the narrow front pair retain separate profiles.',
'The nose is broader and the cab and spoiler heights have separate adjustments. The new smile has an inset opening and a curved band of teeth.',
'The roof and fenders have a slimmer profile. The front wheels were straightened from the source pose before the hubs and bead rings were aligned.',
'The chassis sits lower, with a reshaped brow over the split windshield. The original chrome grille remains the focal point of the face.',
'The cab and tall wing have independent height corrections. The large number 43 and Dinoco lettering were redrawn, and the wheels have new rounded shoulders.']
def overview(group,name):
 W=1640;h=526
 result=Image.new('RGB',(W,126+h*len(group)+47),'#12191f');draw=ImageDraw.Draw(result)
 label(draw,42,23,'GRID 08     /     ZANDVOORT                                         MODEL COMPARISON',19,'#75deca',True)
 for j,t in enumerate(['Before','After']):
  label(draw,42+785*j,59,t,38,'#fff' if not j else '#8ef2d2',True)
 for row,i in enumerate(group):
  top=113+row*h
  for j,t in enumerate('ba'):
   A=Image.open(f'views/{t}{i}-hero.jpg')
   result.paste(A.resize((772,463),Image.Resampling.LANCZOS),(42+j*785,top+41))
  label(draw,43,top+3,f'{i+1:02d}   {names[i]}',24,'#e7eff4',True)
 label(draw,42,115+len(group)*h,'Same camera and studio lights in each pair. The right column shows the revised GLBs.',20,'#b7c5cf')
 result.save('../'+name+'.jpg',quality=94,subsampling=0)
if __name__=='__main__':
 if len(sys.argv)>1:
  overview([int(i) for i in sys.argv[1]],'Partial')
  quit()
 records=[]
 with zipfile.ZipFile('../Studio-renders.zip','w') as archive:
  for i in range(8):
   data=json.load(open(f'fit/result{i}.json'));data.update(note=notes[i],images={})
   for j,(labelname,v) in enumerate(zip(angles,views)):
    pair={}
    for t in 'ba':
     path=Path(f'views/{t}{i}-{v}.jpg');img=Image.open(path);img.verify()
     assert img.size==(1920,1152)
     pair[t]=base64.b64encode(path.read_bytes()).decode()
     archive.write(path,f'{i+1:02d} {names[i]}/{j+1:02d} {labelname} - '+('Before' if t=='b' else 'After')+'.jpg')
    data['images'][labelname]=pair
   records.append(data)
  archive.write('../Outline-study.png','Outline-study.png')
  archive.write('../grid8/models/credits.json','Model credits.json')
 html=Path('src/gallery.html').read_text()
 Path('../Compare.html').write_text(html.replace('/*DATA*/',json.dumps(dict(cars=records,views=angles))))
 overview(range(4),'Tuners-before-after')
 overview(range(4,8),'Racers-before-after')
 overview(range(8),'All-eight')
