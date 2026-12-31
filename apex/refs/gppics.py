from places import *
seen=set()
for f in (sys.argv[1:] or ['gpclub','gplounge','gprace','gphost','gpnews','ref5','gptour','tickets','gpmap']):
 s=html.unescape(open(f).read())
 p=re.findall(r"(?:src|data-src|data-bg)=['\"](/app/uploads/[^>\"' ]+\.(?:jpg|jpeg|webp))",s,re.I)
 count=0
 for u in p:
  if u in seen or any(w in u.lower() for w in ['vegas','logo','icon','kaart','map-']):continue
  seen.add(u);count+=1
  print('zandvoort/gp-'+f+'-'+str(count).zfill(2)+'.jpg','https://dutchgp.com'+u)

