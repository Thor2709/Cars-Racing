"""Inspection crops. Reproject the original GLB at a recorded pixel.
Compare an unchanged lens, aim point and exposure palette in two exports.
"""
from leaks import *
def local(slot,stage,camera,xy,extent,out):
 d,att=decode(root/stage/f'{slot}.glb')
 v=[];faces=[];offset=0
 palette=np.array([[17,31,43],[121,149,163],[21,93,115],[255,119,58],[58,76,89],[236,240,234],[6,17,30],[193,210,219]],np.uint8)
 for node,m,p,n,f in batches(d,att):
  c=3 if m in ('Leather','Dash','Hide','Oak','Wood','Suede','Russet','Cognac','Halo','Driver display') else 2 if m in ('Glass','Privacy') else 5 if m in ('Bright','Silvered')else 4 if m in ('Steel','Gunmetal','Satin')else 6 if m in ('Rubber','Well','Gloss','Shadow')else 7 if m in ('Art','Ink')else 1
  v.append(p*[-.001,.001,-.001])
  faces.append(np.c_[f.astype(int)+offset,np.full(len(f),c)])
  offset+=len(p)
 v=np.ascontiguousarray(np.vstack(v),'f')
 f=np.ascontiguousarray(np.vstack(faces),'u4')
 screen=project_mesh(v,f);C=np.float64(angles(slot)[camera]).copy()
 center=(np.array(xy)+.5)/2.
 zoom=1000./extent
 C[4]*=zoom;C[5:]=[250.,150.]+(C[5:]-center)*zoom
 pixels=screen(C,1200)
 im=palette[pixels]
 cv2.imwrite(str(out),im[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,98])
 return np.count_nonzero(pixels==3)
if __name__=='__main__':
 dest=root.parent/'dev/road05'/sys.argv[2];dest.mkdir(exist_ok=True,parents=True)
 for i,cam,x,y,ap in [(11,'Photo',295,219,35),(13,'Orbit-000',773,184,35),(10,'Orbit-015',269,207,33),(14,'Tail',461,259,20)]:
  print(i,local(i,sys.argv[1],cam,[x,y],ap,dest/(str(i)+'-seal.jpg')),flush=True)
