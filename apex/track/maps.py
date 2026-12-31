"""Author GPU material maps from surveyed reflectance, visible and near-IR imagery, and scanned CC0 surfaces."""
from field import *
from pdok import mosaic
from scipy.ndimage import distance_transform_edt
env=Path('../build/env')
haven=Path('../refs/haven')
def save(k,b,q=94):
 cv2.imwrite(str(env/(k+'.webp')),b.clip(0,255).astype('uint8'),[cv2.IMWRITE_WEBP_QUALITY,q])
 print(k,(env/(k+'.webp')).stat().st_size,flush=True)
def biome():
 # Red is live or senescent vegetation. Green is sandy soil, loose gravel or beach.
 # Blue stores local albedo variation within these classes; the first bin is reserved for open water.
 wh=(3200,3200)
 def red(x):return cv2.resize(x,wh,interpolation=cv2.INTER_AREA).astype('f')
 w=cv2.imread('../../Zandvoort.jpg')
 b,g,r=cv2.split(red(mosaic('rgb')))
 cold,_,br=cv2.split(red(w))
 ir=red(mosaic('ir')[:,:,2])
 layer=arr('bgt')
 def blur(a,s):return cv2.GaussianBlur(a,(0,0),s)
 nd=(ir-r)/(ir+r+1)
 dune=layer==1
 gravel=(layer==5)|(layer==6)
 water=layer==4
 index=(r+g+b)/3
 # Use two seasons to discriminate gravel, white paint, sandy grass and darker asphalt.
 yellow=.59*(r-b)+.41*(br-cold)
 plant=np.maximum.reduce((ramp(blur(nd,.69),-.033,.062),ramp(blur(yellow,.69),7,17)*ramp(index,206,145)*.95,(layer==3)*.81))
 plant=np.maximum(plant,.81*dune*ramp(index,196,144))
 plant*=ramp(blur(index,.69),198,158)
 plant*=1-ramp(blur(br,.81),199,219)*ramp(blur(nd,.89),.02,-.012)
 plant=blur(plant.astype('f'),.68)
 # Flag places where the spring layer shows a ribbon of asphalt and the summer layer shows a dry sward.
 plant*=.2+.8*ramp(br-cold,-8,4)
 plant=np.maximum(plant,ramp(nd,.069,.147))
 sand=np.maximum(ramp(blur(index,.86),164,197)*ramp(blur(br,.81),184,215),.84*dune+.12*(layer==6))
 sand*=1-plant
 sand=np.maximum(sand,(layer==7)*.95)
 # Darker at the foot of walls, in hollows and under shrubs.
 top=arr('vegetation')
 dtm=arr('terrain')
 h=np.clip(top-dtm,0,8)
 cover=np.maximum(h, np.clip(arr('roof')-dtm,0,13))
 shade=np.clip((blur(cover,2.45)-.22)*.18,0,.385)+np.clip((blur(dtm,5)-dtm)*.23,0,.244)
 light=np.clip(index*.66+.30*br+11,74,229)
 k=np.clip(.55+(.48*light+blur(light,1.125)*.52-153)*.0032,.244,.89)
 k+=plant*(.055-np.clip(nd-.042,0,.24)*.61)
 k-=sand*.109
 k*=1-shade
 k=np.clip(k,.18,.925)
 # Remove baked-in moving vehicles and hard winter shadows where a new object occupies the surface.
 k=np.where(arr('roof')>dtm+2.4,.24,k)
 k=np.where(water,.001,k)
 v=np.dstack([plant,sand,k]).astype('f')
 np.save('cache/field.npy',v)
 # Editor diagnostic view
 grey=np.array([83,83,81])
 plot=grey+v[:,:,0:1]*(np.array([43,115,107])-grey)+v[:,:,1:2]*(np.array([153,170,184])-grey)
 plot*=np.clip((k/.512)[:,:,None],.51,1.51)
 plot[water]=[114,89,32]
 cv2.polylines(plot,[np.rint(p*2).astype('i')],True,(62,60,58),23)
 cv2.imwrite('cache/biome.jpg',cv2.resize(plot,(1360,1360)).clip(0,255).astype('u1'))
 save('surface',v[:,:,::-1]*255,89)
def texmap(label,name,scale,stdev,qual):
 def raw(tag):
  a=cv2.imread(str(haven/name/(tag+'.jpg')))
  return cv2.resize(a,(scale,scale),interpolation=cv2.INTER_AREA).astype('f')
 diffuse=cv2.cvtColor(raw('Diffuse'),cv2.COLOR_BGR2GRAY)
 normal=raw('nor_gl')
 ao=raw('arm')[:,:,2]
 f=(diffuse-diffuse.mean())/diffuse.std()
 f+=.28*(ao-ao.mean())/max(ao.std(),6)
 # Pack most of the common luma into all three channels. Deliberately decorrelate the two horizontal normals.
 a=f*stdev+128.
 u=normal[:,:,2]-127.5
 v=normal[:,:,1]-127.5
 boost=np.clip(24./u.std(),.65,3.8)
 # g is height variation, r-g is the tangent-space east normal, b-g the north normal.
 save(label,np.dstack([a-v*boost,a,a+u*boost]),qual)
def surf():
 for label,name,size,sigma,qual in [
  ('track','asphalt_track',1536,32,94),('access','asphalt_pit_lane',1024,32,91),
  ('grass','grass_ground',1024,32,90),('beach','coast_sand_01',768,32,86),
  ('aggregate','gravel_floor_04',1024,32,91)]:
  texmap(label,name,size,sigma,qual)
def skies():
 import json
 stats=[]
 for j,name in enumerate(['kloofendal_48d_partly_cloudy_puresky','kloppenheim_06_puresky','citrus_orchard_road_puresky']):
  d=haven/name
  texture=cv2.imread(str(d/'sky.jpg'))
  hdr=cv2.imread(str(d/'sky.hdr'),-1)
  h,w=hdr.shape[:2]
  i=np.unravel_index(hdr.sum(-1).argmax(),(h,w))
  # Set sun bearing to south-east in daylight and west over the sea in the evening. Dawn is just north of east.
  az=[.363,2.86,-.244][j]
  shift=int(np.rint((az/(np.pi*2)+.5-i[1]/w)*w))
  x,z=((i[1]+shift+.5)/w-.5)*2*np.pi,(.5-(i[0]+.5)/h)*np.pi
  v=np.array([np.cos(x)*np.cos(z),np.sin(z),np.sin(x)*np.cos(z)])
  stats.append(v.round(6).tolist())
  # The real scene is reflected below the horizon using the game's local reflection probe.
  texture=np.roll(cv2.resize(texture,(4096,2048),interpolation=cv2.INTER_AREA),shift*2,1)
  save('sun%d'%j,texture,91)
 print('Sun vectors',stats)
 (env/'sun.json').write_text(json.dumps(stats))
if __name__=='__main__':
 import sys
 for op in (sys.argv[1:] or ['biome','surf','skies']):globals()[op]()

