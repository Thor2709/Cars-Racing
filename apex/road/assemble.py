"""Run 'python assemble.py first 8 ... 14' for the original lofts.
The source meshes, wheel dimensions and axle positions are specified in mm.
"""
import sys
from body import Body
from glb import export,root,np

def rims(b):
 for j,key in enumerate(['FL','FR','RL','RR']):
  side=1 if j%2 else -1
  b.part=key;centre=b.origins[key]
  r=b.rad[j//2];w=b.tyres[j//2,0]*.5;lip=b.rim[j//2]
  b.lathe('Tyre',centre,[0,0,side],[(-w*.92,lip-3),(-w,lip+21),(-w*.98,r-29),(-w*.9,r-6),(-w*.78,r),(w*.78,r),(w*.9,r-6),(w*.98,r-29),(w,lip+21),(w*.92,lip-3)],72)
  b.lathe('Alloy',centre,[0,0,side],[(-w*.9,.001),(-w*.9,lip),(w*.92,lip),(w*.94,lip-10),(w*.77,lip-16),(w*.52,lip-19),(w*.72,66),(w*.76,48),(w*.73,.001)],48)
 b.part='Shell'
def build(slot,stage):
 if stage=="first" and (root/stage/f"{slot}.glb").exists():
  raise FileExistsError('Do not replace the preserved initial model')
 b=Body(slot,{'first':0,'models':1,'output':2,'draft':1,'study':2}[stage])
 b.panels();b.cabin()
 if stage=='first':rims(b)
 else:
  from finish import dress
  dress(b)
 export(b,root/stage/f'{slot}.glb')
if __name__=='__main__':
 for item in (sys.argv[2:] or range(8,15)):build(int(item),sys.argv[1])

