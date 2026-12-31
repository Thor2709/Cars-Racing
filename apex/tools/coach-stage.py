"""Export a compact, repeatable mesh experiment. Keep native full sets separate.
The files in each pass refer to the sources committed with that pass.
"""
from pathlib import Path
import sys,os,shutil,json,hashlib,statistics
root=Path(__file__).resolve().parents[1]
work=root/'dev/road05'
stages=['body1','glass2','faces3','hardware4','finish5']
labels=['Body sections and wheel housings','Roof, pillars and glazing','Nose, rear panels and optics','Suspension, wheel assemblies, exterior fittings and cockpits','Materials and lighting']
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
  if num>=4:
   d['wheels']=read(path/'wheelcheck.json')
   d['arches']=read(path/'arches.json')
   d['fittings']=read(path/'fittings.json')
   d['sideGrilles']=read(path/'gills.json') if (path/'gills.json').exists() else []
   assert all(q['unpairedTyreEdgesAboveBead']==0 for q in d['wheels'].values())
   assert all(not q['unmatched'] and q['sameWinding']==0 for q in d['sideGrilles'])
   for key,q in d['arches'].items():
    assert q['states']>12000
    assert all(j['depthMM']<=0. for wall in q['interference'].values()for j in wall.values()if j), (i,key,q)
  d['renders']=[]
  target=out/f'{i:02}';target.mkdir(exist_ok=True)
  for f in sorted(path.glob('*.jpg')):
   if f.name.endswith('.building.jpg'):continue
   d['renders'].append(f.name)
   shutil.copy2(f,target/f.name)
  if num==4:
   for stage,key,filename in [('dialOld','driver','DriverBefore'),('dialC','driver','DriverAfter'),('driverH','detail','Instruments')]:
    picture=work/stage/f'{i}-{key}.jpg'
    d['renders'].append(filename+'.jpg')
    shutil.copy2(picture,target/(filename+'.jpg'))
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
 if num>=4:
  apertures=[g for d in diffs for g in d['sideGrilles']]
  wheels=[w for d in diffs for w in d['wheels'].values()]
  features=[w for d in diffs for w in d['fittings']]
  rig=read(step/'rolling.json')
  total=sum(q['states']-(26 if k.startswith('F') else 1)for d in diffs for k,q in d['arches'].items())
  lines+=['','### Fittings, driver position and rolling assemblies','',
   f'Cut {len(apertures)} side openings through their body panels. All {sum(q["edges"]for q in apertures):,} opening edges meet a return surface with the opposite winding. Mapped {len(features)} centres of the mirrors, handles, fuel doors and vents onto the two fixed photographic views. The mean error is {statistics.mean(q["error"] for q in features):.2f} px at 800 px. The largest remaining errors include perspective and camera fit.',
   '',
   '| Car | Wheel style | Caliper to wheel | Caliper to rotor | Fittings, mean offset |',
   '| --- | --- | ---: | ---: | ---: |']
  for car,d,part in zip(specs,diffs,rig):
   gap=lambda k:min(a[k]for a in d['wheels'].values())
   lines.append(f'| {car["title"]} | {part["type"]} | {gap("spinningWheelToCaliperMM"):.2f} mm | {gap("rotatingDiscToCaliperMM"):.3f} mm | {statistics.mean(a["error"]for a in d["fittings"]):.2f} px |')
  lines+=['',
   'Each tyre now has model-specific sidewall art and grooves cut into the tread. The spokes, rim, wheel bolts and discs rotate inside the hub while the calipers follow the steering. The radius and width checks use the exported triangles. The disc and caliper dimensions are modelling estimates.',
   '',
   f'Compared the body with a convex tyre envelope at rest, at 25 steering positions per front wheel and at {total:,} moving wheel positions at 120 Hz. Tested one circuit lap per model. Results cover those poses and a numerical tolerance of 0.16 mm. Load-dependent tyre deformation, curb strikes and all possible accidents are outside this test.',
   '',
   'The new Driver view uses the eye position stored with each GLB. Steering follows rack displacement. Speed and tachometer needles follow live speed and rpm, including the anticlockwise instrument on the 2005 Vantage. The two most recent cabins include a working circuit display. Other switchgear and small dials are decorative. [Source manifest](../../../../refs/motor25) · [Wheel sweep](../../../../docs/Wheel-sweep.json) · [HD sweep](../../../../docs/Wheel-sweep-HD.json)',
   '',
   'For the moving test use `node tests/travel.cjs 8 9 10 11 12 13 14` from apex. In road, compile the two Rust libraries using the headers in `arches.py` and `wheelcheck.py`. Run `python arches.py draft verify --all`, `python wheelcheck.py draft verify` and `python trimcheck.py draft verify`. The body solver in `sweep.rs` prunes boxes only when a support plane separates the entire node. Its test suite compares the tree to a direct triangle search.']
 lines+=['','### Reproduce the measurements','',
  'Use the commit that first contains this folder. The hashes in [sources.json](sources.json) identify the modelling and review files. To produce the body, use Python with NumPy, SciPy, Shapely 2.1 or later, Pillow and the project’s native visibility tracer. The comparison scripts also use OpenCV, ModernGL with EGL and the native silhouette scanner. Run these checks from the road source folder after rebuilding the corresponding GLBs.','',
 'Use `python progression.py draft verify` and `python leaks.py draft verify` after compiling the local Rust helper as described in [leaks.py](../../../../road/leaks.py). Each path under `dev/road05/verify` is a fresh measurement. Published checkpoint masters are available separately in the [game releases](https://github.com/Thor2709/Cars-Racing/releases).']
 for car,d in zip(specs,diffs):
  i=car['id'];folder=f'{i:02}'
  lines+=['',f"## {car['title']}",'',f"![Secondary view]({folder}/Oblique.jpg)",'',' · '.join(f'[{Path(k).stem}]({folder}/{k})' for k in d['renders']+['outline.png','second.png','measure.json'])]
 (out/'README.md').write_text('\n'.join(lines)+'\n')
 print(phase,len(diffs),'largest exposed area',max(d['inspection']['worst']['largest']for d in diffs),flush=True)
if __name__=='__main__':collect(int(sys.argv[1]))
