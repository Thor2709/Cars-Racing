"""Stage large *new* immutable resources on a first-parent chain.
Keep the live HTML and scripts unchanged on each intermediate tree. The
already checked commit is retained as a parent of the final identical tree.
This helper makes no network calls. Run in the separate Site checkout.
"""
from pathlib import Path
import os, subprocess, tempfile, json

base=Path.cwd()
assert base.name=='apex-zandvoort'
assert json.loads((base/'.openai/hosting.json').read_text())['project_id'].startswith('appgprj_')
def git(*a,data=None):
 return subprocess.check_output(['git','-c','user.name=Apex Run','-c','user.email=build@localhost',*a],input=data).decode().strip()
assert not git('status','--porcelain')
target=git('rev-parse','HEAD')
tip=git('rev-parse','origin/main')
git('merge-base','--is-ancestor',tip,target)
assert git('branch','--show-current')=='main'
new=git('diff','--name-only','--no-renames','--diff-filter=A',tip,target,'--','dist/masters/','dist/assets/').splitlines()
new=[p for p in new if p!='dist/masters/catalogue.json']
rows={line.split('\t')[1]:line for line in git('ls-tree','-r',target).splitlines()}
batches=[];pack=[];n=0
for p in new:
 size=(base/p).stat().st_size
 assert 0<size<24000000
 if n+size>54800000:
  batches.append(pack);n=0;pack=[]
 pack.append(rows[p]);n+=size
if pack:batches.append(pack)
if len(batches)<2:raise SystemExit('No large sets to stage')
tree=git('rev-parse',target+'^{tree}')
with tempfile.TemporaryDirectory() as tmp:
 os.environ['GIT_INDEX_FILE']=str(Path(tmp)/'resources')
 git('read-tree',tip)
 for i,batch in enumerate(batches,1):
  git('update-index','--index-info',data=('\n'.join(batch)+'\n').encode())
  tip=git('commit-tree',git('write-tree'),'-p',tip,'-m',f'Stage immutable assets {i} of {len(batches)}')
  print(i,len(batch),tip)
 final=git('commit-tree',tree,'-p',tip,'-p',target,'-m','Deliver verified game and model set')
 del os.environ['GIT_INDEX_FILE']
git('merge','--ff-only',final)
assert git('rev-parse','HEAD^{tree}')==tree and not git('status','--porcelain')
