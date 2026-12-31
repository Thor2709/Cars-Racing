"""Check full-resolution public stills. Record source and decoded dimensions.
No proxy, login, key or account is used. Originals are kept in a separate
reference directory, never in a game build or public repository.
"""
from pathlib import Path
import sys,os,json,hashlib,subprocess,urllib.parse as url,concurrent.futures,time
from PIL import Image
root=Path(__file__).resolve().parent
cache=Path(os.environ.get('PHOTO_REVIEW',root))/'photos'
cache.mkdir(exist_ok=True,parents=True)
def group(rows):
 # Single request at a time per photo source, stopping on a rate limit.
 results=[]
 spacing=max(.15,float(os.environ.get('PHOTO_SPACING','0.6')))
 previous=0
 for name,uri in rows:
  path=cache/name
  assert path.parent==cache and name[0].isalnum()and not path.is_symlink()
  u=url.urlsplit(uri)
  assert u.scheme=='https' and not u.username and not u.password
  if not path.exists():
   # Pace each origin independently, including requests that fail.
   delay=previous+spacing-time.monotonic()
   if delay>0:time.sleep(delay)
   previous=time.monotonic()
   q=path.with_suffix('.download')
   r=subprocess.run(['curl','--max-time','45','--max-filesize','37748736','--fail','-LsS','--proto','=https','--proto-redir','=https',
    '--user-agent','ApexRunReference/0.5 (https://github.com/Thor2709/Cars-Racing; model photo checks)','-w','%{http_code}','-o',str(q),uri],capture_output=True,text=True)
   if r.returncode:
    print(name,r.stdout,flush=True)
    if r.stdout in ('429','503','403','402'):break
    continue
  else:q=path
  try:
   with Image.open(q)as im:
    w,h=im.size;fmt=im.format
    assert w>100 and h>100
    im.verify()
  except (OSError,ValueError,AssertionError):
   print(name,'invalid',flush=True)
   continue
  if q!=path:q.replace(path)
  with path.open('rb')as f:tag=hashlib.file_digest(f,'sha256').hexdigest()
  results.append(dict(photo=name,url=uri,width=w,height=h,format=fmt,bytes=path.stat().st_size,sha256=tag))
  print(name,w,h,flush=True)
 return results
def go(n):
 by_host={}
 for line in (root/('motor'+n)).read_text().splitlines():
  key,uri=line.split(' ',1)
  assert key.startswith('photos/')
  by_host.setdefault(url.urlsplit(uri).hostname,[]).append((key.split('/')[-1],uri))
 with concurrent.futures.ThreadPoolExecutor(max_workers=5)as pool:
  results=[r for bucket in pool.map(group,by_host.values())for r in bucket]
 out=root/'parsed'/('photo'+n+'.json')
 out.write_text(json.dumps(results,indent=1)+'\n')
 print('Valid',len(results),'Above 1080p',sum(a['width']>=1920 and a['height']>1080 for a in results),flush=True)
if __name__=='__main__':go(sys.argv[1])
