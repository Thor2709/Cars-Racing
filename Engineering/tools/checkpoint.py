"""Assemble selected, reproducible project material into a separate git checkout, without deleting local files."""
from pathlib import Path
import os,re,sys,shutil,hashlib,json
root=Path(__file__).resolve().parents[2]
app=root/'apex'
out=Path(sys.argv[1]).resolve()
if not (out/'.git').exists() or out==root:raise SystemExit('Supply the separate Git working tree')
parts=set(sys.argv[2:]) or {'app','media','mesh','studio','data'}
def install(src,dst=None):
 src=Path(src)
 if not src.is_file() or src.is_symlink():return
 if src.stat().st_size>98000000: raise ValueError('Use a release asset for '+str(src))
 if src.suffix in ('.cjs','.js','.rs','.cpp','.py','.sh','.md','.txt','.json','.html','.in') or re.match(r'(round|motor)\d+$',src.name):
  s=src.read_text()
  if src.suffix=='.py':
   # Matrix multiplication in Python can resemble an email address. Inspect textual content.
   import tokenize,io
   s='\n'.join(t.string for t in tokenize.generate_tokens(io.StringIO(s).readline) if t.type in (tokenize.COMMENT,tokenize.STRING))
  if re.search(r'(?i)(?:(?:github_pat_|ghp_)[\dA-Za-z_]{12,}|api[_-]?key=\S{9,}|[?&](?:token|signature)=\S{9,}|-----BEGIN (?:RSA |EC )?PRIVATE KEY|authorization:\s*bearer\s*[a-z0-9_-]{12,}|\b[A-Z0-9][A-Z0-9+._-]+@[A-Z\d._-]+\.\w{2,})',s):
   print('Skipped for inspection',src.relative_to(root),flush=True);return
 dest=out/(src.relative_to(root) if dst is None else dst)
 dest.parent.mkdir(exist_ok=True,parents=True)
 if dest.exists() and dest.stat().st_size==src.stat().st_size and dest.stat().st_mtime_ns==src.stat().st_mtime_ns:return
 # Immutable media may also be stored in the local render or review cache.
 # Publish by replacement, never by writing into an existing shared inode.
 tmp=dest.with_name(dest.name+'.pending-copy')
 if tmp.exists() or tmp.is_symlink():raise FileExistsError(tmp)
 # Allow verified immutable inspection pairs and atomically swapped candidates
 # to share storage on a single scratch volume. Normal installations copy.
 shared=src.suffix in ('.glb','.pdf') or src.is_relative_to(app/'media/film/06') or any(
      src.is_relative_to(app/group/'revision06') for group in ['road','cars'])
 if shared and src.suffix in ('.glb','.jpg','.pdf') and os.getenv('APEX_LINK_MEDIA')=='1' and src.stat().st_dev==dest.parent.stat().st_dev:
  os.link(src,tmp)
 else:shutil.copy2(src,tmp)
 os.replace(tmp,dest)
def fromdir(base,groups,skip=()):
 base=Path(base)
 for pattern in groups.split():
  for f in sorted(base.glob(pattern)):
   if f.name in skip or '__pycache__' in f.parts or f.name.startswith('.') or f.name.endswith('.tmp.cjs'):continue
   install(f)
if 'app' in parts:
 fromdir(app/'lab','**/*.rs **/*.wasm **/*.js **/*.cjs **/*.py **/*.sh **/*.json **/*.csv **/*.md **/*.wav **/*.diff **/*.psv')
 install(app/'docs/README.md','README.md')
 (out/'.gitignore').write_text('node_modules/\n__pycache__/\n*.pyc\n*.so\n*.pending.jpg\napex/build/play.html\napex/build/vehicles.js\napex/build/dist/\napex/cars/tmp/\napex/track/cache/\napex/release/\n.env*\n.DS_Store\n')
 fromdir(app/'docs','*.md *.csv *.json DynamicsSources*.txt Rust*.txt')
 fromdir(app/'build','*.js *.cjs *.sh *.rs engine.wasm acoustics.wasm voice-bank.bin transport.wasm transport/Cargo.toml transport/Cargo.lock transport/src/*.rs *.json *.woff2 *-LICENSE index.html survey.txt swarf.webp models/credits.json env/* packed/*',{'vehicles.js'})
 fromdir(app/'tests','*.cjs *.js *.py *.rs')
 fromdir(app/'show','*.cjs *.in *.md report/*.json report/*.jpg')
 fromdir(app/'track','*.rs *.py *.cjs *.md *.cpp')
 fromdir(app/'tools','*.py *.cjs *.json *.rs',{'static-publish.cjs'})
 fromdir(app/'refs','round[0-9]* motor[0-9]* motorsky* dawns* *.py *.psv')
 fromdir(app/'cars','src/*.rs src/*.c src/*.cpp src/*.py src/*.glsl *.sh *.json align/*')
 fromdir(app/'astro','*.mjs *.cjs *.js *.json *.md')
 fromdir(app/'road','*.cjs *.mjs *.py *.js *.json *.rs *.csv *.md p2-cameras.txt p2-cross.txt *.glsl src/* matches/*.json')
 fromdir(root/'Zandvoort','*.txt')
