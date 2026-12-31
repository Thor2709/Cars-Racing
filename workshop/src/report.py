from fit import *
from PIL import ImageDraw,ImageFont,ImageOps
import csv,io
from scipy.ndimage import binary_dilation
def font(size,bold=False):
 return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
def label(d,x,y,t,n,c="#f5f8fc",bold=False,anchor='la'):
 d.text((x,y),t,font=font(n,bold),fill=c,anchor=anchor)
def plot(A,B):
 mask=np.zeros(A.shape+(3,),np.uint8);mask[:]=[232,236,240]
 mask[A]=[65,77,96];mask[B&~A]=[196,63,39];mask[A&~B]=[0,146,159]
 p=Image.fromarray(mask)
 return p
def check(i):
 path=Path('models/'+names[i]+'.glb');b=path.read_bytes()
 assert int.from_bytes(b[8:12],'little')==len(b)
 z=int.from_bytes(b[12:16],'little');d=json.loads(b[20:20+z])
 assert d['buffers'][0]['byteLength']==len(b)-z-28
 assert [v['name'] for v in d['nodes']]==['Shell','RR','FR','RL','FL']
 def read(j):
  view=d['bufferViews'][j];a=view.get('byteOffset',0)+28+z
  return b[a:a+view['byteLength']]
 for img in d['images']:
  q=Image.open(io.BytesIO(read(img['bufferView'])));q.verify()
  assert max(q.size)==4096,(img['name'],q.size)
  listing.writerow([names[i],img['name'],*q.size,img['mimeType']])
 def att(j):
  acc=d['accessors'][j]
  return np.frombuffer(read(acc['bufferView']),dtype='<u4' if acc['type']=='SCALAR' else '<f4')
 for geom in d['meshes']:
  for primitive in geom['primitives']:
   a=primitive['attributes'];v=att(a['POSITION']).reshape(-1,3);n=att(a['NORMAL']).reshape(-1,3)
   assert att(primitive['indices']).max()<len(v) and np.isfinite(v).all() and np.abs(np.linalg.norm(n,axis=1)-1).max()<.001
 k=len(d['images'])
 print(names[i],k)
 return k
if __name__=='__main__':
 out=Image.new("RGB",(1860,2750),"#111923")
 d=ImageDraw.Draw(out)
 label(d,60,42,"ZANDVOORT    /    MODEL STUDY                                        01   —   08",22,'#8be0df',True)
 label(d,56,90,"Where the profiles changed",58,bold=True)
 label(d,60,178,"Projected outlines from the original and revised GLBs at the same fitted camera angle.",28,'#b8c5d4')
 label(d,60,232,"■  Overlap",24,'#a4b5c7',True);label(d,320,232,"■  Outside the reference",24,'#fa896d',True);label(d,780,232,"■  Missing from the model",24,'#4edbd9',True)
 listing=csv.writer(open('maps.csv','w'));listing.writerow(['Car','Texture','Width','Height','Type'])
 table=csv.writer(open('dimensions.csv','w'));table.writerow(['Car','Input width m','Input height m','Input length m','Revised width m','Revised height m','Revised length m','Original silhouette IoU','Revised silhouette IoU','Triangles','Maps'])
 for i in range(8):
  count=check(i)
  r=json.load(open(f'fit/result{i}.json'))
  table.writerow([names[i],*np.round(r['source'],4),*np.round(r['revised'],4),round(r['before'],4),round(r['after'],4),r['triangles'],count])
  camera=json.load(open(f'fit/{i}.json'))['camera']
  A=trace(i);B=np.zeros_like(A)
  for _,w,v,n,uv,f in items(i):B|=raster(project(v,camera),f,A.shape)
  C=np.array(Image.open(f'fit/render{i}.png')).astype(bool)
  X=58+(i%2)*889;Y=311+i//2*556
  label(d,X,Y,names[i],33,bold=True)
  for j,Q in enumerate([B,C]):
   frame=Image.new('RGB',(411,310),'#e8ecf0')
   img=ImageOps.contain(plot(A,Q),(407,306))
   frame.paste(img,((411-img.width)//2,(310-img.height)//2))
   x=X+425*j;out.paste(frame,(x,Y+61))
   label(d,x,Y+391,['Before','After'][j],24,'#f5f8fc',True)
   label(d,x+411,Y+391,'%.1f%% overlap'%(100*iou(A,Q)),22,'#b8c5d4',anchor='ra')
  label(d,X,Y+445,"Estimated W × H × L     %.2f × %.2f × %.2f m"%tuple(r['revised']),22,'#87dfd9')
  d.line((X,Y+501,X+834,Y+501),fill='#425062',width=2)
 label(d,58,2540,'How to read the measurements',27,bold=True)
 label(d,58,2592,'Overlap is intersection over union against a traced promotional silhouette. The view was fitted to the revision.',24,'#becbd9')
 label(d,58,2631,'The comparison measures a single projection. It cannot verify hidden surfaces or establish real-world scale.',24,'#becbd9')
 label(d,58,2670,'Dimensions use working lengths and include wings, wheels and all other protrusions.',24,'#becbd9')
 out.save('../Outline-study.png')
