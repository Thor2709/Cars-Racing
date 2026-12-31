"""Fit event seating to the 2026 visitor diagram, the DTM and the fixed roof in 3DBAG and AHN6.
Temporary grandstand locations are estimates. Seats are scene detail, not a ticketing map."""
from field import *
from shapely import Polygon
import json
# Name, station, offset, seating width, rows, lateral pitch, rake, clearance of first row.
parts=[
 ('Main',-61.16,-20.877,77.42,23,.762,.352,3.75),
 ('Ben Pon',-167.7,-22.2,121,28,.795,.417,2.81),
 ('Pit',74.12,-21.47,178.8,31,.758,.409,2.98),
 ('Tarzan',210.49,-22.31,76.93,25,.761,.401,2.47),
 ('East 1',2375,-21.7,46.1,18,.746,.369,2.061),
 ('East 2',2560,-19.96,60.1,17,.752,.362,2.063),
 ('East 3',2823,-22.38,74.2,24,.736,.412,1.892),
 ('East 4',2926,-20.24,91.34,23,.742,.398,1.96),
 ('Arena in',2942,20.45,76.33,29,.741,.416,2.514),
 ('Arena north',3111,23.74,60.,31,.74,.428,2.733),
 ('Arena exit',3246,20.34,122.8,31,.745,.408,2.717),
 ('Arena out',3352,29.8,70.47,26,.752,.398,2.426),
 ('East 5',3291,-21.4,73.32,18,.743,.361,1.907)]
def fit():
 res=[]
 for name,t,u,width,rows,pitch,rake,h0 in parts:
  a,n=line(t if name!='Main' else 0)
  b=point(t,u)
  res.append([name,b,n,np.sign(u),width,rows,pitch,rake,h0])
 # Corners of the U-shaped arena. Front edges are anchored independently to avoid bent scaffold.
 for name,a,b in [('Arena bend',[567.4,1017.3],[527.31,996.23]),('Arena west',[458.96,1005.32],[437.33,1037.22])]:
  a=np.array(a);b=np.array(b)
  res.append([name,(a+b)*.5,normalize((b-a)[::-1])*[-1,1],1,np.linalg.norm(b-a),27,.728,.421,2.51])
 a,b=np.array([580.61,1069.48]),np.array([516.25,1099.46])
 res.append(['Arena approach',(a+b)*.5,normalize((b-a)[::-1])*[-1,1],-1,np.linalg.norm(b-a),25,.756,.406,2.07])
 return res
def make():
 results=[]
 pic=cv2.imread('cache/rails.jpg')
 def pixel(p):return np.rint((p-[176,404])*1.5).astype(int)
 polys={}
 walls=[np.load('cache/wall%d.npz'%k)['q'] for k in (-1,1)]
 from shapely import LineString
 for name,base,right,side,width,rows,pitch,rake,h0 in fit():
  forward=right[::-1]*[1,-1]
  along=np.linspace(-width/2,width/2,47)
  q=base+along[:,None]*forward
  x=np.arange(rows+1)[:,None,None]*right*side*pitch+q
  y=ground(x)
  target=np.quantile((y-rake*np.arange(rows+1)[:,None]),.993)
  h=max(np.median(y[0])+h0,target+1.05,(y-rake*np.arange(rows+1)[:,None]).max()+1.17)
  if name=='Main':h=8.817
  poly=Polygon(np.concatenate([x[0],x[-1,::-1]]))
  w=[np.ceil(poly.intersection(LineString(line)).length) for line in walls]
  print('%13s base%5.2f front[%4.1f,%4.1f] min step space%5.2f rail intersections%2d'%(name,h,y[0].min(),y[0].max(),np.min(h+rake*np.arange(rows+1)[:,None]-y),sum(w)))
  assert sum(w)==0,name
  for key,p in polys.items():
   if p.intersects(poly):print('  overlap with',key,round(float(p.intersection(poly).area),1))
  polys[name]=poly
  cv2.fillConvexPoly(pic,pixel(np.asarray(poly.exterior.coords)[[0,46,47,93]]),(60,99,193))
  cv2.polylines(pic,[pixel(q)],False,(222,222,246),2)
  results.append(dict(name=name,base=np.round(base,4).tolist(),r=np.round(right,7).tolist(),height=round(float(h),4),width=width,side=int(side),rows=rows,pitch=pitch,rake=rake))
 cv2.imwrite('cache/stands.jpg',pic)
 Path('../build/env/stands.json').write_text(json.dumps(results,separators=(',',':')))
if __name__=='__main__':make()

