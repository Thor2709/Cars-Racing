"""1977 V8 Vantage. Bolt-on spoiler, production manual, painted blank.
The original export stays available as a control. Working dimensions in mm.
Photograph poses, tested edges and variant choices are in docs/V540.md.
"""
from optics import *
from db5 import seal
from scipy.interpolate import CubicSpline
from fittings import note
# The upper stations follow the bonnet round into the parent surface.
# Each row gives arc, centre (x,y), 9 (x,y,z) points and a side height.
# The step in the outer wings surrounds a large recessed Lucas bowl.
stations=([0,284,389,529,655,740,800,860,929,1008,1115],1043,[
[190, 67,204, 69,203,284, 72,203,389, 77,203,529, 86,204,655, 95,205,740, 111,205,790, 147,205,817, 221,203,832, 317,199,848,176],
[207, 51,212, 52,212,284, 55,212,389, 61,212,529, 70,213,655, 77,213,740, 91,213,794, 119,214,827, 203,211,844, 313,206,863,190],
[219, 54,221, 55,221,284, 58,221,389, 64,221,529, 74,222,655, 81,222,740, 95,222,794, 125,222,827, 204,220,843, 313,214,862,203],
[239, 78,231, 81,231,284, 83,231,389, 90,231,529, 99,231,655, 107,232,740, 118,232,793, 149,232,817, 220,232,834, 316,229,857,219],
[271, 95,271, 98,271,284,101,271,389,108,271,529,121,271,655,135,271,740,146,271,790,173,271,811,235,270,830,328,269,856,251],
[332, 94,332, 97,332,284,101,332,389,111,332,529,131,332,655,151,332,740,164,332,790,183,332,811,242,331,833,327,332,862,311],
[396, 92,396, 95,396,284, 98,396,389,106,396,529,129,396,655,146,396,740,160,396,790,180,396,811,244,396,836,328,396,861,383],
[450, 86,450, 89,450,284, 92,450,389,101,450,529,117,450,655,132,450,740,148,450,790,174,450,811,231,450,839,328,450,865,446],
[483, 76,483, 79,483,284, 82,483,389, 91,483,529,101,481,655,113,481,740,133,479,790,159,479,811,216,479,839,324,479,864,475],
[507, 72,507, 74,507,284, 77,507,389, 82,507,529, 86,505,655, 95,505,740,113,506,790,146,505,811,210,505,838,321,505,862,501],
[555, 70,555, 72,555,284, 75,555,389, 81,555,529, 80,555,655, 87,555,740,106,555,790,141,555,811,209,555,836,319,555,861,550],
[613, 70,613, 72,613,284, 75,613,389, 81,613,529, 80,613,655, 86,613,740,106,613,790,141,613,811,210,613,837,319,613,859,609],
[657, 71,657, 73,657,284, 76,657,389, 82,657,529, 82,659,655, 89,659,740,110,657,790,143,654,811,211,654,835,321,653,858,651],
[686, 71,686, 73,686,284, 76,686,389, 85,686,529, 87,689,655, 95,689,740,115,686,789,149,682,807,214,680,831,323,680,855,677],
[704, 69,704, 71,704,284, 76,704,389, 89,704,529, 93,710,655,103,708,740,123,702,788,157,700,803,221,700,829,323,699,854,697],
[722, 68,722, 70,722,284, 74,722,389, 98,720,529,106,727,655,119,726,739,140,719,786,172,717,803,234,716,827,325,715,855,716],
[745, 78,742, 80,742,284, 84,741,389,115,737,529,126,747,655,136,747,738,160,737,783,191,734,803,250,733,826,340,731,855,731],
[777,102,757,104,757,284,109,757,389,138,753,529,151,764,655,164,763,735,184,756,780,214,753,802,267,750,824,351,749,852,744],
[824,146,773,149,772,284,154,771,389,181,770,529,189,782,655,199,783,727,218,773,775,244,765,799,290,763,824,365,759,854,757],
[874,200,790,203,789,284,207,788,389,231,787,529,237,798,655,244,797,719,260,790,765,285,781,796,322,778,827,384,772,860,768],
[926,265,807,265,806,282,268,805,389,285,803,529,291,813,655,301,812,712,316,808,754,333,799,795,355,792,830,402,784,862,777],
[982,346,824,348,822,281,350,820,386,357,819,524,363,830,645,370,828,716,377,824,762,385,815,802,397,808,837,420,794,867,785]])
def setup(b):
 b.tail540=lower_shell(b)
 b.nose540=stations
 b.shoulder_drop=59.
 b.atlas='11r6'
 b.frontFair=finish_corners
 k=b.sash.x
 high=b.sash(k)
 high[:6]=[735.,783.,841.,880.,897.,906.]
 b.sash=CubicSpline(k,high,bc_type='natural')
 width=b.half(k);width[:4]=[792.,823.,874.,901.]
 b.half=CubicSpline(k,width,bc_type='natural')
 b.deck77=CubicSpline([213.,326.,442.,589.,812.,1062.,1332.,1638.,1842.],
   [795.,821.,839.,859.,880.,899.,916.,935.,946.],bc_type='natural')
