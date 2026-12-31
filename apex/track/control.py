"""Place the light panels, flag posts, marshal stands and braking boards.
See stations.py for the alignment of the 2025 FIA map. Labels are displaced from their
symbols. Apply small adjustments where a post would interfere with a gantry or gravel trap.
"""
from safety import *
from scipy.interpolate import LinearNDInterpolator
import json
env=Path('../build/env')
panels=[
 (-55.74,1),(243.8,-1),(471.,-1),(615.8,-1),(693.3,-1),(937.3,1),
 (1144,-1),(1468,-1),(1678,-1),(1867,-1),(2128,-1),(2379.6,1),
 (2627.7,1),(2984,-1),(3214,1),(3382,-1),(3623.5,-1),(3826,-1)]
marshals=[
 ('0',-66.,1),('1',262.5,-1),('1.4',378.6,-1),('1.6',492.1,1),('2',627.2,-1),
 ('3',720,-1),('3.4',861.8,1),('4',985.8,-1),('6',1282.3,1),('7',1494.4,-1),
 ('7.4',1655.,-1),('8',1842.8,-1),('8.2',1958.8,-1),('9',2166.7,-1),('9.5',2382.4,-1),
 ('10',2427.9,1),('10.2',2465.5,1),('10.4',2589.3,1),('10.7',2983.8,1),
 ('11',3030.3,-1),('12',3138.7,1),('13',3423.3,-1),
 ('14',3590.1,-1),('14.3',3755.,-1),('14.5',3858.1,-1)]
boards=[
 (258,-1,[200,150,100,50]),(606,-1,[100,50]),(724,1,[50]),
 (1537,-1,[150,100,50]),(1928,-1,[100,50]),(2166,-1,[100,50]),
 (2416,1,[100,50]),(3025,-1,[200,150,100,50]),(3417,-1,[150,100,50])]
timing={"speed":166.6,"sector1":1425.3,"sector2":2877.3,"activation":[2570.,3560.8],"detection":[2423.4,3190.3]}
# Tall screens, television lifts and cranes are temporary event assets.
screens=[(87.,1,33.,9.5),(278.,-1,6.,9.),(490.,1,2.,8.),(771.,1,2.,7.),(1222.,1,3.,8.),
 (1828.,1,3.,9.),(2789.,-1,2.,8.),(3067.,-1,4.,8.),(3189.,1,2.,9.),(3485.,-1,4.,10.),(3977.,1,4.,8.)]
cranes=[(-119.,1,31.,30.),(271.,-1,7.,38.),(633.,-1,4.,21.),(901.,1,6.,29.),
 (1481.,-1,6.,24.),(1763.,-1,4.,29.),(2106.,1,7.,30.),(2543.,1,5.,28.),
 (2796.,1,5.,31.),(3014.,-1,6.,42.),(3111.,-1,13.,38.),(3407.,-1,6.,41.),(3747.,1,7.,33.)]
Q={sign:wall(sign)[0]for sign in [-1,1]}
base=np.load("cache/land.npz")['v']
tin=LinearNDInterpolator(base[:,::2],base[:,1])
def anchor(t,sign,delta):
 xy=interp(t,Q[sign])
 f=normalize(interp(t+1.65,Q[sign])-interp(t-1.65,Q[sign]))
 side=f[::-1]*[-1,1]
 a=xy+side*delta*sign
 y=float(tin(a[None,:])[0])
 return a,y,side
def record(t,sign,n,tag,d=0.,value=0.,silent=False):
 a,y,right=anchor(t,sign,d)
 target=point(t-48.)
 v=normalize(a-target)
 look=v[::-1]*[-1,1]
 if look@right<.13:look=line(t)[1]
 t0,x0,edge=projected(a)
 dist=float((a-point(t))@line(t)[1])*sign
 if not silent:print('%8s %5s  %7.2f  %+3d  railX %5.2f  edge %5.2f  y %5.2f'%(tag,n,t,sign,dist,edge,y))
 assert edge>.01, (tag,n,t,edge)
 return {'t':float(t),'sign':sign,'id':n,'type':tag,'xyz':np.round(xyz(a,y),4).tolist(),'r':right.round(6).tolist(),'look':look.round(6).tolist(),'h':value}
def main():
 items=[record(t,k,j+1,'LED',.232)for j,(t,k) in enumerate(panels)]
 items.extend(record(t,k,label,'post',1.86)for label,t,k in marshals)
 for t,sign,distances in boards:
  for x in distances:
   items.append(record(t-x,sign,x,'board',.26))
 for t,k in zip(timing['activation'],[1,-1]):
  items.append(record(t,k,'DRS','board',.32))
 for j,(t,k,d,h) in enumerate(screens):items.append(record(t,k,j,'screen',d,h))
 for j,(t,k,d,h) in enumerate(cranes):items.append(record(t,k,j,'crane',d,h))
 for j,t in enumerate(np.arange(-108,4111,52.65)):
  sign=1 if t<=185 or t>4058 else 1 if j%2 else -1
  side=1.95
  if t<=185:side=12.71
  items.append(record(t,sign,j,'tower',side,13.91,True))
 (env/'event.json').write_text(json.dumps({'items':items,'timing':timing},separators=(',',':')))
 print('Features',len(items))
if __name__=='__main__':main()

