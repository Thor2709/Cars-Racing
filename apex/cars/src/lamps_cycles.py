"""Lighting cues derived from named fixtures in the exported rig."""
import bpy,os,json
from math import *
from mathutils import Vector
def from_local(v):
 return Vector((v[0],-v[2],v[1]))
def point(name,p,color,power,size):
 d=bpy.data.lights.new(name,'POINT');d.energy=power;d.color=color;d.shadow_soft_size=size
 o=bpy.data.objects.new(name,d)
 bpy.context.scene.collection.objects.link(o)
 o.location=p
 return o
def torch(i,j,p,direction,r,length):
 # A thin emission volume. Three nested tapered mixing zones scatter light into
 # the sill and can be viewed from the intake, rear or in the paint reflection.
 a=direction.normalized()
 u=a.cross(Vector((0,0,1))).normalized()
 v=a.cross(u)
 for tier,factor in enumerate([.52,1.,1.31]):
  sides=12
  path=[]
  for step in range(15):
   t=step/14.
   spread=(.23+t*.94)*pow(1.-t+.008,.67)*2.14
   for k in range(sides):
    q=2*pi*k/sides
    w=.18*sin(5*q+12*t+j)+.137*cos(2*q+6*t-.74*j)
    rad=spread*factor*r*(1.+w)
    b=(.57+.236*tier)*length*t
    delta=(.016*length*t**1.78)*(sin(t*13+j*.701)*u+cos(t*16.7+j*.16)*v)
    path.append(p+a*(b*(1.+w*.21))+rad*(u*cos(q)+v*sin(q))+delta)
  f=[(l*sides+k,l*sides+(k+1)%sides,(l+1)*sides+(k+1)%sides,(l+1)*sides+k)for l in range(14) for k in range(sides)]
  f+=[tuple(reversed(range(sides))),tuple(range(14*sides,15*sides))]
  M=bpy.data.meshes.new('Ignition');M.from_pydata(path,[],f)
  O=bpy.data.objects.new('Ignition',M)
  bpy.context.scene.collection.objects.link(O)
  z=bpy.data.materials.new('Emission');z.use_nodes=True
  M.materials.append(z)
  nt=z.node_tree;nt.nodes.clear()
  out=nt.nodes.new("ShaderNodeOutputMaterial")
  fx=nt.nodes.new("ShaderNodeVolumePrincipled")
  fx.inputs["Density"].default_value=.17
  fx.inputs["Emission Color"].default_value=[(1.,.905,.572,1.),(1.,.264,.025,1.),(1.,.092,.003,1.)][tier]
  fx.inputs["Emission Strength"].default_value=[724.,182.,57.7][tier]
  nt.links.new(fx.outputs[0],out.inputs["Volume"])
def accents(i,mode,source):
 if i>3:return
 night=mode=='film'
 with open(source,'rb') as f:
  f.seek(12);n=int.from_bytes(f.read(4),'little')
  f.seek(20);meta=json.loads(f.read(n))
 shell=bpy.data.objects.get('Shell')
 bpy.context.view_layer.update()
 def location(p):return shell.matrix_world@from_local(p)
 R=meta["nodes"][0]["extras"]["rig"]
 if night:
  for x,y,z,h,r,g in R["neon"]:
   tint=tuple((int(h[k:k+2],16)/255.)**2.2 for k in range(0,6,2))
   if abs(z)<1.23:x+=copysign(.065,x)
   else:z+=copysign(.062,z)
   if y>1.78:y+=.025
   point("LED",location([x,y,z]),tint,3.36*g,r*.75)
  if i!=3:
   for n in meta["nodes"][1:5]:
    x,y,z=n["translation"]
    color=[(.66,.012,.979),(.014,.596,1.),(.04,1.,.278)][i]
    point("Hub",from_local([x+copysign(.245,x),y,z]),color,[4.1,5.7,2.8][i],.172)
  else:
   for s in (-1,1):
    point("Glow",location([s*1.12,.385,-.106]),(1.,.296,.026),61.,.376)
  if i==0:
   for s in (-1,1):point("Bottles",location([.44*s,1.139,1.132]),(.625,.014,1.),15.,.322)
  if i==2:
   for s in (-1,1):
    point('Green cap',location([s*.479,1.525,1.324]),(.014,.942,.521),4.62,.135)
    point('Riser',location([s*.566,2.503,1.2]),(.128,.957,.483),5.96,.211)
  if i==1:
   for s in (-1,1):point("Wing",location([s*.957,1.991,1.347]),(.016,.653,1.),1.137,.14)
  for k,L in enumerate(R['lamps']):
   v=from_local(L[3:6])
   point("Lens",location(L)+.063*v,(.989,.061,.748) if i==0 else (.527,.68,1.) if i<3 else (1.,.721,.295),1.25 if i==0 else 1.84,.083)
 if i==3:
  for j,jet in enumerate(R['jets']):
   x,y,z,nx,ny,nz,r,l,q=jet
   p=location(jet)
   D=from_local([nx,ny,nz+.087])
   torch(i,j,p,D,r,(.323 if night else .259)*(.972+.109*sin(j*12.4)))
def diffusion(sc):
 # Short photographic diffusion from the lamp emitters.
 sc.use_nodes=True
 nt=sc.node_tree;nt.nodes.clear()
 src=nt.nodes.new('CompositorNodeRLayers')
 end=nt.nodes.new('CompositorNodeComposite')
 glare=nt.nodes.new('CompositorNodeGlare')
 glare.glare_type='FOG_GLOW'
 glare.quality='HIGH'
 nt.links.new(src.outputs['Image'],glare.inputs['Image'])
 if 'Threshold' in glare.inputs:
  glare.inputs["Threshold"].default_value=2.87
  if 'Size' in glare.inputs:glare.inputs['Size'].default_value=.375
  if 'Strength' in glare.inputs:glare.inputs["Strength"].default_value=.562
 else:
  glare.threshold=2.87;glare.size=7;glare.mix=-.469
 nt.links.new(glare.outputs['Image'],end.inputs['Image'])