def deck(b,x,a,ys):
 k=clamp(a/b.spinewidth)
 h=b.deck77(clamp(x,176.,1842.))
 wing=b.sash(x)
 q=lerp(h-18.*k*k,wing,soften((k-.742)/.258))
 u=clamp((a-b.spinewidth)/(1.-b.spinewidth))
 q-=b.shoulder_drop*(1.-np.sqrt(np.maximum(0.,1.-u*u)))
 return lerp(q,ys,soften((x-1249.)/454.))
def finish_corners(q,xs,ys):
 from scipy.interpolate import RectBivariateSpline
 from scipy.ndimage import gaussian_filter
 # Sharper raised centre panel inboard of the two outer buckets.
 a=np.linspace(0.,xs[-1],221)
 t=np.linspace(ys[0],ys[-1],181)
 def res(g,x,y,u,v):
  return np.stack([RectBivariateSpline(y,x,m)(v,u) for m in g.transpose(2,0,1)],axis=-1)
 g=res(q,xs,ys,a,t)
 x,y,z=g.transpose(2,0,1)
 fade=soften((t[:,None]-679.)/63.)*(1.-soften((t[:,None]-843.)/154.))
 centre=1.-soften((z-347.-.393*clamp(x-67.,0.,344.))/48.)
 g[...,1]+=fade*(centre*13.-5.)
 g[...,0]+=fade*(12.-centre*14.)
 smooth=gaussian_filter(g,[1.18,2.31,0],mode='reflect')
 w=soften((a-3.)/49.)*(1.-soften((a-1000.)/99.))
 w=w*soften((t[:,None]-209.)/74.)*(1.-soften((t[:,None]-981.)/47.))
 g=lerp(g,smooth,w[...,None])
 # Tighten the lip into the wing without the kick at the lower side.
 # Preserve mirror symmetry, the common edge and the far shoulder.
 dx=soften((a-713.)/214.)*(1.-soften((a-982.)/119.))
 g[...,2]-=(14.*dx* (1.-soften((t[:,None]-229.)/61.)))
 # Keep the bumper corner near the front wing and take the local
 # double bend out of the reflection from crown to door.
 relief=soften((t[:,None]-610.)/112.)*(1.-soften((t[:,None]-925.)/107.))
 q=soften((a-302.)/416.)*(1.-soften((a-997.)/117.))*relief
 for _ in range(2):
  g=lerp(g,gaussian_filter(g,[3.92,5.4,0],mode='nearest'),q[...,None])
 # Smooth the return round the whole lower opening, including in the
 # vertical plane where the 1977 valance has a soft radius.
 lip=(1.-soften((t[:,None]-254.)/78.))*soften((a-616.)/255.)*(1.-soften((a-1006.)/97.))
 g=lerp(g,gaussian_filter(g,[1.42,4.,0],mode='nearest'),lip[...,None]*.77)

 return res(g,a,t,xs,ys)

