"""Download a short selection of public photo references, one at a time.
Writes only valid images. Stop on a rate limit. Reuse valid images already on disk.
"""
from pathlib import Path
import hashlib,subprocess,sys,time,urllib.parse
from PIL import Image

agent='ApexRunReference/0.4 (https://github.com/Thor2709/Cars-Racing; matching road-car details)'
def inspect(p):
 try:
  with Image.open(p) as im:
   w,h=im.size
   im.verify()
   return w,h
 except (OSError,ValueError,SyntaxError):return None
def take(name,url):
 p=Path(name)
 assert p.parent==Path('real') and not p.is_symlink()
 u=urllib.parse.urlparse(url)
 assert u.scheme=='https' and u.hostname=='upload.wikimedia.org' and u.path.startswith('/wikipedia/commons/')
 if inspect(p):return False
 temp=p.with_suffix(p.suffix+'.download')
 res=subprocess.run(['curl','--user-agent',agent,'--proto','=https','--fail','--max-time','80','-sS','-w','%{http_code}','-o',temp,url],capture_output=True,text=True)
 if res.stdout in ['403','429','503']:raise SystemExit('Pausing after '+res.stdout+' from '+u.hostname)
 if res.returncode or not inspect(temp):
  print(name,'unavailable',res.stdout,flush=True);return True
 assert not p.exists() or p.read_bytes()[:20].lstrip().lower().startswith((b'<!doctype html',b'<html')) or p.stat().st_size<256
 temp.replace(p)
 print(name,inspect(p),hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
 return True
if __name__=='__main__':
 next_item=0
 for line in Path(sys.argv[1]).read_text().splitlines():
  name,url=line.split()
  if inspect(Path(name)):continue
  if next_item>time.monotonic():time.sleep(next_item-time.monotonic())
  if take(name,url):next_item=time.monotonic()+17

