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
 meta=json.loads(z.read('CHECKPOINT.json'))
 tag='checkpoint-'+meta['checkpoint']
 assert re.fullmatch('[a-zA-Z0-9_-]+',tag)
 idx=Path(tmp)/'.idx'
 os.environ.update(GIT_DIR=repo,GIT_INDEX_FILE=str(idx),GIT_WORK_TREE=tmp)
 git('read-tree','--empty')
 files={}
 for item in z.infolist():
  src=Path(item.filename)
  assert not src.is_absolute() and '..' not in src.parts and '.git' not in src.parts
  assert src.parts[0] in {'ThreeJS','Reports','Hosted','CHECKPOINT.json','START-HERE.txt'}
  raw=z.read(item)
  if len(src.parts)>1:assert hashlib.sha256(raw).hexdigest()==meta['sha256'][item.filename]
  assert len(raw)<100*1024**2
  dest=Path(tmp)/src
  dest.parent.mkdir(exist_ok=True,parents=True)
  dest.write_bytes(raw)
  if (item.external_attr>>16)&0o111:dest.chmod(0o755)
  files[item.filename]=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
 os.chdir(tmp)
 git('add','-f','--',*sorted({k.split('/')[0] for k in files}))
 tree=git('write-tree')
 tracked={v.split('\t')[1]:v.split('\t')[0].split()[-1] for v in git('ls-tree','-r',tree).splitlines()}
 assert tracked==files and len(files)==meta['files']+2
 already=git('tag','-l',tag)
 if already:assert tree==git('rev-parse',tag+'^{tree}')
 else:
  sha=git('commit-tree',tree,'-m','Complete Three.js build and offline game for '+tag)
  git('tag',tag,sha)
 print(tag,git('rev-parse',tag),len(files),'blobs verified')

