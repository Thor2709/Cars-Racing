"""Compare a downloaded GitHub Source zip and the original archive, no extraction."""
import sys,zipfile,hashlib
from pathlib import Path
original,release=map(Path,sys.argv[1:3])
def fingerprint(src,flat):
 with zipfile.ZipFile(src) as z:
  def hashmember(f):
   with z.open(f) as b:return hashlib.file_digest(b,'sha256').digest()
  return {f.filename.split('/',1)[1] if flat else f.filename:hashmember(f)for f in z.infolist()if not f.is_dir()}
a=fingerprint(original,False)
b=fingerprint(release,True)
assert len(a)>1000
assert a==b,sorted(set(a.items()).difference(b.items()))[:2]
print('Release download verified',release,release.stat().st_size,len(a),'files')

