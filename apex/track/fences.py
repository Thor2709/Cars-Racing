"""Fit sweeps to the laser return field. Tie points disambiguate parallel rails, the pits and service gates."""
from rails import *
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d as smooth
def marks(text):
 return np.array([tuple(map(float,k.split(':'))) for k in text.split()])
ties={
 -1:marks("""
 0:8 20:6 55:5.4 142:4.9 183:5.7 261:8.6 270:11.4 280:17.6 290:30 299:47.5
 310:37.4 320:30.7 330:28 342:28 360:22.6 381:16.7 400:15.5 420:14 440:9.6 480:5.7 520:5.1 550:5.1
 610:4.8 627:4.8 640:9.7 650:23 660:25.5 680:18.1 707:12.1 735:7.6 765:7.6
 813:6.9 846:7.4 870:7.5 940:7.4 981:7.2 1030:6.6 1120:6.5 1185:6.3 1230:6.2 1260:6.5
 1273:11.8 1280:12.6 1300:9.7 1320:7.2 1340:5.9 1420:5.8 1460:6.2 1499:7 1530:11.7 1540:11.6
 1560:15 1580:22.5 1600:25.3 1620:24.5 1640:27 1660:33 1690:32.1 1720:26.1 1752:25.2 1780:22 1800:18
 1820:12.7 1840:9.5 1860:5 1880:4 1948:3.7 1960:4.5 1970:11.8 1980:20 1990:39
 1998:50 2006:48 2020:38.9 2040:28.5 2060:21.5 2080:17.5 2120:17.5 2176:17.6 2200:22 2216:34 2220:32
 2240:21.7 2260:14.7 2280:11.5 2300:6.4 2340:6.3 2360:7.9 2400:10.2 2420:13.6 2440:19.6 2460:20 2480:19
 2500:12 2520:9 2545:7 2580:5.9 2605:6 2640:6.1 2720:5.4 2750:6 2810:5.9 2990:5.8
 3033:5.6 3040:8.3 3050:27 3060:41 3075:42 3090:43 3100:45
 3160:7.4 3180:5.6 3200:5 3221:4.4 3260:4.4 3284:6 3384:6 3410:5.5 3420:6.3
 3440:16 3460:26 3480:28 3500:26.6 3520:25.7 3540:22.8 3560:19 3580:17 3600:8.3 3620:3.2
 3640:.66 3660:.46 3710:.43 3750:.54 3790:.65 3845:.7 3890:.72 3914:.79 3927:4.3 3950:4.9
 3976:4.9 3990:5.9 4100:6 4145:5.8 4170:4.7 4210:4.6 4234:5.5 4248:8.7 4256.514:8
 """),
 1:marks("""
 0:.41 80:.38 180:.42 194:10.7 213:8.8 231:8.3 260:8.42 290:9.55 310:10.02 320:9.8 340:7.5
 361:6.1 385:6 408:7.3 420:9.8 440:6 460:4.5 481:3.2 510:2.9 585:2.6 615:3 641:4.7
 660:6.3 680:8.8 701:8.5 720:7.9 740:5.3 760:3.4 780:4.6 800:7.2 820:7.1 841:5.8
 860:5.5 915:6.2 961:5.95 1000:6.4 1075:6.7 1100:6.2 1140:5.1 1180:4.5 1220:4.6 1245:5.8
 1260:12 1290:32.9 1316:27.8 1340:22 1360:16.1 1380:10.3 1400:6 1420:4.6 1470:4.9 1500:4.8
 1520:5.2 1570:4.8 1600:4.9 1620:4.3 1670:3.9 1722:4.3 1780:4.6 1830:5.8 1880:5.8 1920:4.5
 1940:3 1950:2.4 1960:6.5 1975:7.9 2000:6.2 2030:6 2050:5.5 2145:5.9 2180:5.4 2210:5
 2240:4.75 2270:4.5 2325:4.64 2375:4.3 2400:5.8 2420:11.2 2440:25.6 2460:27 2480:21
 2512:21 2540:19.9 2560:16 2580:10.6 2605:6.7 2621:5.4 2640:6.5 2661:6 2700:3.6
 2720:4.5 2750:5.3 2800:5.4 2850:5.3 2900:6 2920:6.3 2943:5.6 2960:4.5 2980:2.9
 3000:1.8 3013:.82 3020:1.2 3030:2 3055:4.9 3078:8 3090:7.6 3110:5.2 3140:5
 3165:4.9 3180:4.35 3195:5.5 3340:5.5 3360:5.6 3388:11 3400:15.9 3420:15.2 3458:16.5
 3480:14.8 3500:9.8 3520:8 3540:5.6 3560:3.9 3610:3.9 3640:5 3675:4.5 3700:6.8 3720:5
 3740:3.5 3780:3.1 3810:2.4 3840:2 3880:2 3908:1.8 3923:.66 3949:.57 3990:.52
 4000:.61 4020:2.3 4040:4.1 4060:6.1 4080:9 4092:10.4 4101:5.4 4120:2.4 4140:.7 4150:.43
 4256.514:.41
 """)}
