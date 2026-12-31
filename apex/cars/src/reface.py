from reflow import *
from scipy.interpolate import RBFInterpolator
import shapely
def rebuild(b):
 m,w,v,n,t,f=item=b.prime
 I,edges,retire=extract(item)
 # Walk the outside boundary of the paint island. The inner loop is the old mouth aperture.
 link=defaultdict(list)
 for a,d in edges:
  link[a].append(d);link[d].append(a)
 walk=[I[0]]
 for j in range(len(I)-1):
  walk.append(next(k for k in link[walk[-1]] if k not in walk))
 ext=v[walk,:2];base=v[walk,2]
 def shape(xy):
  X,Y=xy.T;X=X-.018
  D=.531-Y
  return 2.50-.098*X*X-.151*X**4-D**2*(4.0+2.31*X*X+4.45*D)
 offset=base-shape(ext)
 # Interpolate deviations from the crown of the pressed steel at the join.
 fn=RBFInterpolator(ext,offset,smoothing=.00086,kernel='thin_plate_spline')
 def fair(x,y):
  xy=np.stack((x,y),-1).reshape(-1,2)
  return (shape(xy)+fn(xy)).reshape(x.shape)
 # A regular inner quad grid is dense across the lip roll, continuous around the old slit.
 w1,h1=(157,72) if b.hi else (107,52)
 x,u=np.meshgrid(np.linspace(-.551,.579,w1),np.linspace(0,1,h1))
 low=.270+.136*(x-.018)**2
 y=low*(1-u)+.501*u
 X=x.flatten();Y=y.flatten();Z=fair(X,Y)
 idx=np.arange(len(v),len(v)+len(X)).reshape(x.shape)
 rect=np.r_[idx[0],idx[1:,-1],idx[-1,-2::-1],idx[-2:0:-1,0]]
 uv0=.335+(X-.01)*.133
 uv1=-.949+( .529-Y)*.279+.436*(.515-Y)**2
 t=np.vstack((t,np.c_[uv0,uv1]))
 eps=.00024
 nx=(fair(X-eps,Y)-fair(X+eps,Y))/(eps*2)
 ny=(fair(X,Y-eps)-fair(X,Y+eps))/(eps*2)
 n=np.vstack([n,unit(np.c_[nx,ny,np.ones(len(Y))])])
 v=np.vstack((v,np.c_[X,Y,Z]))
 ring=shapely.Polygon(ext,[v[rect,:2]])
 assert ring.is_valid,shapely.is_valid_reason(ring)
 outer=shapely.constrained_delaunay_triangles(ring)
 ids={tuple(v[i,:2]):i for i in list(rect)+list(walk)}
 sew=np.array([[ids[tuple(pt)] for pt in list(tri.exterior.coords)[:3]] for tri in outer.geoms])
 V=v[sew]
 backwards=np.cross(V[:,1]-V[:,0],V[:,2]-V[:,0])[:,2]<0
 sew[backwards]=sew[backwards,::-1]
 J=idx[:-1,:-1].ravel()
 # Removing everything that belonged to the original interior eliminates double walls.
 outside=f[~retire]
 f=np.vstack([outside,sew,np.c_[J,J+1,J+w1+1],np.c_[J,J+w1+1,J+w1]])
 at=next(j for j,t in enumerate(b.geo) if t is item)
 b.geo[at]=b.prime=(m,0,v,n,t,f)
 return fair

