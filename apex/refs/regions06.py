"""Read public page metadata. Keep URLs and titles for visual review.
Within a sitemap record only relevant cars and further catalogue pages.
No service sign-in or private data is used.
"""
from survey import root,scan
from pathlib import Path
from urllib.parse import urlsplit
from concurrent.futures import ThreadPoolExecutor
from tempfile import NamedTemporaryFile
import time,sys,subprocess,re,json,html
relevant=re.compile(r'(?i)sitemap|sport.?wagon|commodore|holden-vf|ss-?v.?redline|v[-_]?70-?r|v70.{1,12}(awd|volvo|turbo)|porsche-944|porsche-930|730d|db5|vantage')
def pages(group):
 records={}
 for name,url in group:
  with NamedTemporaryFile() as f:
   q=subprocess.run(['curl','--max-time','38','--max-filesize','12582912','--proto','=https','--proto-redir','=https','-Lsf','--compressed',
    '-w','%{http_code}','-A','ApexRunReference/0.6 (https://github.com/Thor2709/Cars-Racing)','-o',f.name,url],capture_output=True,text=True)
   s=Path(f.name)
   if q.returncode:
    print(name,q.stdout,flush=True)
    if q.stdout in ('403','402','429','503'):break
   elif s.stat().st_size>210:
    data=s.read_bytes()
    if b'<loc>' in data:
     items=[html.unescape(r.decode('utf8','ignore')) for r in re.findall(b'<loc>([^<>]+)</loc>',data)]
     row=dict(title='Index',source=url,count=len(items),links=[[p,'']for p in items if relevant.search(p) and p.startswith('https://')],photos=[])
    else:
     row=scan(s,url)
    print(name,len(row['photos']),len(row['links']),row['title'][:76],flush=True)
    records[name]=row
  time.sleep(1.05)
 return records
def fetch(n):
 hosts={}
 for x in (root/('motor'+n)).read_text().splitlines():
  if not x:continue
  name,url=x.split()
  addr=urlsplit(url)
  assert name.startswith('pages/') and addr.scheme=='https'and addr.hostname and not addr.username and not addr.password
  hosts.setdefault(addr.hostname,[]).append((name[6:],url))
 with ThreadPoolExecutor(5) as pool:records={k:v for group in pool.map(pages,hosts.values()) for k,v in group.items()}
 (root/'parsed'/('survey'+n+'.json')).write_text(json.dumps(records,ensure_ascii=False,indent=1)+'\n')
 print('Valid pages',len(records))
if __name__=='__main__':fetch(sys.argv[1])