# A flatter, quicker line through corner entries is not appropriate for barrier fitting. Preserve sharp turns.
def fit(sign):
 hit=arr('r%d'%sign)
 a=ties[sign]
 prior=PchipInterpolator(*a.T)(s)
 score=hit[:,:,0]
 grid=np.arange(score.shape[1])/4
 dx=grid[None,:]-prior[:,None]
 rev=np.abs(dx)
 scale=np.interp(prior,[0,3,8,20,40],[.14,.52,.81,1.15,2.])
 w=np.exp((score-.75)*6.1-.5*(dx/scale[:,None])**2)
 # Add a soft anchor at each prior station, even where vertical returns are absent.
 w+=np.exp(-.5*(dx/.42)**2)*.84
 value=(w*grid).sum(1)/w.sum(1)
 # Fill areas above the longitudinal limit with tangents. Large isolated lateral jumps are usually bridges.
 diff=median_filter(value-prior,size=7,mode='wrap')
 corrected=prior+smooth(diff,2.,mode='wrap')
 distance=np.maximum(corrected,.37)
 if sign>0:
  # Main pit wall is a continuous concrete barrier. The return from the dirt is a few cm behind its front.
  zone=inside_zone(s,[(4141,181)])
  distance[zone]=.463
  distance=np.maximum(distance,.451)
 else:
  zone=inside_zone(s,[(3647,3921)])
  distance[zone]=np.maximum(distance[zone],.625)
 q=p+r*(sign*(road[:,5:6]+distance[:,None]))
 # The left wall of the chicane lies across the normal fan of the exit. Join in world space.
 if sign<0:
  limit=np.flatnonzero((s>=3038)&(s<=3189))
  control=np.array([q[limit[0]],[500.45,1097.64],[494.6,1100.8],[491.36,1094.6],[474.89,1055.74],[471.66,1051.4],[469.5,1051.02],[467.98,1053.1],[469.15,1064.65],q[limit[-1]]])
  D=np.r_[0,np.cumsum(np.linalg.norm(np.diff(control,axis=0),axis=1))]
  knots=np.interp(s[limit],[3038,3072,3081,3096,3136,3142,3150,3163,3173,3189],D)
  q[limit]=np.stack([np.interp(knots,D,u) for u in control.T],1)
 if sign>0:
  # Distinct exit tongue and paddock return wall. Leave the opening clear.
  a=(s>=173)&(s<=195)
  q[a]=point(s[a],np.interp(s[a],[173,183,191,194.6],[7.08,7.1,7.1,17.5]))
  a=(s>=4090)&(s<=4110)
  q[a]=point(s[a],np.interp(s[a],[4090,4094,4098,4110],[17.9,18.3,11.4,10.26]))
 # Fair the physical line, not the offset distance at changes of centreline curvature.
 delta=np.linalg.norm(np.roll(q,-1,axis=0)-q,axis=1)
 lengths=np.r_[0.,np.cumsum(delta)]
 track=np.arange(len(q))*lengths[-1]/len(q)
 C=np.vstack([q,q[0]])
 ref=CubicSpline(lengths,C,bc_type="periodic")(track)
 def fair(q,b):return 2*smooth(q,b,axis=0,mode='wrap')-smooth(q,b*2**.5,axis=0,mode='wrap')
 fit=fair(ref,3.9)
 result=np.stack([np.interp(lengths[:-1],track,h,period=lengths[-1]) for h in fit.T],1)
 fitTight= np.where(inside_zone(s,[(175,206),(3031,3189),(4082,4112)]),1.,0.)
 result=result+(q-result)*fitTight[:,None]*.91
 raw=(r*(result-p)).sum(1)*sign-road[:,5]
 return result,raw
def show(views):
 xz0=np.array([176,404])
 def coord(q):return np.rint((q-xz0)*1.5).astype('i')
 pic=cv2.imread('cache/plain.jpg')
 for sign,(q,dist) in views.items():
  print(sign,'minimum margin',dist.min(),'95th',np.percentile(dist,95))
  cv2.polylines(pic,[coord(q)],True,(41,218,119)if sign>0 else (195,46,239),1,cv2.LINE_AA)
 cv2.imwrite('cache/rails.jpg',pic,[cv2.IMWRITE_JPEG_QUALITY,96])
if __name__=="__main__":
 views={sign:fit(sign) for sign in (-1,1)}
 show(views)
 for sign,(q,dist)in views.items():np.savez('cache/wall%d.npz'%sign,q=q,d=dist)

