from refit import *
def compare(img,p,f,data):
 s=arclength(p);L=s[-1];d,r=pathline(p,np.arange(len(p))/len(p))
 for title,x,y,w in data:
  extent=940
  a,b=np.meshgrid(np.arange(extent),np.arange(int(extent*.76)))
  center=np.array([x,y])
  pos=np.stack((a,b),axis=2)-[extent/2,len(b)/2]
  def px(t):return np.int32(np.rint((t-center)*extent/w+[extent/2,len(b)/2]))
  pic=remap(img,pos*w/extent+center)
  for j,k in enumerate([0,1,2]):
   v=px(p+r*f[:,k:k+1]) if k<2 else px(p)
   cv2.polylines(pic,[v],True,[(206,245,0),(0,248,227),(221,121,2)][j],1,cv2.LINE_AA)
  for i in range(0,len(p),48):
   pt=px(p[i]+r[i]*(-15 if i%96 else 15))
   if np.linalg.norm(pt)>1600:continue
   cv2.line(pic,pt,px(p[i]),(35,200,255),1,cv2.LINE_AA)
   cv2.putText(pic,str(i*6),pt-[12,1],cv2.FONT_HERSHEY_PLAIN,.91,(18,32,76),3,cv2.LINE_AA)
   cv2.putText(pic,str(i*6),pt-[12,1],cv2.FONT_HERSHEY_PLAIN,.91,(134,225,255),1,cv2.LINE_AA)
  cv2.imwrite(f'cache/{title}.jpg',pic,[cv2.IMWRITE_JPEG_QUALITY,94])
if __name__=='__main__':
 p=np.load('cache/line1.npy');a=np.load('cache/fitted2.npy');im=aerial()
 compare(im,p,a,[('chicane',521,1043,157),('bend',1193,925,154),('tarzan',550,559,151),('hug',459,899,162),('merge',311,1043,158),('grid',397,822,234),('end',261,1262,225)])

