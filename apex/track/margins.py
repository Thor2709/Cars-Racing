from orthogonal import *
from scipy.ndimage import maximum_filter1d as maximum
D=np.load('cache/cross.npz')
L=float(D['arc'])
p=D['p'];half=D['half'];r=D['r']
def sample(name,u,v=0):
 arr=np.load('cache/'+name+'.npy',mmap_mode='r')
 pt=p[:,None]+r[:,None]*np.broadcast_to(u,(len(p),len(u[0]) if u.ndim==2 else len(u)))[:,:,None]
 return cv2.remap(arr,(pt*2-.5).astype('f'),None,cv2.INTER_NEAREST if v else cv2.INTER_LINEAR)
def air_margin(sign):
 img=np.load('cache/survey.npy',mmap_mode='r')
 h=np.repeat(half,6)
 step=np.arange(-14,180)
 x=(320+sign*(h[:,None]/.08+step)).round().astype(int)
 return img[np.arange(len(img))[:,None],x]
def diagnosis(sign):
 air=air_margin(sign)
 span=np.arange(-.25,44,.25)
 u=sign*(half[:,None]+span)
 terrain=sample("terrain",u)
 alt=sample("elevation",u,1)
 points=sample("hits",u,1)
 H=np.maximum(0,alt-terrain)
 signal=np.stack((np.minimum(H*145,255),np.minimum((alt-terrain-1.1)*66,255),np.minimum(points*22,255)),-1).clip(0,255).astype("uint8")
 sky=np.repeat(cv2.resize(signal,(177,8192))[:,::-1],6,axis=0)
 ink=np.concatenate([sky,air[:,::-1]],axis=1)
 # Isolate the alternating white and orange kerbstones. Positions are expressed in planar metres.
 b,g,z=air[:,17:29].astype(np.float32).mean(1).T
 strong=(z>204)&(z-b>23)&(z-g>10)
 s=np.arange(len(air))*L/len(air)
 bright=(z>222)&(b>214)
 score=maximum(strong.astype('i'),75,mode="wrap")
 pairs=np.flatnonzero(np.diff(np.r_[0,score,0])).reshape(-1,2)
 print(sign,'orange',[(int(s[a]+3.15),int(s[min(len(s)-1,b)]-3.15),int(100*strong[a:b].mean())) for a,b in pairs if b-a>125])
 np.save('cache/edge%d.npy'%sign,np.stack([terrain,alt,H,points],-1).astype('f'))
 np.save('cache/side%d.npy'%sign,air)
 return ink
if __name__=='__main__':
 left,right=[diagnosis(sign) for sign in (-1,1)]
 v=np.concatenate((left,right[:,::-1]),1)
 # Centred on adjacent white lines, outside above on left, below on right; LiDAR vertical returns in blue.
 n=round(L/.25)
 data=cv2.resize(v.transpose(1,0,2),(n,200),interpolation=cv2.INTER_AREA)
 out=np.zeros((180*8,1480,3),np.uint8)+29
 for j in range(8):
  first=j*550;last=min(first+550,int(L))
  strip=cv2.resize(data[:,first*4:last*4],((last-first)*26//10,160),interpolation=cv2.INTER_AREA)
  row=out[180*j:180*(j+1)]
  row[20:,10:10+strip.shape[1]]=strip
  for k in range(first,last,25):
   t=10+(k-first)*26//10
   cv2.putText(row,str(k),(t-3,14),cv2.FONT_HERSHEY_PLAIN,.889,(221,232,255),1,cv2.LINE_AA)
   row[21:180:7,t]=199
  for i in range(1,5):row[np.arange(2)*(-2)*i*10+100+i*10,::17]=[191,106,34]
 cv2.imwrite("cache/runoff.jpg",out,[cv2.IMWRITE_JPEG_QUALITY,96])

