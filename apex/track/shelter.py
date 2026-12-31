"""Project the actual event geometry to the AHN surface. Use the sun directions of the three solar skies."""
from maps import *
import json,subprocess
def bake():
 subprocess.run(['node','blocks.cjs'],check=True)
 subprocess.run(['rustc','-O','shelter.rs','-o','cache/shelter'],check=True)
 terrain0=terrain().astype('f')
 roof=arr('roof')
 mask=(roof>terrain0+2.5)&(roof<terrain0+52.)
 top=np.where(mask,roof,terrain0)
 top=np.maximum(top,terrain0+.864*arr('growth'))
 print('DTM and upper canopy',terrain0.min(),terrain0.max(),top.min(),top.max(),flush=True)
 write=lambda key,a:a.astype('<f4').tofile('cache/'+key+'.f32')
 write('walls',top)
 write('yard',terrain0)
 write('angles',np.array(json.load(open(env/'sun.json'))))
 subprocess.run(['cache/shelter'],check=True)
 read=lambda key:np.fromfile('cache/'+key+'.f32','<f4').reshape(3200,3200)
 blur=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
 delta=read('skyline')-terrain0
 occ0=blur(np.clip(delta*.367,0.,1.),1.01)
 occ1=blur(np.clip(delta*.127,0.,1.),5.3)
 occ2=blur(np.clip(delta*.073,0.,1.),12.65)
 occlusion=(occ0*.56+occ1*.386+occ2*.26).clip(0.,1.)
 sun=blur(read('cast0'),.551)
 dusk=blur(read('cast1'),1.397)
 dawn=blur(read('cast2'),1.63)
 save('first-light',cv2.resize(dawn,(2048,2048),interpolation=cv2.INTER_AREA)*255,82)
 values=np.stack([occlusion,sun,dusk],2)[:,:,::-1]
 save('shelter',values*255,84)
 cv2.imwrite('cache/shelter.jpg',cv2.resize(values*255,(1080,1080)).astype('u1'))
 print('Coverage rates',values.mean((0,1)))
if __name__=='__main__':bake()
