"""Push a large tagged tree in smaller fast-forward increments on a separate archive branch.
Main keeps the authoring workspace. The checkpoint tags expose the runnable snapshots.
"""
import subprocess,sys,os,re,tempfile
from pathlib import Path
tag='checkpoint-'+sys.argv[1]
assert re.fullmatch('checkpoint-[a-zA-Z0-9_-]+',tag)
repo='https://github.com/Thor2709/Cars-Racing.git'
branch='refs/heads/checkpoints'
def git(*args,data=None):
 return subprocess.check_output(['git','-c','user.name=Apex Run','-c','user.email=build@localhost','-c','pack.threads=2','-c','pack.window=2','-c','pack.compression=1',*args],input=data).decode('utf-8').rstrip('\n')
assert git('remote','get-url','origin')==repo
def remote(ref):
 q=git('ls-remote','origin',ref)
 return q.split()[0] if q else None
head=remote(branch)
target=git('rev-parse',tag)
print('Starting',tag,'at',head,'full:',target,flush=True)
tree=git('rev-parse',tag+'^{tree}')
def ls(rev):
 if not rev:return {}
 return {line.split('\t')[1]:line for line in git('ls-tree','-r',rev).splitlines()}
want=ls(tag)
current=ls(head)
batches=[];batch=[];total=0
# Limit requests by cumulative bytes of original blobs. The standalone file is one unit.
sizes={l.split()[2]:int(l.split()[3]) for l in git('ls-tree','-r','-l',tag).splitlines()}
for key,line in want.items():
 if current.get(key)==line:continue
 size=sizes[line.split()[2]]
 if batch and size+total>73000000:
  batches.append(batch);batch=[];total=0
 batch.append(line);total+=size
if batch:batches.append(batch)
if not batches and any(k not in want for k in current):batches.append([])
with tempfile.TemporaryDirectory() as loc:
 os.environ['GIT_INDEX_FILE']=str(Path(loc)/'scratch')
 if head:git('read-tree',head)
 else:git('read-tree','--empty')
 for n,b in enumerate(batches):
  if b:git('update-index','--index-info',data=('\n'.join(b)+'\n').encode())
  if n==len(batches)-1:git('read-tree',tag)
  nexttree=git('write-tree')
  step=git('commit-tree',nexttree,*(['-p',head] if head else []),'-m',tag+(' complete project' if nexttree==tree else f' files {n+1} of {len(batches)}'))
  print('Sending',n+1,len(batches),step,flush=True)
  git('push','origin',step+':'+branch)
  assert remote(branch)==step
  head=step
 assert git('rev-parse',head+'^{tree}')==tree
 if not remote('refs/tags/'+tag):git('push','origin',head+':refs/tags/'+tag)
 assert git('rev-parse',remote('refs/tags/'+tag)+'^{tree}')==tree
 print('Verified',tag,tree,len(want),flush=True)