def open_blank(b,p):
 # Shallow scallop at both ends, a short step above each driving light,
 # and the subtly crowned top rail. Fold the metal inside the perimeter.
 half=[[0,699],[188,698],[346,696],[365,694],[378,682],[397,672],
       [417,667],[479,662],[501,656],[511,637],[513,572],[512,544],
       [505,528],[492,521],[465,519],[0,514]]
 cut=smooth_loop(half+[[-a,d]for a,d in half[-2:0:-1]],6,True,12.)
 p.pocket(cut,34.,1,'Paint','Paint',.929,[-1,0,0],'sealed radiator panel')
 seal(b,p,cut,['Shadow','Shadow','Bright','Bright','Bright','Steel','Shadow'],
   [(-6.8,-1.9),(-5.9,.85),(-3.,1.14),(-1.9,4.3),(1.8,5.7),(4.9,4.4),(6.3,-2.),(5.46,-7.6)])
 # The two auxiliary lights sit on feet pressed into the bumper.
 for sg in (-1.,1.):
  centre=P(41.,603.,sg*303.5)
  axis=unit(P(-1.,.012,.019*sg))
  b.lathe('Gloss',centre,axis,[(-69,19),(-62,55),(-49,71),(-27,85),(-12,91),(-4,89)],49)
  b.lathe('Bright',centre,axis,[(-57,64),(-44,78),(-23,87),(-17,91),(-9,91)],54)
  b.lathe('Steel',centre,axis,[(-68,1),(-68,41),(-62,55)],38)
  b.lathe('Bright',P(62.,491.,sg*302.),P(0.,1.,0.),
     [(-7,36),(0,35),(5,34),(8,19),(15,17),(22,17),(25,28),(32,28),(33,7)],26)
  b.lathe('Gloss',P(62.,490.,sg*302.),P(0.,1.,0.),[(-8,40),(1,40),(4,32)],25)
  roundlamp(b,centre,axis,85.05,'Full beam','Bright')
def bucket(b,p,sg):
 # One aperture in the wing. Behind the painted return is a long
 # cylindrical cup and a recessed main beam. Retaining screws sit
 # in the return where they can be seen in the elevated view.
 ring=squircle(659.,614.,221.,204.,84,.927)
 p.pocket(ring,116.,sg,'Paint','Well',.906,[-1.,0,0.],'main beam tunnel')
 seal(b,p,ring,'Paint',[(-7.,-1.6),(-4.,1.1),(-1.,2.6),(1.,2.8),(3.6,.9),(5.,-4.),(4.82,-17.)],sg)
 c=P(154.,614.2,sg*660.)
 n=unit(P(-1.,.04,.025*sg))
 b.lathe('Gloss',c,n,[(-38,76),(-21,94),(-13,97),(5,97),(7,94),(6,84)],62)
 roundlamp(b,c,n,87.7,True,'Steel')
 for a in (-1.15,1.15,pi):
  h=unit(P(0.,np.cos(a),sg*np.sin(a)))
  u=unit(np.cross(h,n))
  x=P(130.,613.,sg*659.)+h*101.
  b.rod('Steel',x+h*7.,x-h*5.,3.55,10)
  b.tube('Shadow',[x-5.45*h-2*u,x-5.45*h+2*u],.52,4)
def side_light(b,sg):
 p=b.press[0]
 f=p.side(sg)
 x,y=1025.,678.
 c=squircle(x,y,58.,22.,31,.784)
 f.plaque('Shadow',c,3.2,.7,1.6,'Gloss')
 f.plaque('Amber',squircle(x,y,55.,21.,32,.707),5.8,2.9,1.2,'Amber')
 f.fill('Amber glass',squircle(x,y,56.,22.,32,.769),6.1,6.,5,2.)
 for a in np.linspace(-20,20,9):
  f.seam('Amber',[(x+a,y-7.),(x+a,y+7.)],.6,9.5-2.*(a/20.)**2,7.,4)
 note(b,'repeater',p.offset(x,y,9.1))
