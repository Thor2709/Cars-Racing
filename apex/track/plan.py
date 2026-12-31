"""Trackside structure plot for manual registration checks. Distances are plan metres."""
from field import *
def mapplan(size=1.5):
 xz0=np.array([176,404])
 shape=(round(size*1152),round(size*1040))
 def coord(q):return np.rint((q-xz0)*size).astype('i')
 def reduce(a):
  x,z=xz0*2
  return cv2.resize(a[z:z+2080,x:x+2304],shape,interpolation=cv2.INTER_AREA)
 air=cv2.imread('../../Zandvoort.jpg')
 c=air[1010:3610,440:3320]
 pic=(cv2.resize(c,shape)*.43).astype('u1')
 ht=arr('terrain')
 alt=np.maximum(0,arr('elevation')-ht)
 low=np.maximum(0,arr('base')-ht)
 mask=np.clip((alt-.25)/1.,0,1)
 green=(np.clip((alt-.6)/4.1,0,1)*182).astype('u1')
 blue=(np.clip((alt-.32)*2.3,0,1)*245).astype('u1')
 red=(np.clip((arr('hits').astype('f')-2.)/16,0,1)*76).astype('u1')
 color=reduce(np.stack([blue,green,red],-1))
 pic=np.maximum(pic,color)
 for j in (-1,1):cv2.polylines(pic,[coord(p+j*r*road[:,5:6])],True,(192,173,134),1,cv2.LINE_AA)
 for t in range(0,4256,25):
  a,b=line(t);v=coord(a)
  col=(68,168,246) if t%100 else (161,248,244)
  l=10 if t%100 else 17
  cv2.line(pic,coord(a-b*l),coord(a+b*l),col,1,cv2.LINE_AA)
  if not t%50:
   k=coord(a-b*10)-np.array([13,-4])
   for c,w in [((23,23,23),3),(col,1)]:cv2.putText(pic,str(t),k,cv2.FONT_HERSHEY_SIMPLEX,.39,c,w,cv2.LINE_AA)
 cv2.imwrite('cache/plain.jpg',pic,[cv2.IMWRITE_JPEG_QUALITY,95])
if __name__=='__main__':mapplan()

