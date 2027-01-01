"""Evaluate lossless codecs against an unchanged, previously hosted folder.
Measure the real files, including already-compressed formats and track geometry.
"""
from pathlib import Path
import json,sys,zlib,lzma,gzip,hashlib,time
import zstandard
root=Path(__file__).resolve().parents[1]
stage=Path(sys.argv[1]).resolve()
out=Path(sys.argv[2]).resolve()
out.mkdir(exist_ok=True,parents=True)
raw={'id':lzma.FILTER_LZMA2,'preset':6,'dict_size':8<<20}
def L(b):return lzma.compress(b,format=lzma.FORMAT_RAW,filters=[raw])
def unL(b):return lzma.decompress(b,format=lzma.FORMAT_RAW,filters=[raw])
Z=zstandard.ZstdCompressor(level=18,write_checksum=False)
def g(b):return gzip.compress(b,compresslevel=9,mtime=0)
def z(b):return Z.compress(b)
def h(b):return hashlib.sha256(b).hexdigest()
def study(base):
 entries={}
 start=time.time()
 for p in sorted((stage/'assets').rglob('*')):
  if not p.is_file():continue
  k=p.relative_to(stage/'assets').as_posix().removesuffix('.gz.bin')
  b=(root/'build'/k).read_bytes()
  v=p.read_bytes()
  assert (gzip.decompress(v) if p.name.endswith('.gz.bin') else v)==b
  best=('raw',b)
  sizes={'raw':len(b),'current':len(v)}
  for name,encode,decode in [('gzip',g,gzip.decompress),('zstd',z,zstandard.ZstdDecompressor().decompress),('lzma',L,unL)]:
   packed=encode(b)
   assert decode(packed)==b
   sizes[name]=len(packed)
   if len(packed)<len(best[1]):best=(name,packed)
  if len(best[1])>=min(len(v),len(b)*.999):
   best=('gzip',v) if len(v)<len(b) else ('raw',b)
  path=out/(k+'.wire');path.parent.mkdir(exist_ok=True,parents=True)
  if best[0] not in ('raw',):path.write_bytes(best[1])
  entries[k]={'rawHash':h(b),'wireHash':h(best[1]),'codec':best[0],**sizes,'best':len(best[1])}
  print(k,len(b),len(v),best[0],len(best[1]),round(time.time()-start,2),flush=True)
  (out/'size.json').write_text(json.dumps(entries,indent=1)+'\n')
 for key in sizes.keys()|{'best'}:
  print(key,sum(x[key] for x in entries.values()))
if __name__=='__main__':study(stage)
