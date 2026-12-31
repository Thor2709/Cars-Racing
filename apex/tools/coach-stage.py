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
  if num>=2:
   d['edgeTrace']=next(u for u in read(base/'rail-slope.json')if u['slot']==i)
   d['roofSeams']=read(path/'welded.json')
   assert all(u['open']==u['orientation']==0 for u in d['roofSeams'])
  if num>=3:
   d['opticsBefore']=read(first/'lights.json')
   d['optics']=read(path/'lights.json')
   if i>=12:
    d['openings']=read(path/'apertures.json')
    assert all(not k['unmatched'] and k['sameWinding']==0 for k in d['openings']),d['openings']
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
 if num>=2:
  left=[rail for d in diffs for rail in d['roofSeams']]
  avg=lambda x:sum(x)/len(x)
  wins=[avg([d['initial']['otherCamera'][k] for d in diffs])for k in ['glassIoU','screenIoU']]
  scores=[avg([d['otherCamera'][k] for d in diffs])for k in ['glassIoU','screenIoU']]
  lines+=['','### Glazing','',
    f'The seven equally weighted side-window projections changed from {show(wins[0])} to {show(scores[0])}. Front or rear screen overlap changed from {show(wins[1])} to {show(scores[1])}. The photographs and the fitted surface constrain the opening, but one angle cannot resolve every depth. The 2005 Vantage rear opening still differs at the near corner. The door opening score includes the fixed quarter glass and does not include the gasket.',
    '',
    'Each car has a new roof profile, a rolled corner at the roof rail, different windscreen and backlight apertures, recessed panes, two-layer seals, heater elements, revised pillars and panel joins. The 944 has a broad hatch, the 930 a tapered rear screen, the DB5 a short backlight, and the early Vantage a pair of front quarterlights. The two later Aston roof sections use different pillar slopes, sill rises and transverse crowns. The BMW has a distinct fixed pane and a separate rear door.',
    '',
    f'Before joining the tessellated surfaces, different sampling along each patch boundary could leave a separation of up to {max(r["preJoinGapMM"] for r in left):.2f} mm. Read back all {sum(r["segments"] for r in left):,} edges in the fourteen joined roof rails. Each has exactly two triangles and opposite index order. The largest measured tangent discontinuity in the authoring surfaces is {max(d["edgeTrace"]["outerSeamDegrees"] for d in diffs):.3f}°. This test covers the named seams only. It does not establish that the vehicle is watertight or within a given manufacturing tolerance.',
    '',
    'To check the exported index buffers use `python stitch.py draft verify` and run `python railcheck.py verify` to check the underlying panel slope.']
 if num>=3:
  lines+=['','### Light placement','',
   'These are the optical centres used for headlights and brake-light spill. The camera and reference points in [lamps.json](../../../../road/lamps.json) remain fixed. The units are pixels at 800 pixels across. Targets can be uncertain, especially around hidden corners. The 1977 Vantage has two front views. The current Vantage has only one clearly measurable front array. Also inspect the renders for housing shape, alignment and reflections. Run `python lightcheck.py draft verify` to repeat the projection.',
   '', '| Model | Mean offset before | This pass | Largest residual |','| --- | ---: | ---: | ---: |']
  for car,d in zip(specs,diffs):
   lines.append(f"| {car['name']} | {d['opticsBefore']['mean']:.2f} | {d['optics']['mean']:.2f} | {d['optics']['worst']:.2f} |")
  errs=lambda key:[e for d in diffs for item in d[key]['views']for e in item['error']]
  gaps=[k for d in diffs for k in d.get('openings',[])]
  lines+=['',
     f"All {len(errs('optics'))} measured light centres together moved from {statistics.mean(errs('opticsBefore')):.2f} to {statistics.mean(errs('optics')):.2f} pixels of mean error. Centres have equal weight here. Their alignment with the marked photographs is a fit measurement, not an independent test.",
     '',
     '### Front and rear changes',
     '',
     '- **944 Turbo S**. Retractable glass and reflectors, separate signal and fog chambers, bumper corners and rubber inserts, six rear lens sections, wiper, spoiler, undertray and bent single pipe.',
     '- **930 Turbo S**. New raised lamps, flared bonnet shoulders, cooler and fog lamps, rubber bellows, wraparound lamp band, turbo grille and the thick perimeter of the tea tray tail. Special editions differ in the lower valance and vents.',
     '- **DB5**. Fairings over the lamp buckets, indicator housings, revised oval intake, chrome bumper, separate rear lamps at three heights, boot and paired pipes to the left.',
     '- **1977 V8 Vantage**. Four front lenses, blanked grille, raised intake, boot spoiler, rear light chambers and new apron. The first cars and later revisions have different wings and intakes.',
     '- **2005 V8 Vantage**. Seven steel louvres, enclosed reflectors, U-shaped rear lenses and body inserts, inset registration plate and individual rear exhaust openings.',
     '- **Current Vantage**. Three projector modules per side and two light guides per cluster, scalloped intake, corner brake ducts, split tail light housings, outer air exits and carbon lower panel.',
     '- **730d xDrive**. Eleven blades in each kidney, paired projectors in both clusters, lower mesh, corner lamps, L-shaped rear lights, inset diffuser and trapezoidal finishers. The detail comparison uses shared pre-facelift 740d M Sport trim. Engine and badges remain 730d.',
     '',
     '### Recessed panels',
     '',
     f"The later two Astons and the BMW have {len(gaps)} cut openings in six front and rear panels. Measured all {sum(k['edges']for k in gaps):,} rim edges in the exported GLBs. Exactly two faces meet at each edge with matching coordinates and opposite order. This is an exact float32 position check on the contact between panel and return. It does not test the rest of the mesh. The individual records include the design depth and minimum, median and maximum distance from the opening to the back of its tapered wall, in millimetres. Run `python presscheck.py draft verify`.",
     '',
     'Use [motor24](../../../../refs/motor24) for additional Porsche photographs. The two cameras in the [local comparison tool](../../../../tools/match-board.cjs) use the original photo files when present. Only the renders, traces, measurements and source links are published here.']
 lines+=['','### Reproduce the measurements','',
  'Use the commit that first contains this folder. The hashes in [sources.json](sources.json) identify the modelling and review files. To produce the body, use Python with NumPy, SciPy, Shapely 2.1 or later, Pillow and the project’s native visibility tracer. The comparison scripts also use OpenCV, ModernGL with EGL and the native silhouette scanner. Run these checks from the road source folder after rebuilding the corresponding GLBs.','',
 'Use `python progression.py draft verify` and `python leaks.py draft verify` after compiling the local Rust helper as described in [leaks.py](../../../../road/leaks.py). Each path under `dev/road05/verify` is a fresh measurement. Published checkpoint masters are available separately in the [game releases](https://github.com/Thor2709/Cars-Racing/releases).']
 for car,d in zip(specs,diffs):
  i=car['id'];folder=f'{i:02}'
  lines+=['',f"## {car['title']}",'',f"![Secondary view]({folder}/Oblique.jpg)",'',' · '.join(f'[{Path(k).stem}]({folder}/{k})' for k in d['renders']+['outline.png','second.png','measure.json'])]
 (out/'README.md').write_text('\n'.join(lines)+'\n')
 print(phase,len(diffs),'largest exposed area',max(d['inspection']['worst']['largest']for d in diffs),flush=True)
if __name__=='__main__':collect(int(sys.argv[1]))
