from field import *
from orthogonal import aerial,remap
import sys
def mark(pic,pos,name,col=(40,80,239)):
 for c,w in [((41,21,15),3),(col,1)]:cv2.putText(pic,str(name),tuple(np.int32(pos)),cv2.FONT_HERSHEY_SIMPLEX,.39,c,w,cv2.LINE_AA)
def plan(name,x,z,w,h,k,img):
 m,n=w*k,h*k
 pts=np.array([x,z])+np.stack(np.meshgrid(np.arange(m),np.arange(n)),-1)/k
 out=remap(img,pts)
 for u in range(0,w,10):
  mark(out,(u*k+1,18),x+u)
  for v in range(0,h,10):cv2.drawMarker(out,(u*k,v*k),(79,81,255),markerSize=8,thickness=1)
 for v in range(0,h,10):mark(out,(2,v*k-1),z+v)
 for t in np.arange(0,4256,10):
  a=(point(t)-[x,z])*k
  if (a>=0).all()and(a<[m,n]).all():mark(out,a,t,(41,255,80))
 cv2.imwrite('cache/'+name+'.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,95])
def linear(name,start,end,x0,x1,k,img,grid=True):
 t=np.arange(start,end,1/k)
 a,b=line(t)
 u=np.arange(x0,x1,1/k)
 pts=a[None]+b[None]*u[:,None,None]
 out=remap(img,pts)
 for i in range(start,end,10):
  mark(out,((i-start)*k,16),i)
  if grid:
   for j in range(x0,x1,5):cv2.drawMarker(out,((i-start)*k,(j-x0)*k),(58,137,222),markerSize=5)
 if grid:
  for j in range(x0,x1,5):mark(out,(5,(j-x0)*k),j)
 cv2.imwrite('cache/'+name+'.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,95])
if __name__=='__main__':
 a=aerial()
 plan('barrier',435,1000,145,134,6,a)
 linear('pita',3930,4170,-10,36,6,a)
 linear('pitb',-90,105,-22,47,7,a)
 linear('pitc',100,290,-13,37,7,a)
 linear('pitd',260,450,-3,29,7,a)

