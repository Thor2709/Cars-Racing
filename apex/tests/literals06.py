"""Measure literal contexts in raw 8 MiB LZMA2. Reuse the byte-identical
GLB streams and JPEGs in the cache from storage06.cjs, remove no assets.
Usage from apex: python tests/literals06.py first earlierFilm earlierRoad
"""
import hashlib,json,lzma,struct,sys,os,time
from pathlib import Path
def filt(lc=3,pb=2,preset=6):
 return [{'id':lzma.FILTER_LZMA2,'preset':preset,'dict_size':8388608,'lc':lc,'lp':0,'pb':pb}]
def expand(wire):return lzma.decompress(wire,format=lzma.FORMAT_RAW,filters=filt())
def study(rows,cache,dest):
 results=[]
 for row in rows:
  name=row['input']+('-hd-2.ar' if row['hd'] else '-std-3.ar')
  raw=(cache/name).read_bytes()
  assert hashlib.sha256(raw).hexdigest()==row['digest']
  _,_,size,n=struct.unpack_from('<4I',raw,16)
  skip=16*(1+struct.unpack_from('<I',raw,12)[0])
  part=raw[skip:skip+n];base=expand(part)
  assert n==row['geometry'] and len(base)==size
  samples=[dict(lc=3,pb=2,preset=6,size=n)]
  for c,pb,preset in [(0,0,6),(2,0,6),(1,1,6),(3,2,6|lzma.PRESET_EXTREME)]:
   start=time.monotonic()
   wire=lzma.compress(base,format=lzma.FORMAT_RAW,filters=filt(c,pb,preset))
   assert expand(wire)==base
   samples.append(dict(lc=c,pb=pb,preset=preset,size=len(wire),duration=round(time.monotonic()-start,3)))
  results.append(dict(i=row['i'],hd=row['hd'],input=row['input'],bytes=row['bytes'],geometry=n,samples=samples))
  print(row['i'],'HD' if row['hd'] else 'Race',*[r['size'] for r in samples],flush=True)
  dest.write_text(json.dumps(results,indent=1)+'\n')
if __name__=='__main__':
 folder=Path('dev/transport06')
 rows=[r for item in sys.argv[2:] for r in json.loads((folder/(item+'.json')).read_text())]
 study(sorted(rows,key=lambda r:(r['hd'],r['i'])),Path(os.environ['APEX_CODEC_CACHE']),folder/(sys.argv[1]+'.json'))