def air_dam(b,p):
 # One physical opening in the centre and two small unobstructed
 # cooling intakes. All three open into separate ducts.
 cooler=rect(0.,369.,603.,172.,20.,7)
 p.pocket(cooler,160.,1,'Shadow','Well',.91,[-1.,0.,0.],'radiator inlet')
 seal(b,p,cooler,'Paint',[(-4.8,-1.7),(-2.4,.5),(.7,.4),(2.4,-3.),(2.6,-9.)])
 wall=p.field
 for h in np.linspace(296.,443.,28 if b.detail>1 else 19):
  wall.seam('Gloss',[(-269.,h),(269.,h)],1.4,-138.,18.,5)
 for k in np.linspace(-261.,261.,24):
  wall.seam('Shadow',[(k,298.),(k,443.)],1.46,-142.,31.,4)
 for sg in [-1.,1.]:
  f=p.side(sg)
  # A pair of metal support straps holds the plate clear of the core.
  b.rod('Steel',P(125.,283.,sg*131.),P(124.,464.,sg*131.),5.6,8)
  h=rect(466.,360.,174.,104.,15.,7)
  p.pocket(h,187.,sg,'Shadow','Well',.78,[-1.,0,0],'outboard cooling duct')
  seal(b,p,h,'Paint',[(-6.,-1.4),(-2.7,1.),(-.8,1.32),(2.,-.6),(3.6,-4.2),(4.,-11.)],sg)
  for y in np.linspace(322.,398.,12):
   f.seam('Gloss',[(404.,y),(528.,y)],1.3,-159.,14.,5)
  # The rectangular combination lamp is one moulding with a clear
  # outer section, an amber indicator and a pair of corner screws.
  c=rect(644.,392.5,143.,56.,9.)
  p.pocket(c,24.,sg,'Shadow','Well',.91,[-1.,0,0],'position and indicator')
  seal(b,p,c,['Shadow','Shadow','Bright','Bright','Bright','Steel'],
    [(-5.,-1.7),(-4.,1.5),(-2.,2.),(-1.4,5.),(1.3,5.2),(3.4,4.),(4.,-6.)],sg)
  chamber(b,f,'Amber',620.,392.5,84.,50.,1.2,6,16,'Gloss')
  chamber(b,f,'Position',686.,392.5,51.5,49.5,1.2,5,10,'Steel')
  for at in [587.,702.]:
   pt=p.offset(at*sg,392.,9.);n=p.normal_at(sg*at,391.)
   b.rod('Steel',pt-n*10.,pt,3.38,9)
   b.tube('Shadow',[pt+n*.31+P(0,-1.9,0),pt+n*.31+P(0,1.9,0)],.53,4)
 # The steel number plate sits on separate brackets. Match the dark
 # treatment without copying a specific registered car's number.
 flat=Field(b,lambda z,y,d:P(15.-d,y,z-11.),[-1,0,0])
 flat.plaque('Gloss',rect(0,359.,513.,113.,5.),4.5,.1,1.9,'Steel')
 flat.art('front',0.,359.,511.,107.,6.6,19)
 for sg in (-1.,1.):
  b.rod('Steel',[32.,355.,sg*244.-6.],[7.,355.,sg*244.-6.],2.83,10)
  b.box('Gloss',P(72.,356.,sg*131.),[116.,17.,27.],4.)
  b.box('Steel',P(21.,356.,sg*131.),[15.,93.,34.],5.)
 lip=np.linspace(-1109.,1109.,159)
 b.tube('Paint',p.sample(lip,208.),3.25,7)
 b.tube('Shadow',p.sample(lip,191.),3.,7)

def bumper(b,p):
 # Narrow chrome blade, tightly curled outer face. The wrap climbs
 # onto the lower part of the wing on both sides of the car.
 s=np.linspace(-1104.,1104.,201 if b.detail>1 else 127)
 corner=soften((abs(s)-664.)/343.)
 ends=soften((abs(s)-1048.)/61.)
 width=(1.-ends)**.5
 a=soften((abs(s)-355.)/355.)
 height=474.-1.*corner-2.8*ends
 outside=56.+a*10.-corner*55.
 def edge(r,y):
  return p.offset(s,height+width*y*.88,6+width*(r*(outside-6)))
 g=np.array([edge(r,y)for r,y in [(-.21,7.),(-.11,17.),(.27,20.),(.71,20.),
            (.9,16.),(.987,11.),(1.,5.),(.973,-5.),(.89,-12.),(.74,-16.),
            (.36,-19.),(-.1,-18.),(-.22,-6.),(-.21,7.)]])
 b.sheet('Bright',g,g-g.mean(axis=0),loop=[0])
 b.tube('Steel',edge(.932,-9.),1.05,5)
 # Narrow fittings like those mounted on the blue production manual.
 for sg in (-1.,1.):
  h=np.float64([348.,351.,361.,378.,432.,485.,500.,505.,508.,510.])
  x=np.float64([32.,26.,24.,22.,16.,13.,14.,19.,29.,44.])
  width=np.float64([21.,27.,30.,32.,34.,36.,35.,32.,28.,23.])
  phi=np.linspace(0.,2.*pi,33);sx=np.cos(phi);sy=np.sin(phi)
  def flatten(a):return np.sign(a)*np.abs(a)**.466
  depth=51.-(h-352.)*.071
  z=540.
  g=P(x[:,None]+depth[:,None]*(1.032+flatten(sx)),h[:,None],
     sg*z+width[:,None]*flatten(sy))
  b.sheet('Bright',g,g-g.mean(1)[:,None,:],loop=[1])
  for row,sign in [(0,-1),(-1,1)]:
   rim=g[row]
   b.sheet('Bright',np.stack([rim,rim*.0001+rim.mean(0)*.9999]),[0,sign,0])
  s=np.linspace(-1.,1.,17)
  h=np.array([351.,354.,360.,380.,420.,458.,478.,487.])
  x=np.array([20.,15.,13.,10.,4.8,0.,2.,8.])
  width=np.array([13.,18.,20.,21.,22.,23.,22.,16.])
  face=P(x[:,None]+7.*s**5*s,h[:,None],sg*z+width[:,None]*s)
  b.sheet('Rubber',face,[-1,0,0])
  for k,axis in [(-1,1),(0,-1)]:
   b.sheet('Rubber',np.stack([face[:,k],face[:,k]+[22.,0.,0.]]),[0,0,axis])
   b.sheet('Rubber',np.stack([face[k],face[k]+[22.,0.,0.]]),[0,axis,0])

