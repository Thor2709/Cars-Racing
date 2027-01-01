"""Rejoin and verify all uploaded packs. No file outside the manifest is used."""
import os,sys,hashlib,json,zipfile as z,copy,re
from pathlib import Path as P
code=sys.argv[1];assert re.fullmatch('[0-9a-zA-Z-]+',code)
root=P(sys.argv[2]);dest=P(sys.argv[3]);dest.mkdir(exist_ok=True)
index=json.loads((root/(code+'-complete.json')).read_bytes())
expect=dict(index['snapshot']['sha256'],**index['extra'])
target=dest/('Apex-Run-ThreeJS-'+code+'.zip')
tmp=target.with_suffix('.part')
assert len(expect)==index['files'] and not target.exists() and not tmp.exists()
def sha(f):
 with f.open('rb')as inp:return hashlib.file_digest(inp,'sha256').hexdigest()
written=set()
with z.ZipFile(tmp,'w')as dst:
 for name,info in index['archives'].items():
  assert P(name).name==name and re.fullmatch('[A-Za-z0-9-]+.zip',name)
  f=root/name;assert sha(f)==info['sha256']
  with z.ZipFile(f)as src:
   for entry in src.infolist():
    k=entry.filename
    assert k not in written and k in expect and '..'not in P(k).parts and not P(k).is_absolute()
    raw=src.read(k)
    assert hashlib.sha256(raw).hexdigest()==expect[k]
    dst.writestr(copy.copy(entry),raw,compress_type=entry.compress_type,compresslevel=2 if entry.compress_type==8 else None)
    written.add(k)
  print(name,len(written),flush=True)
assert written==set(expect)
with z.ZipFile(tmp)as check:
 for k,h in expect.items():
  with check.open(k)as f:assert hashlib.file_digest(f,'sha256').hexdigest()==h
tmp.replace(target)
summary=dict(checkpoint=code,files=len(written),bytes=target.stat().st_size,sha256=sha(target))
print(summary,flush=True)
target.with_suffix('.json').write_text(json.dumps(summary,indent=1)+'\n')
