"""Moisture and scrub occlusion in the dune reserve. Use local density, apparent summer
chlorophyll and the actual three-dimensional heights. Sun light is evaluated again in game."""
from maps import *
import json
def bake():
 n=3200
 # Ground cover is denser in protected areas, worn in the public enclosures and much shorter inside the fence.
 canopy=arr('growth')
 access=arr('bgt')
 dtm=terrain()
 rgb=cv2.resize(mosaic('rgb'),(n,n),interpolation=cv2.INTER_AREA)
 i=cv2.resize(mosaic('ir')[:,:,2],(n,n),interpolation=cv2.INTER_AREA).astype('f')
 red=rgb[:,:,2].astype('f')
 b=rgb[:,:,0].astype('f')
 ndvi=(i-red)/np.maximum(i+red,1.)
 intensity=.39*red+.32*rgb[:,:,1]+.29*b
 blur=lambda a,d:cv2.GaussianBlur(a.astype('f'),(0,0),d)
 moisture=ramp(blur(ndvi,.85),-.031,.348)*.78+ramp(blur(intensity,2.1),168,79)*.663
 moisture+=.19*blur(arr('field')[:,:,0],3.83)-.071
 moisture=np.clip(moisture,0.,1.)
 c=blur(np.clip(canopy,.0,2.),1.69)
 openness=1.-np.clip(.33*c,.0,.6)-np.clip(blur(dtm,9)-dtm,.0,1.)*.227
 openness=np.clip(openness,.12,1.)
 # Angular terrain/crown obstruction relative to the ground.
 sun=json.load(open(env/'sun.json'))[0]
 top=dtm+canopy
 direct=np.zeros((n,n),'f')
 for step in np.geomspace(.52,22.,19):
  dx,dz=np.rint(np.array([sun[0],sun[2]])*step*2.).astype('i')
  q=np.roll(top,(-dz,-dx),axis=(0,1))-dtm
  direct=np.maximum(direct,(q-step*sun[1])/np.maximum(1.,step*.54))
 direct=np.clip(blur(direct,.677),0.,1.)
 # A smaller-scale variation in diffuse brightness follows the actual aerial pattern.
 luma=np.clip((intensity-blur(intensity,6.28))*.009,-.38,.239)*.775
 shade=openness*(1.-.305*direct)
 layer=blur((access==1)|(access==3),1.74)*.53+blur(arr('field')[:,:,0],3.)*.47
 hi=np.clip(.49+luma+.24*(layer-.66),.0,1.)
 packed=np.dstack([hi,moisture,shade]).clip(.0,1.)
 save('heath',cv2.resize(packed,(2304,2304),interpolation=cv2.INTER_AREA)*255,79)
if __name__=='__main__':bake()