def lower_shell(b):
 # Rear contours in local station coordinates. Setbacks measured from
 # the rearmost point of the bumper. End heights meet the quarter panels.
 return ([0,315,481,610,716,780,851,953,1088],1102,[
 [283,367,267, 370,264,313,343,273,464,314,289,565,311,301,637,333,301,709,349,292,757,369,297,804,301],
 [317,207,315, 215,315,315,208,315,480,216,316,604,233,321,695,251,323,737,279,317,774,333,323,827,328],
 [350,112,353, 115,353,315,120,353,481,126,354,610,142,360,714,170,363,766,214,369,807,296,368,848,359],
 [405,78,405, 80,405,315,85,405,481,91,405,610,102,409,716,126,415,780,165,418,823,268,419,867,411],
 [463,64,463, 65,463,315,69,463,481,74,463,610,86,463,716,104,463,780,147,464,833,244,465,880,458],
 [513,58,513, 59,513,315,63,513,481,68,513,610,78,513,716,98,513,780,140,513,833,244,513,880,506],
 [565,54,565, 55,565,315,59,565,481,65,565,610,74,565,716,92,565,780,137,565,832,241,565,880,558],
 [603,50,603, 51,603,315,55,603,481,60,603,610,70,603,716,89,603,780,132,603,832,238,603,879,596],
 [627,47,627, 49,627,315,53,627,481,58,627,610,67,627,716,85,627,780,129,627,831,237,627,876,619],
 [646,48,646, 50,646,315,54,646,481,58,646,610,66,646,716,84,646,780,127,646,831,235,646,875,636],
 [660,63,660, 65,660,315,67,660,481,70,660,610,73,660,716,86,660,780,128,660,831,235,660,874,648],
 [685,91,685, 92,685,315,92,685,481,93,685,610,93,685,716,95,685,780,129,685,831,234,685,872,669],
 [725,98,725, 98,725,315,97,725,481,97,725,610,97,725,716,104,725,780,136,725,831,236,723,870,702],
 [766,88,766, 89,766,315,91,766,481,93,766,610,98,766,716,112,765,780,144,763,829,242,760,867,733],
 [794,56,794, 57,794,315,60,794,481,65,794,610,76,792,716,99,789,780,142,786,828,245,781,865,753],
 [808,53,808, 54,808,315,58,808,481,62,807,610,73,804,716,98,801,780,147,796,827,252,788,865,764],
 [833,63,827, 64,827,315,67,827,481,73,826,610,85,822,716,114,818,780,162,812,826,262,798,864,775],
 [876,107,834,108,834,315,110,834,481,115,834,610,127,832,715,150,830,775,191,826,827,278,812,864,781],
 [944,182,837,183,837,314,185,837,477,190,838,606,205,839,705,220,841,777,249,840,827,314,829,871,787],
 [1022,295,830,296,830,319,296,831,485,298,834,609,304,843,721,311,846,782,327,845,833,357,834,875,792]])
