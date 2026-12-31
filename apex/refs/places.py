import re,html,sys
def images(path):
 body=html.unescape(open(path).read())
 sites=list(dict.fromkeys(re.findall('https://[^ <>"]+?\.(?:jpe?g|webp)[^ ",<>\n]*',body,re.I)))
 byname={}
 for q in sites:
  key=q.split('?',1)[0].split('/')[-1]
  if key not in byname or 'width=1200' in q:byname[key]=q
 return list(byname.values())
if __name__=='__main__':
 for src in sys.argv[1:]:
  where,*use=src.split(':')
  urls=images(where)
  for i in range(len(urls)):
   if use and str(i) not in use:continue
   print(f'zandvoort/{where}{i:02d}.jpg',urls[i])
