"""G11 glazing study. Build with python bmw06.py from road.
The default builder preserves the exact 05 drawing for comparison.
"""
from forms import np,P,root

def daylight(front):
 # Guided by the profile rays over the 05 skin. Keep the shape of the
 # heated rear opening independent of the side windows. Upper and lower
 # widths are fractions of the actual rolled roof surface.
 rear=(3474,4400,.932,.945,30,-52,83)
 # Distinct movable and fixed pieces, each with a full return and seal.
 doors=[[(1744,990),(1977,1164),(2219,1290),(2411,1365),(2584,1399),(2792,1412),
         (2649,1025),(2167,1009)],
        [(2894,1413),(3094,1413),(3322,1398),(3526,1352),(3500,1047),(2810,1029)],
        [(3544,1346),(3684,1313),(3770,1276),(3834,1225),(3862,1179),(3858,1143),(3792,1052),(3518,1047)]]
 return (front,rear),doors

def finisher(b,side,windows,casting):
 # Flush black reveal between the two rear seals over a painted return.
 # Extend the spine into the upper and lower weatherstrips.
 # Two door-mounted gloss caps and the separate rubber strip between
 # them. Let the existing gasket define the edge instead of assuming
 # that a cut would meet a perfectly straight B-pillar stamping.
 from upper import region
 import shapely
 # The opening corners are radiused. Run the black band behind each one.
 def loop(points):return shapely.Polygon(points)
 frame=loop([(2630,1020),(2782,1415),(2905,1415),(2828,1023)])
 edge=loop([(2729,1008),(2841,1425),(2846,1425),(2734,1008)])
 trim=frame.difference(edge).difference(windows[0]).difference(windows[1])
 # A continuous black outer surround follows the measured aperture.
 # Keep the rolled edge close to the actual radiused cut.
 whole=shapely.union_all([*windows,frame,loop([(3486,1048),(3513,1350),(3552,1345),(3524,1048)])])
 belt=whole.buffer(10.,join_style='round',quad_segs=4).difference(whole)
 border=shapely.union_all([belt,trim])
 def patch(poly,amount,material):
  if poly.is_empty:return
  def face(x,y):return casting(x,y)+P(np.zeros_like(x),np.zeros_like(x),np.full_like(x,amount*side))
  region(b,material,poly,face,[0,0,side],step=15.)
 patch(border,1.7,'Gloss')
 if getattr(b,'g11_optics',False):
  # Bright outer frame. The belt crosses the two gloss black uprights.
  from panels import open_cv,refine
  outline=open_cv([(1741.,985.),(1980.,1173.),(2218.,1300.),(2411.,1375.),
    (2582.,1408.),(2792.,1421.),(3104.,1422.),(3328.,1407.),(3545.,1359.),
    (3690.,1323.),(3780.,1283.),(3847.,1227.),(3875.,1179.),(3870.,1138.),
    (3798.,1043.),(3498.,1036.),(2812.,1019.),(2164.,1001.),(1741.,985.)],22.)
  x,y=refine(outline,14.).T
  rail=casting(x,y)+[0.,0.,7.6*side]
  b.tube('Bright',rail,7.3,7,axis=[0,0,side])
 patch(edge.intersection(frame),.88,'Rubber')
 x=np.linspace(3509.,3535.,23)
 y=np.linspace(1047.,1348.,23)
 a=np.array([-8.,-6.,-4.,4.,6.,8.])
 h=np.array([0.35,2.,2.6,2.6,2.,.35])
 g=casting((x[:,None]+a).ravel(),np.repeat(y,len(a))).reshape(len(y),len(a),3)
 g[:,:,2]+=side*h
 b.sheet('Gloss',g,[0,0,side])
 b.tube('Rubber',g[:,1],2.2,6,axis=[0,0,side])
 b.tube('Rubber',g[:,-2],2.2,6,axis=[0,0,side])

def build(target,detail=2,optics=False):
 from body import Body
 from finish import dress
 from glb import export
 b=Body(14,detail,revision=6)
 b.g11_optics=optics
 b.panels();b.cabin();dress(b)
 assert len(b.windowJoints)==8
 export(b,root.parent/'dev/bmw06'/target/'14.glb')

if __name__=='__main__':
 import sys
 build(sys.argv[1]if len(sys.argv)>1 else 'trial')
