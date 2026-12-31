"""Cross-view test of projected side glass. Use from apex/road.
This measures a displacement of the glass surface mask in space. It deliberately
does not write any GLB, change the roof, cut pillars or fill the old opening.
"""
from newview import *
def read(file):return json.loads(Path(file).read_text())
# The three training views for each Porsche use one camera body and a
# single physical car. A second vehicle is completely withheld.
parser=argparse.ArgumentParser()
parser.add_argument('slot',type=int,choices=(8,9,10,11,12,13,14),default=12,nargs='?')
parser.add_argument('--vantage',action='store_true',help='Compare on the vt studies with metadata and optional hard hub constraints')
args=parser.parse_args()
slot=args.slot
if slot==14:
 tags=['bm'+k for k in 'acdbehijknopqrs']
 count=3
 result_path='BMWGlass.json'
 note='Use left profile and two left corners from London. Withhold twelve views including eight views of other cars, all six end views excluded. Hub heights, crop, focal lengths, camera heights and tyre loads are uncertain.'
elif slot==13 or args.vantage:
 assert slot in (12,13)
 tags=['vt'+k for k in 'acdbehijkl']
 count=3
 result_path='VantageGlass-'+str(slot)+'.json'
 note='Train on three views. Withhold the other seven angles, including a second independent profile. The fit sees one car per generation. See observations for specification and lens limitations.'
elif slot==12:
 tags=['am06a','am06b','am06c','am06d','assessment']
 count=2
 result_path='Glass06.json'
 note="Train on two related gallery images, check on two more from that gallery and one independent press view."
elif slot in [10,11]:
 tags=['hm'+k for k in 'acdbehi']
 count=3
 result_path='Glass06-'+str(slot)+'.json'
 note='Fit a single profile and two corners for one example. Test the opposite side and three more angles, including two from a separate source. The Works DB5 has no EXIF for the optical constraint.'
else:
 tags=['pg'+k for k in ('cfdeghi' if slot==8 else 'dficegh')]
 count=3
 result_path='Glass06-'+str(slot)+'.json'
 note="Train on a profile, rear and front three-quarter from a single car. Withhold four views including another trim or year. Low side angles and open windows are weak evidence."
d,att=decode(root/'output'/f'{slot}.glb')
model=list(batches(d,att))
groups=[]
for tag in tags:
 item=next(x for x in read(tag+'.json')if x['slot']==slot)
 lens=read(tag+'-lenses.json')[str(slot)]
 cam=np.asarray(lens['camera'])
 assert lens['ref']==item['ref']
 side=np.sign(np.sin(np.deg2rad(cam[0])))
 hw=(item['height'],item['width'])
 pts=[];faces=[];n0=0
 for name,mat,v,normal,f in model:
  if name!='Shell' or mat not in ('Glass','Privacy'):continue
  keep=normal[f].mean(1)[:,0]*side>.725
  if slot==14:
   # The rear camera glass shares Privacy. Even its few surviving
   # vertices shift a convex support line by more than one metre.
   keep &= np.abs(v[f][:,:,0].mean(1))>500.
  if not np.any(keep):continue
  ids,index=np.unique(f[keep],return_inverse=True)
  pts.append(v[ids]*np.array([-.001,.001,-.001]))
  faces.append(index.reshape(-1,3)+n0);n0+=len(ids)
 p=np.vstack(pts);f=np.vstack(faces)
 ref=np.vstack(item['glass'])
 avg=p.mean(0)
 hull=p[ConvexHull(p,qhull_options='QJ').vertices]
 groups.append(dict(tag=tag,obs=item,cam=cam,pts=p,faces=f,batches=faces,ref=ref,hw=hw,hull=hull,lens=lens))
a=np.linspace(0,2*np.pi,44,endpoint=False)
rays=np.stack([np.cos(a),np.sin(a)])
def support(p):return (p@rays).max(0)
for g in groups:g['target']=support(g['ref'])
def trial(p,x):
 # Camera coordinates in metres, z forward. Preserve depth and glass curvature.
 dz,dy,sz,sy,tilt=x
 pivot=[0,1.04,-.28]
 q=p-pivot
 v=q*[1,sy,sz]+pivot+[0,dy,dz]
 v[:,1]+=q[:,2]*tilt
 return v
def error(x):
 res=[]
 for g in groups[:count]:
  xy=project(trial(g['hull'],x),g['cam'])
  res.extend(support(xy)-g['target'])
 return np.r_[res,(x-[0,0,1,1,0])*[17,40,24,21,31]]
zero=np.array([0.,0.,1.,1.,0.])
opt=least_squares(error,zero,bounds=([-.35,-.15,.8,.75,-.12],[.35,.15,1.25,1.3,.12]),loss='soft_l1',f_scale=4,max_nfev=110)
print('trial',opt.x,flush=True)
out=dict(note="Mask-only projection hypothesis in camera space, frozen body and lens. Changes cannot be applied as a free translation to the car. The door, seals, mirrors, roof and pillars must be rebuilt together. "+note+" No vehicle geometry changed.",parameters=dict(zip(['forward_m','up_m','longitudinalScale','verticalScale','slope'],opt.x.tolist())),samples=[])
for j,g in enumerate(groups):
 tag=g['tag'];ob=g['obs']
 folder=root/'../dev/road05'/tag/str(slot)
 before=read(folder/'before.json');after=read(folder/'after.json')
 target=np.zeros((g['hw'][0]*2,1600),np.uint8)
 for loop in ob['glass']:cv2.fillPoly(target,[np.int32(np.array(loop)*2)],1)
 def scan(x):
  # Close small raster gaps within one glass material only. Joining
  # all panes first can incorrectly bridge the gap across a B pillar.
  mesh=np.zeros_like(target)
  for faces0 in g['batches']:
   mesh|=texture(SimpleNamespace(p=trial(g['pts'],x),f=faces0),g['cam'],g['hw'],2)
  _,ids,stats,_=cv2.connectedComponentsWithStats(mesh,8)
  keep=stats[:,cv2.CC_STAT_AREA]>=80;keep[0]=0
  m=keep[ids].astype('uint8')
  return m,round(float((m&target).sum()/(m|target).sum()),5)
 base,check=scan(zero);proposed,score=scan(opt.x)
 print(tag,len(g['pts']),after['glassIoU'],check,score,flush=True)
 assert abs(check-after['glassIoU'])<.0002
 # A separate line drawing compares a fitted hypothesis with the same annotations.
 def diagram(m):
  img=np.full((*target.shape,3),(35,26,18),np.uint8)
  for mask,col in [(m,(93,173,249)),(target,(226,222,73))]:
   for loop in cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]:
    cv2.polylines(img,[loop],True,col,3,cv2.LINE_AA)
  y,x=np.where(target)
  x0=int((x.max()+x.min())/2);y0=int((y.max()+y.min())/2)
  return cv2.copyMakeBorder(img,192,424,400,400,cv2.BORDER_CONSTANT,value=(35,26,18))[y0:y0+384,x0:x0+800]
 cv2.imwrite(str(folder/'mask.png'),diagram(base))
 cv2.imwrite(str(folder/'test.png'),diagram(proposed))
 out['samples'].append(dict(photo=ob['ref'],fit=j<count,body04=before['overlap'],body05=after['overlap'],glass04=before['glassIoU'],glass05=check,trial=score,hubError=g['lens']['hubErrorPx']))
(root/'../docs'/result_path).write_text(json.dumps(out,indent=1)+'\n')