def rear_lamps(b,p):
 for sg in [-1.,1.]:
  # Recess a single combination unit into the shelf on either side of
  # the lock. A framed reflex panel is part of the red outer lens.
  outline=rect(601.,725.,304.,110.,13.,7)
  p.pocket(outline,26.,sg,'Shadow','Well',.931,[1.,0.,0.],'rear combination lamp')
  seal(b,p,outline,['Rubber','Rubber','Steel','Bright','Bright','Gloss'],
    [(-5.,-1.2),(-3.,1.3),(-1.8,2.9),(-1.,5.7),(1.,6.8),(3.6,5.3),(4.,-2.3)],sg)
  f=Field(b,lambda z,y,d:P(4594.+d-.9*((z-600.)/150.)**2,y-3.,z*sg),[1.,0.,0.])
  # Close the return against the shelf with a deep rubber band.
  gasket=rect(601.,725.,298.,103.,12.,7)
  g=np.stack([f.pts(gasket,i)for i in (-41.,-34.,-9.,-4.,1.,2.)])
  b.sheet('Rubber',g,g-g.mean(1)[:,None,:],loop=[1])
  f.seam('Bright',gasket,2.,3.,11.)
  f.plaque('Shadow',rect(601.,725.,297.,104.,9.),1.6,.31,1.87,'Steel')
  for d,w,m in [(488.,69.,'Reverse'),(563.,81.,'Amber'),(641.,74.,'Brake'),(711.,65.,'Lens')]:
   pt=chamber(b,f,m,d,725.,w,101.,4.3,8.,12,'Gloss')
   if m=='Brake':wire(b,False,pt,sg*.092)
  # Separate chrome and black lips, screw heads and flutes on each
  # moulding. Passive ruby insert between the two red sections.
  f.plaque('Red glass',rect(639.,725.,51.,72.,5.),16.,1.,2.,'Steel')
  for k in range(-4,5):
   y=725.+k*7.
   f.seam('Lens',[(619.,y),(659.,y)],.8,17.5,8.,4)
  for z,y in [(463.,687.),(585.,764.),(737.,688.)]:
   a=f.pts(P(z,y),16.)
   b.rod('Alloy',a-P(7,0,0),a,3.3,9)
   b.tube('Shadow',[a+P(.45,-1.92,0),a+P(.45,1.92,0)],.52,4)
 pt=p.sample(0.,737.)
 b.lathe('Bright',pt,P(1.,0.,0.),[(-4.,24.),(4.,24.),(9.,17.8),(27.,16.9),(29.,14.),(28.,1.)],28)
 b.rod('Steel',pt+P(28,0,0),pt+P(30,0,0),9.61,22)
 b.tube('Gloss',[pt+P(30.6,6.,0.),pt+P(30.6,-6.,0.)],1.41,6)
def bolt_lip(b,p):
 # Broad bolt-on assembly. Separate joints at each end of the bootlid.
 u=np.linspace(-1.,1.,137)
 a=abs(u)
 def band(x,y,w):
  fold=soften((a-.705)/.295)
  return P(x-14.*a*a-55.*a**12,y-fold*36.-5.1*a*a,u*w)
 prof=[(4349.,831.,756.),(4394.,840.,789.),(4478.,856.,796.),(4543.,875.,798.),
       (4593.,894.,799.),(4628.,900.,800.),(4638.,899.,800.),(4646.,891.,798.),
       (4647.,879.,797.),(4635.,844.,797.),(4632.,833.,797.),(4628.,830.,797.),
       (4613.,829.,796.),(4592.,818.,796.),(4530.,812.,753.)]
 g=np.stack([band(*r)for r in prof])
 norm=unit(np.cross(np.gradient(g,axis=1),np.gradient(g,axis=0)))
 b.sheet('Paint',g,norm=norm)
 for s,k in [(-1.,0),(1.,-1)]:
  rim=np.concatenate([g[:,k],g[:1,k]])
  b.sheet('Paint',np.stack([rim,rim*.0001+rim.mean(0)*.9999]),[0,0,s])
  b.tube('Shadow',np.vstack([g[1:13,19 if s<0 else -20],p.sample(s*579.,803.)]),1.8,6)
 b.tube('Shadow',g[11],1.6,6)
 p.field.seam('Shadow',[(-578.,804.),(-578.,798.),(0.,798.),(578.,798.),(578.,804.)],2.,1.,12.,6)
 rear=Field(b,lambda z,y,d:P(4646.+.147*(y-876.)-14.*(z/799.)**2+d,y,z),[1.,.076,0.])
 rear.art('crest',0.,867.5,172.,51.,1.9,29)
 p.field.art('mark',312.,813.,199.,21.,1.04,27)
