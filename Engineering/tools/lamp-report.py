"""Collect the lamp-housing and distance tests for the 13:46 review.
Run after tests/light-distance.cjs and both normal and LAMP_DISTANCE=1
passes of lampstudy.py. This does not copy photos from external sources.
"""
from pathlib import Path
import json,shutil
app=Path(__file__).resolve().parents[1]
home=app/'dev/road05'
dest=app/'media/road/05/lamps/fit'
dest.mkdir(exist_ok=True,parents=True)
def copy(src,filename):
 p=dest/filename
 p.parent.mkdir(exist_ok=True,parents=True)
 if p.exists()and p.read_bytes()==src.read_bytes():return
 q=p.with_suffix('.pending')
 shutil.copyfile(src,q)
 q.replace(p)
def read(p):return json.loads(p.read_text())
table=[]
final=home/'lighting7'
for i in range(8,15):
 label=str(i)
 start=home/'lighting2'
 active=final if i in (12,13)else home/('lighting3'if i in(11,14)else'lighting2')
 before=read(start/label/'lampSight.json')
 after=read(active/label/'lampSight.json')
 for a,b in zip(before,after,strict=True):
  assert a['material']==b['material']
  table.append(dict(id=i,material=a['material'],before=a,after=b))
 for path,f in [(final/'distance'/label,'far'),(active/'optics'/label,'housing')]:
  if f=='housing'and i not in (11,12,13,14):continue
  for src in path.glob('*.jpg'):copy(src,Path(f)/label/src.name)
  copy(path/'cameras.json',Path(f)/label/'cameras.json')
for t,m in [('lighting1','baseline'),('lighting4','trial'),('lighting6','corner'),('lighting7','revised')]:
 for n in ('geneva','lights'):
  copy(home/t/'12'/(n+'.json'),Path('geneva')/(m+'-'+n+'.json'))
for src in [final/'lamp-distance.json',final/'states.json']:copy(src,src.name)
file=dest/'exposure.json'
file.write_text(json.dumps(table,indent=1)+'\n')
assert sum(q['after']['visiblePixels']<1 for q in table)==0
for item in table:
 if abs(item['before']['visiblePercent']-item['after']['visiblePercent'])>1:
  print(item['id'],item['material'],item['before']['visiblePercent'],item['after']['visiblePercent'])
for i in [12,13]:
 for t,k in [('testB','before'),('testC','after')]:
  for cam,key in [(0,'front'),(2,'brake'),(5,'projector'),(6,'stop')]:
   src=home/t/f'c{i}-{cam}-2-{int(cam in (2,6))}--1.jpg'
   if src.is_file():copy(src,f'circuit/{i}/{k}-{key}.jpg')
# Keep the image coordinates and hand marks visible without redistributing
# the photographer's images. Both shapes share the same camera and crop.
def graphic():
 a,b=[read(dest/'geneva'/f'{t}-geneva.json')['contours']for t in ('baseline','revised')]
 out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 959" width="1440" height="959" font-family="Arial,sans-serif" fill="#ecf0f4">','<rect width="1440" height="959" fill="#0d1620"/>','<text x="40" y="60" font-weight="700" font-size="37">2005 Vantage · Geneva photo comparison</text>']
 for x,c,t in [(40,'#ffd479','Photo marks'),(333,'#da97c6','Earlier model'),(633,'#61e7cd','Revised model'),(990,'#c1d0dd','Mean gap at 800 pixels wide')]:
  out.append(f'<text x="{x}" y="110" fill="{c}" font-size="23">{t}</text>')
 for j,(name,label)in enumerate([('near','Near tail lamp'),('far','Far tail lamp'),('side','Side return'),('exhaust','Exhaust opening')]):
  x,y=40+700*(j%2),144+376*(j//2)
  out.append(f'<rect x="{x}" y="{y}" width="660" height="354" rx="10" fill="#192735"/>')
  out.append(f'<text x="{x+19}" y="{y+40}" font-size="24" font-weight="700">{label}</text>')
  out.append(f'<text x="{x+637}" y="{y+40}" text-anchor="end" font-size="24">{a[name]["mean"]:.2f} → {b[name]["mean"]:.2f} px</text>')
  items=[a[name]['outlinePx'],b[name]['outlinePx'],a[name]['trace']]
  assert a[name]['trace']==b[name]['trace']
  px,py=zip(*(p for path in items for p in path))
  scale=min(575/(max(px)-min(px)),251/(max(py)-min(py)))
  def offset(u,v):
   return x+330+(u-(max(px)+min(px))/2)*scale,y+201+(v-(max(py)+min(py))/2)*scale
  for line,c in zip(items,['#da97c6','#61e7cd']):
   co=' '.join('%.1f,%.1f'%offset(u,v) for u,v in line)
   out.append(f'<polyline stroke="{c}" points="{co}" fill="none" stroke-width="3.4" stroke-linejoin="round"/>')
  for uv in items[-1]:
   u,v=offset(*uv)
   out.append(f'<circle cx="{u:.1f}" cy="{v:.1f}" r="4.6" stroke="#111a27" stroke-width="1.5" fill="#ffd479"/>')
 out.append('<text x="40" y="936" font-size="21" fill="#bbc9d7">Each panel has its own scale. Only visible parts of the far lamp and side return were marked. Camera and lens uncertainty remain.</text></svg>')
 (dest/'geneva'/'geometry.svg').write_text('\n'.join(out)+'\n')
graphic()