if 'candidates' in parts:
 fromdir(app/'road','revision06/*.glb textures/*r6.png textures/15.png textures/16.png')
 fromdir(app/'cars','revision06/*.glb textures/7-0-*.base textures/7-0-*.metal')
if 'updates' in parts:
 fromdir(app/'media/audio','**/*.mp3 **/*.json **/*.csv **/*.md')
 fromdir(app/'docs','*.md')
 fromdir(app/'tools','interval.cjs checkpoint.py')
 fromdir(app/'media/updates','*.jpg *.pdf')
 fromdir(app/'media/road/06','*.jpg *.svg *.md')
 fromdir(app/'media/race/06','*.jpg *.png *.json *.md')
 fromdir(app/'media/race/07','*.jpg *.png *.json *.md')
 fromdir(app/'media/race/08','*.jpg *.png *.json *.md')
 fromdir(app/'media/race/10','*.jpg *.png *.json *.md')
 if (app/'media/race/11').exists():fromdir(app/'media/race/11','*.jpg *.png *.json *.md')
 if (app/'media/race/12').exists():fromdir(app/'media/race/12','*.jpg *.png *.json *.md')
 fromdir(app/'media/film/06','**/*.jpg **/*.json **/*.md')
 fromdir(app/'media/track/06','**/*.jpg **/*.png **/*.json **/*.md')
if 'details' in parts:
 fromdir(app/'road','*.py *.json *.rs *.cjs textures/*.png')
 fromdir(app/'media/road/05/details','**/*.jpg *.json *.md')
 fromdir(app/'tools','checkpoint.py edge-report.py')
 fromdir(app/'docs','*.md')
if 'lamps' in parts:
 fromdir(app/'media/road/05/lamps','**/*.jpg **/*.json **/*.md **/*.svg')
if 'album' in parts:
 install(app/'docs/README.md','README.md')
 fromdir(app/'docs','*.md')
 fromdir(app/'tools','checkpoint.py')
 install(app/'release/Compare.html','apex/show/Compare.html')
if 'media' in parts:
 m=app/'media'/'track';m.mkdir(exist_ok=True,parents=True)
 for j,(k,slug) in enumerate(zip(['area486','area510','area500','area547','track-57','area1287','area924'],['paddock','transporters','service','straight','finish-line','sunset','arena'])):
  files=list((app/'dev/yard').glob(k+'*.jpg'))
  if files:shutil.copy2(files[0],m/('%02d-%s.jpg'%(j+1,slug)))
 for sub in ['r188','masters']:
  for f in (app/'dev'/sub).glob('*.jpg'):install(f,'apex/media/'+sub+'/'+f.name)
 for k in ['track','film','road','gallery','race','inspect']:
  fromdir(app/'media'/k,'**/*.jpg **/*.webp **/*.png **/*.json **/*.csv **/*.md')
if 'mesh' in parts:
 fromdir(app/'build','models/*.glb')
 fromdir(app/'cars','output/*.glb textures/*')
 fromdir(app/'road','first/*.glb models/*.glb output/*.glb textures/*')
 fromdir(root/'grid8/models','*.glb *.json')
if 'studio' in parts:
 fromdir(root/'workshop','src/*.py src/*.cpp src/*.rs src/*.js src/*.cjs src/*.c *.md *.csv *.json fit/*.json fit/*.png models/*.glb')
 fromdir(app/'show','full/*/lens.json')
 for k in ['fit','cache']:
  sym=out/'apex/cars'/k
  if not sym.exists() and not sym.is_symlink():sym.symlink_to('../../workshop/'+k)
 sy=out/'apex/grid8'
 if not sy.exists() and not sy.is_symlink():sy.symlink_to('../grid8')
if 'data' in parts:
 fromdir(root/'Zandvoort','*.txt *.json Circuit/*.LAZ')
 fromdir(app/'refs/pdok','*.json *.jpg *.tif',{'test0.tif','test1.tif','test2.tif'})
 print('Included survey subset and source manifests')
for num,key in enumerate(['body1','glass2','faces3','hardware4','finish5'],1):
 if key in parts:
  # Snapshot the tested surface inputs, even if the next round has begun.
  capture=app/'dev/road05'/key/'source'
  proofs=app/'media/road/05'/f'{num:02}'
  manifest=json.loads((proofs/'sources.json').read_text())
  for name,expected in manifest.items():
   src=capture/name
   assert name==src.name and src.is_file()
   assert hashlib.sha256(src.read_bytes()).hexdigest()==expected
   install(src,Path('apex/road')/name)
  fromdir(proofs,'**/*.jpg **/*.png **/*.md **/*.json')
  fromdir(app/'tools','coach-stage.py checkpoint.py match-board.cjs')
  if num>=3:fromdir(app/'refs','motor24')
  if num>=4:
   fromdir(app/'refs','motor25')
   fromdir(app/'road','textures/*.png')
   fromdir(app/'tests','driverseat.cjs driverseat.js travel.cjs')
   fromdir(app/'tools','wheel-proof.py')
   fromdir(app/'docs','Wheel-sweep*.json Handling.json Suspension-races.json')
   fromdir(app/'build','engine.wasm *.rs *.js',{'vehicles.js'})
  fromdir(app/'docs','*.md')
print('Prepared',*sorted(parts),flush=True)
