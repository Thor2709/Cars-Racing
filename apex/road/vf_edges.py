"""Same-projection comparison of the exported Sportwagon triangles.
Images digitised at their VFCameras sizes. Select only features admitted
for each related vehicle. No modified rear bumper or sedan tail evidence.
"""
from pathlib import Path
import numpy as np,json,sys,cv2
from estate_view import here,base
from p2_edges import model,compare
def guides():
 x,y=json.loads((here/'vf-photos.json').read_text())['views'][:2]
 def upper(s):
  return [' '.join(s['shape'][:2])]
 return {
 1:dict(right=x['glazing'][1:],front=x['glazing'][:1],head=x['trim'][:1],body=upper(x)),
 3:dict(right=y['glazing'][1:],rear=y['glazing'][:1],tail=y['trim'][:1],body=upper(y)),
 10:dict(front=['307,271 315,240 339,190 353,167 392,158 572,157 641,166 659,187 690,266 667,270 498,270'],
  head=['248,377 255,346 262,341 345,374 359,414 341,414 270,407 255,400',
        '639,414 651,374 735,341 743,346 747,377 744,397 731,405 697,412 686,412']),
 19:dict(right=['484,272 477,220 507,220 548,231 593,255 617,279','337,263 350,220 454,218 463,269','248,257 262,239 272,231 295,225 330,222 319,260']),
 11:dict(right=['613,283 584,212 608,216 639,231 677,267 690,279','482,291 467,226 495,218 560,212 595,284','380,294 388,258 398,245 435,231 454,229 468,294'],
  rear=['130,286 159,253 196,230 311,237 278,300 163,290'],
  tail=['276,379 282,323 334,327 351,330 363,341 381,377 329,382']),
 20:dict(right=['274,238 284,164 323,171 346,183 377,205 403,240 416,271','168,216 185,161 210,159 258,161 243,231','83,201 108,174 127,167 158,164 131,208'],
  front=['371,171 461,167 495,171 533,190 595,234 466,253 441,247'],
  head=['622,317 666,323 735,337 752,365 693,369 670,366 635,345']),
 26:dict(right=['251,124 267,44 306,52 333,69 350,92 367,143','125,109 165,48 247,43 230,122','78,100 96,71 115,61 157,50 117,107'],
  front=['343,51 419,49 490,54 520,60 561,81 639,127 548,129 442,132 392,127'],
  head=['530,182 565,184 651,203 664,231 584,230 552,218 534,202']),
 77:dict(left=['175,203 195,161 236,132 277,110 312,102 271,194','290,190 332,100 414,100 409,180','427,177 441,103 489,113 503,124 512,167'],
  rear=['591,108 672,101 773,98 796,118 830,155 616,165'],
  tail=['510,251 520,216 532,198 547,193 600,188 610,245']),
 87:dict(left=['520,144 533,105 555,65 571,48 586,38 605,34 627,115','624,34 682,35 715,94 650,114','701,36 726,42 740,50 759,80 732,90'],
  front=['241,123 288,90 365,48 425,42 535,44 491,115 462,134 335,127'],
  head=['186,268 204,232 308,210 343,206 345,224 331,243 307,258 281,266 240,266']),
 89:dict(left=['114,130 135,100 162,75 205,54 226,50 182,132','200,131 244,48 274,49 329,55 308,134','338,134 346,58 384,69 415,82 429,104 433,137'],
  rear=['510,66 584,58 653,60 680,66 751,131 538,144'],
  tail=['426,233 446,189 461,175 482,170 542,168 548,235 496,237'])}
def assess(path,plots=False):
 mesh=model(path,True)
 cameras=json.loads((base/'docs/VFCameras.json').read_text())['views']
 views={}
 for k,lines in guides().items():
  c=cameras[str(k)]
  view=views[k]={}
  for kind,rows in lines.items():
   group='body' if kind=='body'else 'lamps' if kind in ('head','tail') else 'glass'
   src=mesh['right'] if kind=='body' else mesh['lamps']['front'if kind=='head'else 'rear'] if group=='lamps' else mesh['glass'][kind]
   # Single lamps near the camera. Ignore the other when oblique.
   if group=='lamps'and k!=10:
    from types import SimpleNamespace as NS
    mask=(src.p[src.f].mean(1)[:,0]<0)==(c['lens'][0]>0)
    src=NS(f=src.f[mask],p=src.p)
   lineset=[np.array([[float(v)for v in point.split(',')]for point in row.split()])for row in rows]
   if k in (1,3) and kind=='body':
    # Score only the outside perimeter visible in a near-side view.
    # Both sides of each bumper and the near wheel arches are scored.
    src=mesh['body']
   view[kind]=compare(lineset,src,c['lens'],c['size'][::-1],2,group=='lamps')
  print(k,' '.join(kind+' '+str([a['meanPx']for a in rows])for kind,rows in view.items()),flush=True)
  if plots:plot(k,view,path,c)
 means={};counts={}
 for name,groups in {'glass':['left','right','front','rear'],'lamps':['head','tail'],'body':['body']}.items():
  vals=[a['meanPx']for v in views.values()for kind in groups for a in v.get(kind,[])]
  counts[name]=len(vals);means[name]=round(np.mean(vals),3)
 print('Means',means,counts)
 return dict(means=means,counts=counts,views=views)
def plot(k,groups,path,c):
 W,H=c['size']
 image=np.zeros((H*2,W*2,3),np.uint8)+[29,24,21]
 image=image.astype('uint8')
 for tag,tint in [('observed',(141,225,138)),('outline',(59,153,255))]:
  for rows in groups.values():
   for row in rows:
    v=np.int32(np.round(np.array(row[tag])*2))
    cv2.polylines(image,[v],True,tint,3,cv2.LINE_AA)
 cv2.imwrite(str(path.parent/f'vf-outline-{k}.png'),image)
if __name__=='__main__':
 path=Path(sys.argv[1])
 (path.parent/'vf-edges.json').write_text(json.dumps(assess(path,True),indent=1)+'\n')
