from bake import *
from export import export
def fix(i):
 for sz in [4096,1024]:
  img=bake(i,eyes[i],source(i)[1](eyes[i]),sz)[0]
  img.save(f'cache/{i}-{eyes[i]}-{sz}.base','JPEG',quality=95,subsampling=0)
  export(i,sz)
if __name__=='__main__':
 import multiprocessing
 with multiprocessing.Pool(3) as pool:pool.map(fix,[2,3,4,0,1])
