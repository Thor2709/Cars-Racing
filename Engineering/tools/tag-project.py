"""Create a Git tag for a single downloadable archive, avoiding changes to main or its index.
Run from the repository with the entire original archive as first argument.
"""
import hashlib,os,json,sys,subprocess,zipfile,tempfile,re
from pathlib import Path
archive=Path(sys.argv[1]).resolve()
perms=['-c','user.name=Apex Run','-c','user.email=build@localhost','-c','core.autocrlf=false']
def git(*args,data=None):
 return subprocess.check_output(['git',*perms,*args],input=data).strip().decode('utf-8')
repo=git('rev-parse','--absolute-git-dir')
assert git('remote','get-url','origin')=='https://github.com/Thor2709/Cars-Racing.git'
with zipfile.ZipFile(archive) as z,tempfile.TemporaryDirectory() as tmp:
 if 'SNAPSHOT.json'in z.namelist():
  meta=json.loads(z.read('SNAPSHOT.json'))
  record=json.loads(Path(sys.argv[2]).read_bytes())
  assert record['snapshot']==meta
  meta['checkpoint']=meta['version']
  meta['sha256'].update(record['extra'])
  meta['files']=len(meta['sha256'])-2
  assert record['files']==len(meta['sha256']) and set(meta['sha256'])==set(z.namelist())
 else:meta=json.loads(z.read('CHECKPOINT.json'))
 tag='checkpoint-'+meta['checkpoint']
 assert re.fullmatch('[a-zA-Z0-9_-]+',tag)
 idx=Path(tmp)/'.idx'
 os.environ.update(GIT_DIR=repo,GIT_INDEX_FILE=str(idx),GIT_WORK_TREE=tmp)
 git('read-tree','--empty')
 files={}
 # Send new blobs directly to Git. Only one archive member is held in
 # memory, even when a full release is hundreds of megabytes.
 entries=[]
 known=set(git('rev-list','--objects','--all','--no-object-names').splitlines())
 for item in z.infolist():
  src=Path(item.filename)
  assert not src.is_absolute() and '..' not in src.parts and '.git' not in src.parts
  assert src.parts[0] in {'ThreeJS','Reports','Hosted','Engineering','SNAPSHOT.json','CHECKPOINT.json','START-HERE.txt'}
  raw=z.read(item)
  if len(src.parts)>1 or item.filename in meta['sha256']:assert hashlib.sha256(raw).hexdigest()==meta['sha256'][item.filename]
  assert len(raw)<100*1024**2
  name=item.filename
  assert not set('\r\n\t\0').intersection(name) and name not in files
  blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
  if blob not in known:
   written=git('hash-object','-w','--stdin',data=raw)
   assert written==blob
   known.add(blob)
  mode='100755' if (item.external_attr>>16)&0o111 else '100644'
  entries.append(f'{mode} {blob}\t{name}\n')
  files[name]=blob
 os.chdir(tmp)
 git('update-index','--index-info',data=''.join(entries).encode('utf8'))
 tree=git('write-tree')
 tracked={v.split('\t')[1]:v.split('\t')[0].split()[-1] for v in git('ls-tree','-r',tree).splitlines()}
 assert tracked==files and len(files)==meta['files']+2
 already=git('tag','-l',tag)
 if already:assert tree==git('rev-parse',tag+'^{tree}')
 else:
  sha=git('commit-tree',tree,'-m','Complete Three.js build and offline game for '+tag)
  git('tag',tag,sha)
 print(tag,git('rev-parse',tag),len(files),'blobs verified')

