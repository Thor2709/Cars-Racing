from shape import *
for i in range(8):
 p=json.load(open('fit/%d.json'%i))['p']
 for m,w,v,n,uv,f in items(i):
  if m!=[3,3,3,0,0,0,0,1][i]:continue
  v=morph(i,v,w,p)
  edge=v[f[:,[0,1,2,0]]];v1=edge[:,:-1].reshape(-1,3);v2=edge[:,1:].reshape(-1,3)
  use=(v1[:,0]<.001)&(v2[:,0]>=.001)
  s,t=v1[use],v2[use];c=s+(.001-s[:,0:1])/(t[:,0:1]-s[:,0:1])*(t-s)
  print(i,' '.join('%.3f:%.3f'%(y,z) for x,y,z in sorted(c.tolist(),key=lambda x:x[1]) if z>1.51 and y<1))
