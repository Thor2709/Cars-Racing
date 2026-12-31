"""Compare the two physical glass panels on each flank against three marked openings.
The small fixed pane is part of the rear door panel in version 05. Measure a
possible divider separately. Run in road/ after glass_study.py 14.
"""
from aston_windows import get,panes,support
import numpy as np,cv2,json
from newview import root,batches,decode,project,texture,SimpleNamespace,least_squares
def deform(p,x):
 # A single smooth A, B, C pillar displacement profile. Same coefficients
 # on both sides of each join, so the divider is not opened or duplicated.
 grid=[-1.42,-.30,.68]
 section=lambda k:np.interp(p[:,2],grid,x[k:k+3])
 rise=p[:,1]-1.075
 return p+np.c_[np.sign(p[:,0])*(section(0)+x[9]*rise),section(3)+x[10]*rise,section(6)+x[11]*rise]

def main(slot):
 d,att=decode(root/'output'/f'{slot}.glb')
 shape=list(batches(d,att))
 poses=[]
 window=get(root.parent/'docs'/'BMWGlass.json')
 for sample0,letter in zip(window['samples'],'acdbehijknopqrs'):
  tag='bm'+letter
  lens=get(tag+'-lenses.json')[str(slot)];cam=np.array(lens['camera'])
  ob=next(r for r in get(tag+'.json')if r['slot']==slot)
  assert ob['ref']==sample0['photo']==lens['ref']
  parts=panes(shape,np.sign(cam[0]))
  poly=ob['glass']
  refs=[[np.array(poly[0])],[np.array(v) for v in poly[1:]]]
  goals=[support(np.vstack(v)) for v in refs]
  poses.append((tag,cam,parts,refs,goals,ob,sample0))
 def residual(x):
  errors=[]
  for tag,cam,parts,refs,goals,ob,p in poses[:3]:
   for (v,f),goal in zip(parts,goals):
    raw=support(project(deform(v,x),cam))-goal
    errors.extend(raw*(120/cam[4])*(1.25 if tag=='bma' else 1.))
  smooth=np.diff(x[:9].reshape(3,3),axis=1).ravel()
  return np.r_[errors,x*([140]*3+[64]*3+[40]*3+[35,40,35]),smooth*([95]*2+[70]*2+[38]*2)]
 zero=np.zeros(12)
 limit=np.array([.113]*3+[.13]*3+[.26]*3+[.2,.23,.42])
 opt=least_squares(residual,zero,bounds=(-limit,limit),loss='soft_l1',f_scale=3,max_nfev=150)
 assert opt.success
 out=dict(slot=slot,method='Fit bma,bmc,bmd only. Use one continuous warp on both panes. The rear glass in 05 spans two observed apertures. A measured improvement in projection alone does not establish the correct roof, pillars or curvature.',stations_m=[-1.42,-.30,.68],out_up_forward_m=opt.x[:9].reshape(3,3).tolist(),perHeight=opt.x[9:].tolist(),samples=[])
 for tag,cam,parts,refs,goals,ob,p in poses:
  base=np.zeros((ob['height']*2,1600),np.uint8)
  goalm=[]
  for v in refs:
   mask=base.copy()
   for ring in v:cv2.fillPoly(mask,[np.int32(ring*2)],1)
   goalm.append(mask)
  def score(x):
   mm=[texture(SimpleNamespace(p=deform(v,x),f=f),cam,(ob['height'],800),2)for v,f in parts]
   def iou(a,b):return round(float((a&b).sum()/(a|b).sum()),5)
   # Rasterize together to apply the same morphological close at the divider.
   v=np.vstack([deform(p,x)for p,f in parts]);f=np.vstack([parts[0][1],parts[1][1]+len(parts[0][0])])
   q=texture(SimpleNamespace(p=v,f=f),cam,(ob['height'],800),2)
   # Separate materials close gaps independently.
   if slot==14:
    assert len({m for name,m,_,_,_ in shape if name=='Shell'and m in ('Glass','Privacy')})==2
    q=mm[0]|mm[1]
   _,ids,stats,_=cv2.connectedComponentsWithStats(q,8)
   keep=stats[:,cv2.CC_STAT_AREA]>=80;keep[0]=False
   q=keep[ids].astype('uint8')
   r=goalm[0]|goalm[1]
   return dict(frontDoor=iou(mm[0],goalm[0]),rearPair=iou(mm[1],goalm[1]),whole=iou(q,r)),q,r
  before,q,r=score(zero)
  after,q,r=score(opt.x)
  assert abs(before['whole']-p['glass05'])<.0002,(before,p)
  img=np.full((*base.shape,3),(35,26,18),np.uint8)
  for m,c in [(q,(93,173,249)),(r,(226,222,73))]:
   cv2.drawContours(img,cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],-1,c,3,cv2.LINE_AA)
  y,x=np.where(r);x0=int((x.max()+x.min())/2);y0=int((y.max()+y.min())/2)
  path=root.parent/'dev/road05'/tag/str(slot)/'split.png'
  cv2.imwrite(str(path),cv2.copyMakeBorder(img,192,424,400,400,cv2.BORDER_CONSTANT,value=(35,26,18))[y0:y0+384,x0:x0+800])
  print(slot,tag,before,after,flush=True)
  out['samples'].append(dict(photo=p['photo'],fit=p['fit'],base=before,segmented=after))
 return out

if __name__=='__main__':
 (root.parent/'docs/BMWPartitions.json').write_text(json.dumps(main(14),indent=1)+'\n')
