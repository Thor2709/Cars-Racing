"""Export a compact, repeatable mesh experiment. Keep native full sets separate.
The files in each pass refer to the sources committed with that pass.
"""
from pathlib import Path
import sys,os,shutil,json,hashlib,statistics
root=Path(__file__).resolve().parents[1]
work=root/'dev/road05'
stages=['body1','glass2','faces3','hardware4','finish5']
labels=['Body sections and wheel housings','Roof, pillars and glazing','Nose, rear panels and optics','Wheels and trim','Materials and lighting']
def read(p):return json.loads(p.read_text())
def collect(num):
 phase=stages[num-1]
 base=work/phase
 out=root/'media/road/05'/f'{num:02}'
 out.mkdir(exist_ok=True,parents=True)
 diffs=[]
 for i in range(8,15):
  path=base/str(i);d=read(path/'measure.json')
  scan=read(path/'inspection.json')
  assert max(map(abs,d['error_mm']))<=.2, (i,d['error_mm'])
  assert d['id']==i and scan['slot']==i and scan['views']==34
  first=work/'baseline'/str(i)
  old=read(first/'measure.json')
  other=read(first/'crosscheck.json')
  assert old['camera']==d['camera']
  d['initial']={'overlap':old['overlap'],'meanPx':old['meanPx'],'otherCamera':other}
  d['inspection']=scan
  if num==1:
   d['firstUpholsteryTest']=read(work/'formA'/str(i)/'inspection.json')
   d['intermediateUpholsteryTest']=read(work/'formB'/str(i)/'inspection.json')
  d['renders']=[]
  target=out/f'{i:02}';target.mkdir(exist_ok=True)
  for f in sorted(path.glob('*.jpg')):
   if f.name.endswith('.building.jpg'):continue
   d['renders'].append(f.name)
   shutil.copy2(f,target/f.name)
  for f in ['outline.png','second.png']:
   shutil.copy2(path/f,target/f)
  assert all(key+'.jpg' in d['renders'] for key in ('Profile','Oblique','Front','Rear'))
  (target/'measure.json').write_text(json.dumps(d,indent=1)+'\n')
  diffs.append(d)
 step=base/'source'
 checks={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(step.iterdir()) if p.is_file()}
 (out/'sources.json').write_text(json.dumps(checks,indent=1)+'\n')
 specs=read(step/'dimensions.json')
 show=lambda q:f"{100*q:.1f}%"
 lines=[f"# Pass {num} · {labels[num-1]}","",
 "These are development meshes in the same studio as checkpoint 04. The seven primary lenses and seven additional photographic angles are held fixed. The first view has a hand-traced perimeter. The second has additional traces for door glass and the front or rear screen. The reference photo, trim and limitations of each secondary view are recorded in [oblique.json](../../../../road/oblique.json).",
 "",
 "Each pair gives silhouette intersection over union, from the checkpoint 04 master to this pass. The two cameras can reveal competing constraints. The score covers a single projection on an 800-pixel observation grid. It does not establish overall realism. Vehicle dimensions are checked against [the model specifications](../../../../road/dimensions.json) after reading each GLB back. A locked camera can still have lens or measurement error.","",
 "| Model | First view | Second view | Door glass | Screen | Exterior test |","| --- | ---: | ---: | ---: | ---: | ---: |"]
 def pair(a,b):
  return show(a)+' → '+show(b)
 for car,d in zip(specs,diffs):
  i=car['id'];before=d['initial'];a=before['otherCamera'];b=d['otherCamera']
  lines.append('| ['+car['name']+f']({i:02}/measure.json) | '+' | '.join([pair(before['overlap'],d['overlap']),*[pair(a[key],b[key])for key in ['overlap','glassIoU','screenIoU']],str(d['inspection']['total'])])+' |')
 lines+=['','The exterior test counts pixels of upholstery visible when all 34 cameras are rendered with the glazing set to opaque at 1,000 × 600. A single pixel at an edge can come from sampling or a subpixel seam. Use the largest connected group and the source view to investigate. The dark outline plots show the drawing in cyan and the mesh in yellow.']
 if num==1:
  totals=[sum(d[k]['total'] for d in diffs) for k in ('firstUpholsteryTest','intermediateUpholsteryTest','inspection')]
  lines+=['',f'Across 238 images, the three upholstery checks returned {totals[0]:,}, {totals[1]:,} and {totals[2]:,} pixels. The first check uses the initial trial of this revision. It is separate from the 04 silhouette baseline. The main issues were leather piercing the V8 Vantage’s rear lamps and door linings extending through the rear wheel tubs.']
 lines+=['','### Reproduce the measurements','',
  'Use the commit that first contains this folder. The hashes in [sources.json](sources.json) identify the modelling and review files. To produce the body, use Python with NumPy, SciPy, Shapely 2.1 or later, Pillow and the project’s native visibility tracer. The comparison scripts also use OpenCV, ModernGL with EGL and the native silhouette scanner. Run these checks from the road source folder after rebuilding the corresponding GLBs.','',
 'Use `python progression.py draft verify` and `python leaks.py draft verify` after compiling the local Rust helper as described in [leaks.py](../../../../road/leaks.py). Each path under `dev/road05/verify` is a fresh measurement. Published checkpoint masters are available separately in the [game releases](https://github.com/Thor2709/Cars-Racing/releases).']
 for car,d in zip(specs,diffs):
  i=car['id'];folder=f'{i:02}'
  lines+=['',f"## {car['title']}",'',f"![Secondary view]({folder}/Oblique.jpg)",'',' · '.join(f'[{Path(k).stem}]({folder}/{k})' for k in d['renders']+['outline.png','second.png','measure.json'])]
 (out/'README.md').write_text('\n'.join(lines)+'\n')
 print(phase,len(diffs),'largest exposed area',max(d['inspection']['worst']['largest']for d in diffs),flush=True)
if __name__=='__main__':collect(int(sys.argv[1]))
