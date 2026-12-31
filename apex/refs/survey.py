"""Extract public links and actual photo captions from the reference lists.
Only use the front page content. There is no account or site API required.
The originals stay separate from game distribution.
"""
from bs4 import BeautifulSoup
from urllib.parse import urljoin,urlparse
from pathlib import Path
import sys,json,re,html,os
root=Path(__file__).parent
cache=Path(os.environ.get("PHOTO_REVIEW",root))
def scan(path,url):
 with path.open('rb') as handle:
  if handle.read(4)==b'%PDF':return dict(title='PDF document',source=url,photos=[],links=[])
 data=path.read_text(errors="ignore")
 page=BeautifulSoup(data,'html.parser')
 title=page.title.get_text(" ",strip=True)if page.title else ""
 pictures={};sources={}
 def add(link,caption=''):
  if not link:return
  link=html.unescape(link).replace('\\/','/')
  link=urljoin(url,link.strip())
  if not link.startswith("https://"):return
  if re.search(r'\.(jpg|png|jpeg|webp|avif|tif)(\?|$|#)',link,re.I):
   if link not in pictures or not pictures[link]:pictures[link]=caption
  elif link not in sources and len(link)<440:sources[link]=caption
 for a in page.select('a[href]'):add(a.get('href'),a.get_text(' ',strip=True)[:155])
 for a in page.select('img,source,meta[property="og:image"]'):
  alt=a.get('alt')or a.get('title')or''
  for name in ['src','content','data-src','data-large','data-orig-file','data-image','data-full','data-original','data-zoom-image']:
   add(a.get(name),alt)
  for attr in ['srcset','data-srcset']:
   for item in a.get(attr,'').split(','):
    if item.strip():add(item.strip().split(' ')[0],alt)
 for v in re.findall(r'https://[^\s,\'"<>\\]+?\.(?:jpe?g|webp|png|avif)(?:\?[^\s"\'<>\\]+)?',data.replace('\\/','/'),flags=re.I):add(v)
 return dict(title=title,source=url,photos=list(pictures.items()),links=list(sources.items()))
def survey(n):
 dest=root/'parsed'/('survey'+n+'.json')
 found={}
 for row in (root/('motor'+n)).read_text().splitlines():
  key,url=row.split(' ',1)
  p=cache/key
  if not p.exists()or p.stat().st_size<360:continue
  result=scan(p,url)
  found[p.name]=result
  print(p.name,len(result['photos']),len(result['links']),result['title'][:72],flush=True)
 dest.write_text(json.dumps(found,indent=1,ensure_ascii=False)+'\n')
if __name__=='__main__':survey(sys.argv[1])
