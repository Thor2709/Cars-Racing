"""Path-traced version of scrub.js for the circuit portraits."""
import bpy
import os

def spray(bs,graph,i):
 def new(key):
  return graph.nodes.new("ShaderNode"+key)
 def link(pin,v):
  if isinstance(v,(int,float,tuple)):pin.default_value=v
  else:graph.links.new(v,pin)
 def math(op,a,b):
  n=new('Math');n.operation=op
  link(n.inputs[0],a);link(n.inputs[1],b)
  return n.outputs[0]
 def add(a,b):return math('ADD',a,b)
 def mul(a,b):return math('MULTIPLY',a,b)
 def smooth(s,a,b):
  n=new('MapRange');n.interpolation_type="SMOOTHSTEP"
  for j,v in enumerate((s,a,b,0.,1.)):link(n.inputs[j],v)
  return n.outputs[0]
 # Imported GLTF mesh accessor coordinates are in Blender's system (Y forward, Z up).
 coord=new('TexCoord').outputs['Object']
 split=new('SeparateXYZ')
 link(split.inputs[0],coord)
 x,z,y=split.outputs;z=mul(z,-1.)
 def mix(a,b,p):
  n=new('MixRGB')
  for j,v in enumerate((p,a,b)):link(n.inputs[j],v)
  return n.outputs[0]
 atlas=bpy.data.images.load(os.path.abspath('../build/swarf.webp'), check_existing=True)
 atlas.colorspace_settings.name='Non-Color'
 def sample(a,b):
  combo=new("CombineXYZ")
  link(combo.inputs[0],a);link(combo.inputs[1],b)
  picture=new("TexImage");picture.image=atlas;picture.extension='REPEAT'
  link(picture.inputs[0],combo.outputs[0])
  return picture.outputs[0]
 seed=(i-4)*.19387
 side=smooth(x,-.74,.74)
 front=smooth(z,-1.25,-2.23)
 low=smooth(y,.97,.18)
 s=sample(add(mul(add(x,mul(.055,z)),1/2.56),.5+seed),mul(add(y,mul(-.45,z)),1/1.28))
 f=sample(add(mul(z,1/2.56),add(mul(.48,side),-seed)),mul(add(y,mul(-.044,z)),1/1.28))
 bands=new("SeparateColor")
 link(bands.inputs[0],mix(f,s,front))
 tire,chip,dust=bands.outputs[:3]
 weight=add(mul(low,.6),mul(.81,mul(front,front)))
 rubber=mul(tire,math('MINIMUM',mul(weight,1.45),.965))
 chips=mul(chip,mul(.664,add(.23,add(mul(front,1.072),mul(low,.19)))))
 powder=mul(low,add(.011,mul(dust,.087)))
 src=bs.inputs['Base Color'].links[0].from_socket
 out=mix(src,(.006,.006,.009,1.),rubber)
 out=mix(out,(.61,.491,.434,1.),chips)
 out=mix(out,(.234,.164,.091,1.),powder)
 link(bs.inputs['Base Color'],out)
 erode=math("MINIMUM",1.,add(add(rubber,powder),mul(chips,.82)))
 r=bs.inputs['Roughness']
 coat=bs.inputs['Coat Weight']
 saved=r.links[0].from_socket if r.is_linked else r.default_value
 link(r,add(mul(saved,add(1.,mul(-1.,erode))),mul(.8,erode)))
 link(coat,mul(coat.default_value,add(1.,mul(erode,-1.))))

