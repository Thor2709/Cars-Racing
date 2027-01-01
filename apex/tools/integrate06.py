"""Install the tested checkpoint while preserving the previous developer inputs."""
import os,hashlib,json,sys
from pathlib import Path as P
root=P(__file__).resolve().parents[1]
fromdir=root/'dev'/'paddock06'
tag=sys.argv[1]
assert tag.isalnum()and len(tag)<=7
saved=root/'dev'/('before-'+tag)
assert not saved.exists(),saved
def checksum(p):
 with p.open('rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
assert len(json.loads((fromdir/'build'/'production.json').read_text()))==9
assert (fromdir/'build'/'vehicles.js').stat().st_size>40000000
assert (fromdir/'build'/'play.html').stat().st_size>40000000
plan={}
def collect(rel):
 a=fromdir/rel;b=root/rel
 assert a.is_file()and not a.is_symlink()
 if b.exists()and (b.samefile(a)or checksum(a)==checksum(b)):return
 plan[str(rel)]=checksum(a)
for sub in ['build','road/models','road/output','cars/output']:
 for a in (fromdir/sub).rglob('*'):
  if a.is_file()and not a.is_symlink():collect(a.relative_to(fromdir))
for name in ['tests/bench.cjs','tests/startup06.cjs','tests/hosted.cjs','tools/cards06.cjs']:collect(name)
saved.mkdir()
for item in plan:
 b=root/item
 if b.exists():
  assert not b.is_symlink()
  q=saved/item;q.parent.mkdir(parents=True,exist_ok=True)
  os.link(b,q)
(saved/'to.json').write_text(json.dumps(plan,indent=1)+'\n')
for item,h in plan.items():
 b=root/item
 b.parent.mkdir(parents=True,exist_ok=True)
 n=b.with_name(b.name+'.next')
 os.link(fromdir/item,n)
 n.replace(b)
 assert checksum(b)==h
print('Installed',len(plan),'files',len(list((root/'build/models').glob('*.glb'))),'cars')
