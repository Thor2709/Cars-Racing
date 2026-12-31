"""Capture a complete game checkpoint and compare the archive to every source byte.
Run from apex. The third parameter identifies the static site source revision.
"""
import hashlib,json,zipfile,sys,os,re,subprocess
from pathlib import Path
tag,static,site_commit=sys.argv[1:4]
root=Path(__file__).resolve().parents[1]
game=root/'build';web=Path(static).resolve();out=root/'release'
out.mkdir(exist_ok=True)
label='Apex-Run-ThreeJS-'+tag
volume=Path(os.environ.get('APEX_ARCHIVE_DIR',out))
volume.mkdir(exist_ok=True,mode=0o700)
archive=volume/(label+'.zip')
staging=volume/(label+'.writing')
if archive.exists() or staging.exists():raise FileExistsError('Choose a new checkpoint or inspect the previous archive.')
if archive.exists():raise FileExistsError('Keep prior checkpoint archives')
assert re.fullmatch('[a-zA-Z0-9_-]+',tag)
version=json.loads((game/'node_modules/three/package.json').read_bytes())['version']
assert (game/'play.html').stat().st_size>5000000
assert (game/'vehicles.js').stat().st_size>5000000
assert (web/'index.html').exists()
def hashfile(f):
 with f.open('rb') as h:return hashlib.file_digest(h,'sha256').hexdigest()
if (web.parent/'.git').exists():
 git=lambda *args:subprocess.check_output(['git','-C',str(web.parent),*args]).decode().strip()
 assert git('rev-parse','HEAD')==site_commit and not git('status','--porcelain','--','dist')
files={}
for folder,source in [('ThreeJS',game),('Hosted',web),('Reports',root/'docs')]:
 for f in sorted(source.rglob('*')):
  if not f.is_file():continue
  assert source.resolve() in f.resolve().parents
  rel=f.relative_to(source)
  if set(rel.parts).intersection({'.git','.env','.npmrc','.openai'}):raise RuntimeError(f)
  files[folder+'/'+rel.as_posix()]=f
hashes={}
print('Archiving',len(files),'files from',game,flush=True)
with zipfile.ZipFile(staging,'w',allowZip64=True) as z:
 for k,f in files.items():
  hashes[k]=hashfile(f)
  method=zipfile.ZIP_STORED if f.suffix.lower() in ('.webp','.png','.woff2','.jpg','.zip','.mp3') else zipfile.ZIP_DEFLATED
  z.write(f,k,compress_type=method,compresslevel=2 if method!=zipfile.ZIP_STORED else None)
 snapshot={'game':'Apex Run','checkpoint':tag,'three':version,'static_commit':site_commit,'game_files':len([k for k in files if k.startswith('ThreeJS/')]),'files':len(files),'sha256':hashes}
 z.writestr('CHECKPOINT.json',json.dumps(snapshot,indent=2),compress_type=zipfile.ZIP_DEFLATED)
 z.writestr('START-HERE.txt',f"""Apex Run    /    Zandvoort    /    Checkpoint {tag}

Extract the entire archive and open ThreeJS/play.html in a WebGL 2 browser.
Keep ThreeJS/vehicles.js beside the HTML. The two need no server. The web app lives
in Hosted/. Serve that directory over HTTP for the web build.

ThreeJS/ holds the complete runtime project and Three.js {version}.
The archived node_modules were installed for Linux x86-64. To rebuild on a
different platform, run npm ci in ThreeJS/ first. Node can prepare either
target with node bundle.cjs or node site.cjs dist. Run sh build.sh with
a Rust toolchain for wasm32-unknown-unknown to rebuild the simulation.

The hashes in CHECKPOINT.json cover every copied file in the three named
directories. The original report records the scope and source credits.
The optional full-precision 4K masters are compressed in Hosted/masters/.\nTo extract ordinary GLBs offline run node ThreeJS/extract.cjs from this folder.
""")
print('Verifying bytes, checksums and ZIP CRCs',flush=True)
with zipfile.ZipFile(staging) as z:
 assert len(z.namelist())==len(files)+2
 assert json.loads(z.read('CHECKPOINT.json'))==snapshot and z.read('START-HERE.txt')
 for k,f in files.items():
  with z.open(k) as h:
   digest=hashlib.file_digest(h,'sha256').hexdigest()
  assert digest==hashes[k]==hashfile(f),k
staging.rename(archive)
summary={k:v for k,v in snapshot.items() if k!='sha256'}
summary.update(bytes=archive.stat().st_size,sha256=hashfile(archive),file=archive.name)
(out/(label+'.json')).write_text(json.dumps(summary,indent=2)+'\n')
print(summary,flush=True)
