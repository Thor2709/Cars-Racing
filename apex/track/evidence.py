"""Identify structural bays, heights and apron boundaries relative to the starting grid."""
from field import *
from bag import load
def axes(xz):
 d=xz-p[0]
 return np.stack([d@np.array([r[0,1],-r[0,0]]),d@r[0]],-1)
def along(t,x):
 return p[0]+r[0]*np.asarray(x)[...,None]+np.array([r[0,1],-r[0,0]])*np.asarray(t)[...,None]
def survey():
 obj=load()
 for key in ['004757-0','001448-0']:
  v=obj[key]
  print(key,'rect',np.round(axes(v['rect']),3).tolist())
  print('Roof outline and height range')
  for (ring,*holes),typ in v['faces']:
   if typ=='RoofSurface':
    a=axes(ring[:,::2])
    if np.ptp(a[:,1])>1.9 and np.ptp(a[:,0])>3:
     print(a.min(0).round(2),a.max(0).round(2),[round(float(i),2) for i in (ring[:,1].min(),ring[:,1].max())])
def inspect():
 w=arr('elevation')
 ground=terrain()
 for k in range(-140,201,5):
  pt=along(np.arange(k-1,k+1,.25)[:,None],np.arange(-45,49,.25))
  ht=sample(w,pt).max(0)
  print('%4d'%k, ''.join(" .:ik%#@"[np.searchsorted([6,8,11,13,16,19,22],q)] for q in ht.reshape(-1,4).max(1)))
 print('    ',''.join(str(k).ljust(5)for k in range(-45,49,5)))
def detail():
 w=arr('elevation')
 for a,b,start,end in [(-70,-30,-41,-12),(-60,-42,11,43),(-32,100,16,44),(123,168,16,44)]:
  pt=along(np.arange(a,b,.5)[:,None],np.arange(start,end,.25))
  ht=sample(w,pt).reshape(len(pt),-1,4).max(2)
  print('Range',a,b,'max s within strip')
  print(' '.join('%d:%.1f'% (i+start,y) for i,y in enumerate(np.percentile(ht,91,axis=0))))
for fn in __import__('sys').argv[1:]:globals()[fn]()