def rear_apron(b,p):
 # The lower panel is black, with two open round exit channels.
 # Facet the panel around each tube, leaving both pipe mouths clear.
 import shapely
 rim=cv([(-675.,513.),(-638.,335.),(-598.,320.),(598.,320.),(638.,335.),(675.,513.)],24.)
 p.pocket(rim,167.,1,'Gloss','Well',.862,[1,0,0],'exhaust panel')
 def apron(z,h,d=0.):
  return P(4607.-.000084*z*z+.221*(h-411.)+d,h,z)
 field=Field(b,apron,[1.,0,0])
 exits=[squircle(s*512.,409.,122.,122.,55)for s in (-1.,1.)]
 zone=shapely.Polygon(rim,exits)
 cells=shapely.box(np.arange(-680.,680.,24.)[:,None],np.arange(300.,520.,25.)[None,:],
     np.arange(-680.,680.,24.)[:,None]+24.,np.arange(300.,520.,25.)[None,:]+25.)
 regions=shapely.get_parts(shapely.intersection(zone,cells).ravel())
 tri=shapely.get_parts(shapely.constrained_delaunay_triangles(regions))
 vs=shapely.get_coordinates(tri).reshape(-1,4,2)[:,:3]
 coords,inv=np.unique(vs.reshape(-1,2),axis=0,return_inverse=True)
 ix=inv.reshape(-1,3)
 v=apron(*coords.T)
 n=unit(P(1.,-.221,.000228*coords[:,0]))
 reverse=(dot(np.cross(v[ix[:,1]]-v[ix[:,0]],v[ix[:,2]]-v[ix[:,0]]),n[ix[:,0]])<0)
 ix[reverse]=ix[reverse,::-1]
 b.add('Gloss',v,n,ix)
 start=field.pts(rim);end=p.sample(*rim.T)
 b.sheet('Gloss',np.stack([start,end]),[1.,0,0.],loop=[1])
 field.seam('Rubber',rim,4.1,.45,11.)
 for sign,ring in zip([-1.,1.],exits):
  field.seam('Rubber',ring,7.4,3.,7.)
  a=field.pts(ring)
  b.sheet('Well',np.stack([a,a-P(98.,0,0)]),a.mean(0)-a,loop=[1])
  # The tip points back through the apron. Place the particle and
  # sound source on the lip of the pipe rather than under the car.
  q=P(4623.,407.,sign*512.)
  d=unit(P(1.,-.026,.013*sign))
  b.lathe('Steel',q,d,[(-241,35),(-119,41),(-72,43),(-18,43)],34)
  b.lathe('Bright',q,d,[(-35,43),(-29,44.5),(2,44.5),(6,43.2),(7,40.8),(6,40.),(-4,40.),(-19,40.)],42)
  b.lathe('Shadow',q,d,[(5.4,40.),(-31.,38.),(-165.,29.),(-189.,.1)],36,inside=True)
  b.rig['jets'].append([*((q+7.3*d-b.origins['Shell'])[[2,1,0]]*.001),d[2],d[1],d[0],.041])
  # Reflector, number-plate light and its chrome housing.
  f=Field(b,lambda z,h,t:apron(sign*z,h,t),[1.,0.,0.])
  f.plaque('Shadow',rect(387.,410.,119.,84.,9.),7.,1.,4.,'Gloss')
  chamber(b,f,'Reflector',387.,410.,111.,75.,9.,8.,12)
  box=apron(sign*285.,410.,12.)
  b.box('Bright',box,[37.,53.,27.],6.,cuts=3)
  b.box('Plate lamp',box+P(1.,0.,-sign*11.),[27.,44.,11.],4.)
 tag=Field(b,lambda z,y,d:P(4607.+d+.077*(y-407.),y,z),[1.,-.07,0.])
 tag.plaque('Gloss',rect(0.,409.,523.,118.,6.),4.,.3,2.2,'Gloss')
 tag.art('back',0,409.,515.,107.,6.4,20)
 for sg in [-1.,1.]:
  b.rod('Steel',P(4565.,406.,sg*225.),P(4613.,406.,sg*225.),4.4,11)
 # An almost horizontal bright blade curling round the painted corner.
 span=np.linspace(-1057.,1057.,157)
 end=soften((abs(span)-1000.)/61.)
 over=58.+19.*soften((abs(span)-502.)/276.)-65.*soften((abs(span)-766.)/249.)
 def edge(w,h):
  return p.offset(span,543.5+h*.893*(1.-end),w*over*(1.-end))
 rows=[(-.25,9),(.03,17),(.62,19),(.9,14),(.99,9),(1,4),(.91,-9),(.78,-13),(.41,-17),(.02,-17),(-.24,-9),(-.25,9)]
 g=np.stack([edge(*pt)for pt in rows])
 b.sheet('Bright',g,g-g.mean(0),loop=[0])
 b.tube('Steel',edge(.93,-9.),1.,6)
 # Overriders were fitted to the early production car. The prototype
 # has continuous chrome on this same line.
 for sg in [-1.,1.]:
  q=p.offset(sg*646.,541.,54.)
  b.box('Bright',q-P(27.,24.,0.),[91.,149.,65.],16.,cuts=6)
  b.box('Rubber',q+P(16.,-37.,0.),[14.,115.,44.],5.,cuts=4)
