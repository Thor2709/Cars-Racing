"""Index full resolution source links on public Commons gallery pages.
Run in refs. The catalogue stores the displayed original dimensions, the
file's description URL and full link. Review availability independently.
"""
from pathlib import Path
import re,json,html,sys,urllib.parse as u
from bs4 import BeautifulSoup
def parts(name):
 source=Path('real',name)
 if not source.is_file():return []
 soup=BeautifulSoup(source.read_text(errors="ignore"),'html.parser')
 files=[]
 for box in soup.select('li.gallerybox'):
  descr=box.select_one('.gallerytext')
  img=box.select_one('.thumb img')
  if not descr or not img:continue
  page=box.select_one('a[href*="/wiki/File:"]')
  if not page:continue
  link=img['src'].split('?')[0]
  original=link.replace('thumb.wikimedia.org/','upload.wikimedia.org/').replace('/commons/thumb/','/commons/').rsplit('/',1)[0]
  if not original.startswith('https://upload.wikimedia.org/wikipedia/commons/'):continue
  dims=re.search(r'([0-9,]+) × ([0-9,]+);\s*([\d.,]+ [A-Z]+)',descr.get_text())
  if not dims:continue
  w,h,d=dims.groups()
  key=page['href']
  files.append(dict(file=u.unquote(key.split("File:")[-1]),width=int(w.replace(",","")),height=int(h.replace(",","")),size=d,url=original,source="https://commons.wikimedia.org"+key))
 return files
def index():
 return {n:parts(n) for n in 'w944 w930a w930b wdb5c wdb5in w77bolt w77b w77flip w05coupe wg11 wg11d wg11m wg11i'.split()}
if __name__=='__main__':
 files=index()
 Path('parsed/angles.json').write_text(json.dumps(files,indent=1,ensure_ascii=False)+'\n')
 for k,v in files.items():
  print(k,len(v),sum(x['height']>1080 for x in v))

