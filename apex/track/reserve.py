"""Radiometry for the distant terrain material. Input is the PDOK colour survey in RD New."""
from maps import *
def build():
 # Separate the low-frequency colour variation from small detail at 0.4 m.
 n=4000
 img=cv2.resize(mosaic('rgb'),(n,n),interpolation=cv2.INTER_AREA)
 field=arr('field')
 def up(a):return cv2.resize(a.astype('f'),(n,n),interpolation=cv2.INTER_LINEAR)
 recv=up(field[:,:,0])
 sand=up(field[:,:,1])
 growth=up(np.clip(arr('growth'),0,2.))*.5
 luma=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY).astype('f')
 avg=cv2.GaussianBlur(luma,(0,0),4.5)
 # Reduce haze in the aerial and neutralise highlights falling on white roofs
 # and parked transporters. Terrain and vehicle lighting are evaluated in 3D.
 base=(luma-22)*1.052+7.
 base=(base-132)*1.071+123.
 base+=.41*(luma-avg)
 hard=1.-np.clip(recv+sand,.0,1.)
 base=base*(1.-hard*.694)+(104.+.67*(luma-avg))*hard*.694
 base*=1.-.074*growth
 out=np.empty_like(img)
 for i in range(3):
  chl=img[:,:,i]-luma
  a=base+(chl*np.array([1.35,1.18,1.42])[i]+np.array([-9,7,3.1])[i]*recv+np.array([-3.7,.8,2.])[i]*sand)*(1.-.636*hard)
  out[:,:,i]=a.clip(30,214).astype('u1')
 cv2.imwrite('cache/reserve.jpg',cv2.resize(out,(1120,1120),interpolation=cv2.INTER_AREA))
 save('reserve',out,84)
if __name__=='__main__':build()