def tail(b):
 p=b.press[1]
 rear_lamps(b,p)
 bolt_lip(b,p)
 rear_apron(b,p)
def hoodline(b,p,x,z,rise=0.):
 # Invert the wrap at the front of the bonnet so the joint crosses
 # the transverse patch boundary without a discontinuity.
 x,z=np.broadcast_arrays(x,z)
 main=b.top(x,z/b.half(x),rise)
 n=x<p.join
 if not n.any():return main
 s=z[n].copy().astype(float)
 h=clamp(915.+(x[n]-244.)*.72,776.,1039.)
 for _ in range(8):
  r=p.sample(s,h)
  u,v=p.gradients(s,h)
  dx=x[n]-r[:,0];dz=z[n]-r[:,2]
  det=v[:,0]*u[:,2]-u[:,0]*v[:,2]
  h=clamp(h+(u[:,2]*dx-u[:,0]*dz)/det,758.,p.hi)
  s+=(v[:,0]*dz-v[:,2]*dx)/det
 main[n]=p.sample(s,h)+[0,rise,0]
 return main
def bonnet(b,p):
 # Badge on the forward slope above the grille.
 u,v=uvgrid(24,12)
 art=p.offset((.5-u)*187.,789.+(v-.5)*54.,1.64)
 b.art('crest',art,[-.36,1.,0])
 side=[[0.,287.],[201.,286.],[572.,293.],[614.,300.],[637.,316.],[648.,352.],
       [662.,549.],[699.,1020.],[718.,1344.],[718.,1508.],
       [704.,1537.],[670.,1546.],[389.,1560.],[0.,1567.]]
 line=refine(smooth_loop(side+[[-z,x] for z,x in side[-2:0:-1]],6,True),10.)
 seam=hoodline(b,p,line[:,1],line[:,0],.82)
 b.tube('Shadow',seam,1.52,6,True,[0,1,0])
 # Closed scoop. A high, almost flat roof at the opening with a steep
 # radius at each side. Roll the edges of the cap into the bonnet.
 s=np.sin(np.linspace(-pi*.5,pi*.5,77 if b.detail>1 else 53))
 t=np.linspace(0.,1.,51 if b.detail>1 else 33)[:,None]
 z=s*(278.-19.*t)
 x=391.+42.*s**14+1045.*t
 floor=hoodline(b,p,x,z,.75)
 w=clamp(1.-s**14)**.63
 h=(71.-3.*s**2)*w*(1-t)**1.69*(1.+.88*t)
 hump=floor+P(14.*clamp(h/62.),h,0.)
 b.sheet('Paint',hump,[0,1,0])
 d=np.linspace(0.,1.,23)[:,None,None]
 face=lerp(floor[0],hump[0],d)+P(-6.2*np.sin(d[:,:,0]*pi)*w,0.,0.)
 b.sheet('Paint',face,[-1,.28,0])
 b.tube('Shadow',face[-1],1.28,6)
 b.tube('Paint',face[-1]+P(1.6,1.,0),1.37,6)
 b.tube('Paint',floor[0],1.16,6)
def panels(b):
 p=b.press[0]
 for sg in [-1.,1.]:bucket(b,p,sg)
 open_blank(b,p)
 air_dam(b,p)
 bumper(b,p)
 bonnet(b,p)
 tail(b)
def build(path,detail=2):
 from body import Body
 from finish import dress
 from glb import export
 b=Body(11,detail,revision=6)
 setup(b)
 b.panels();b.cabin();dress(b)
 export(b,path)
if __name__=='__main__':
 import sys
 build(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 2)
