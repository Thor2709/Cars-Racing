"""Deterministic full Drive packages. Reuse a ZIP only when its bytes still match.
Run from apex with python tools/pack.py 08 dev/pit08a/dist /tmp/packs
The three roots restore in any order and have no duplicate paths.
"""
from pathlib import Path as P
import os,sys,json,hashlib,zipfile as z,re,stat
def digest(b):return hashlib.sha256(b).hexdigest()
def sha(p):
 with p.open('rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def safe_files(folder,globs=('*',)):
 for glob in globs:
  for f in sorted(folder.rglob(glob)):
   if not f.is_file()or '__pycache__' in f.parts:continue
   assert folder.resolve()in f.resolve().parents and not set(f.parts).intersection({'.git','.openai','.env','.npmrc'}),f
   yield f.relative_to(folder).as_posix(),f
def group(k):
 if k in ['ThreeJS/play.html','ThreeJS/vehicles.js']:return 'A-Offline'
 if k.startswith(('ThreeJS/node_modules/','ThreeJS/env/','Hosted/assets/env/','Hosted/assets/packed/','Hosted/masters/')) or k.startswith(('ThreeJS/packed/','ThreeJS/models/'))and k.endswith(('.glb','.webp','.bin')) or k in ('ThreeJS/sky.jpg','ThreeJS/terrain.bin','ThreeJS/aerial.jpg','ThreeJS/road.jpg','ThreeJS/swarf.webp'):return 'C-Assets'
 return 'B-Project'
def save(f,values):
 x=f.with_name(f.name+'.tmp')
 x.write_text(json.dumps(values,indent=1,ensure_ascii=False)+'\n')
 x.replace(f)
def run(code,web,dest,mode='all'):
 assert re.fullmatch('[0-9a-zA-Z-]+',code)
 out=P(dest);out.mkdir(exist_ok=True,parents=True)
 src={}
 for root,p in [('ThreeJS','build'),('Hosted',web),('Reports','docs')]:
  for k,f in safe_files(P(p)):src[root+'/'+k]=f
 assert sum('ThreeJS/' in k for k in src)>2000 and 'Hosted/index.html'in src
 sha256={k:sha(f)for k,f in src.items()}
 roots={'project':'Apex Run','version':code,'three':json.loads(P('build/node_modules/three/package.json').read_bytes())['version'],'files':len(src),'sha256':sha256}
 src['SNAPSHOT.json']=(json.dumps(roots,indent=1)+'\n').encode()
 src['START-HERE.txt']=('Apex Run   /   Zandvoort   /   '+code+'\n\nExtract A to play offline. Open ThreeJS/play.html in a WebGL 2 browser and keep vehicles.js next to it.\nExtract A, B and all C archives together to restore every source, runtime asset, dependency, website file and report in the snapshot.\nThreeJS/ holds the complete project. Use sh build.sh then node bundle.cjs or node site.cjs dist. Dependencies were installed for Linux x86-64. Use npm ci on another system. Serve Hosted/ by HTTP to use the web edition. See Reports/ for findings and limitations.\n').encode()
 # Keep research binaries distinct from the active build.
 if P('lab').exists():
  for k,f in safe_files(P('lab'),('*.rs','*.wasm','*.js','*.cjs','*.py','*.sh','*.json','*.csv','*.md','*.wav','*.diff','*.psv')):
   src['Engineering/lab/'+k]=f
 for k,f in safe_files(P('media/updates'),('*.jpg',)):
  if '-' in code and code.split('-')[-1].isdigit() and '-'+code.split('-')[-1]+'-' in k and k.startswith('2027-01-01-'):
   src['Engineering/Images/'+k]=f
 for version in ('10','11','12'):
  folder=P('media/race')/version
  if folder.is_dir():
   for k,f in safe_files(folder,('*.png','*.jpg','*.json','*.md')):
    src['Engineering/media/race/'+version+'/'+k]=f
 if P('media/audio').exists():
  for k,f in safe_files(P('media/audio'),('*.mp3','*.md','*.csv','*.json')):
   src['Engineering/media/audio/'+k]=f
 if P('docs/LastImages.json').is_file():
  for k in json.loads(P('docs/LastImages.json').read_bytes())['names']:
   f=P('media/updates')/k
   assert f.is_file() and P(k).name==k and k.endswith('.jpg')
   src['Engineering/Images/'+k]=f
  pdf=P('media/updates')/(k.rsplit('-',1)[0]+'-all.pdf')
  if pdf.is_file():src['Engineering/Images/'+pdf.name]=pdf
 # Also include the research and test programs used to reproduce the analysis.
 for folder,patterns in [('tests',('*.cjs','*.js','*.py','*.rs')),('tools',('*.py','*.rs','*.cjs')),('refs',('*.psv','dynamics.py'))]:
  for k,f in safe_files(P(folder),patterns):
   if f.name=='static-publish.cjs'or f.name.endswith('.tmp.cjs') or '/'in k:continue
   src['Engineering/'+folder+'/'+k]=f
 E={k:sha(f)if isinstance(f,P) else digest(f)for k,f in src.items() if k not in sha256}
 expect=dict(sha256,**E)
 inputs=out/'index.json'
 content={}
 # Use size of compressed members, keeping each archive below the upload limit.
 limit=104000000
 for name in ['A-Offline','C-Assets','B-Project']:
  if mode=='base'and name=='B-Project':continue
  existing=out/(code+'-base.json')
  if ((mode=='all'and name!='B-Project')or (mode=='base'and name=='C-Assets'))and existing.exists():
   chosen={k:v for k,v in json.loads(existing.read_bytes()).items()if '-'+name+'-' in k}
   files=set()
   for file,meta in chosen.items():
    assert sha(out/file)==meta['sha256']
    with z.ZipFile(out/file)as data:
     for k in data.namelist():
      assert group(k)==name and k not in files and expect[k]==digest(data.read(k)),k
      files.add(k)
   if chosen:
    assert files==set(k for k in src if group(k)==name)
    content.update(chosen)
    print('Rechecked',name,len(files),flush=True)
    continue
  stream=[(k,f)for k,f in sorted(src.items())if group(k)==name]
  start=0;part=0
  while start<len(stream):
   part+=1
   temp=out/(code+'-'+name+'.packing')
   checks={}
   with z.ZipFile(temp,'w')as pack:
    while start<len(stream):
     k,f=stream[start]
     raw=f.read_bytes()if isinstance(f,P)else f
     size=len(raw)+300+len(k)*2
     if checks and pack.fp.tell()+size+len(checks)*140>=limit and name!='A-Offline':break
     assert digest(raw)==expect[k],k
     file=z.ZipInfo(k);file.external_attr=((0o100755 if isinstance(f,P)and f.stat().st_mode & stat.S_IXUSR else 0o100644)<<16)
     method=z.ZIP_STORED if k.endswith(('.jpg','.webp','.png','.woff2','.zip','.bin','.ar'))else z.ZIP_DEFLATED
     pack.writestr(file,raw,compress_type=method,compresslevel=2 if method==8 else None)
     checks[k]=expect[k];start+=1
   assert temp.stat().st_size<104857600
   sig=sha(temp)
   with z.ZipFile(temp)as pack:
    assert len(pack.namelist())==len(checks)and all(digest(pack.read(k))==h for k,h in checks.items())
   label='Apex-Run-ThreeJS-'+(code if name!='C-Assets'else 'Shared')+'-'+name+('-%02d'%part if name=='C-Assets'or part>1 else '')
   key=label+'-'+sig[:12]+'.zip'
   path=out/key
   if path.exists():assert sha(path)==sig;temp.unlink()
   else:temp.rename(path)
   content[key]=dict(files=len(checks),bytes=path.stat().st_size,sha256=sig)
   print(key,content[key]['bytes'],len(checks),flush=True)
   save(out/(code+'-partial.json'),content)
 if mode!='base':
  assert sum(e['files']for e in content.values())==len(expect)
  save(out/(code+'-complete.json'),{'files':len(expect),'snapshot':roots,'extra':E,'archives':content})
 save(out/(code+'-'+mode+'.json'),content)
if __name__=='__main__':run(*sys.argv[1:])
