"""Public engineering reading list. Cache HTML and papers only in a private work directory.
The distributable index records origins and digests. It never bundles the papers.
"""
from pathlib import Path
import argparse,subprocess,json,os,re,hashlib,sys,concurrent.futures
from urllib.parse import urlparse
from bs4 import BeautifulSoup
path=Path(os.environ["STUDY"])/'ref'
path.mkdir(parents=True,exist_ok=True)
def get(pair):
 key,url=pair.split(None,1)
 assert url.startswith("https://") and re.fullmatch(r'[a-zA-Z0-9_-]+',key)
 record=path/(key+'.meta.json')
 if record.exists():
  cur=json.loads(record.read_text())
  if cur['url']!=url:raise ValueError(key)
  if cur['ok']:return key+' known'
 dst=path/(key+'.temp')
 q=subprocess.run(['curl','-sS','--max-redirs','6','-L','--max-time','60','--connect-timeout','12','--max-filesize','45000000','--proto','=https','-w','%{http_code} %{url_effective}','-o',str(dst),url],capture_output=True,text=True)
 status,_,origin=q.stdout.partition(' ')
 data=dst.read_bytes()if dst.is_file()else b''
 fmt='pdf'if data.startswith(b'%PDF-')else 'html'if b'<!doctype html' in data[:256].lower()or b'<html'in data[:4096].lower()else 'data'
 result={'url':url,'source':origin,'status':status,'bytes':len(data),'type':fmt,'ok':False}
 if status=='200' and q.returncode==0 and data:
  item=path/(key+'.'+fmt)
  dst.replace(item)
  if fmt=='html':
   soup=BeautifulSoup(data,'html.parser')
   title=soup.title.get_text(' ',strip=True)if soup.title else ''
   for z in soup(['script','style','noscript','nav','footer','header','svg']):z.decompose()
   body=soup.get_text('\n',strip=True)
  elif fmt=='pdf':
   r=subprocess.run(['pdftotext','-layout',str(item),'-'],capture_output=True)
   body=r.stdout.decode(errors='ignore')
   title=' '.join(body[:302].split())[:85]
  else:
   body=data.decode('utf8',errors='replace')
   title=' '.join(body[:72].split())
  (path/(key+'.txt')).write_text(body)
  result.update(title=title,sha256=hashlib.sha256(data).hexdigest(),ok=len(body)>160 and not re.search('^Access Denied|Just a moment|captcha|Robot or human|Page Not Found|Page not found|Attention Required|404 Not Found',title,re.I))
 if dst.exists():dst.unlink()
 record.write_text(json.dumps(result,indent=1)+'\n')
 return '%-19s %3s %9d %s %s'%(key,status,len(data),str(result.get('title',''))[:86],q.stderr[:42])
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for name in ex.map(get,[l.strip()for p in sys.argv[1:] for l in Path(p).read_text().splitlines() if l.strip() and not l.startswith('#')]):print(name,flush=True)
