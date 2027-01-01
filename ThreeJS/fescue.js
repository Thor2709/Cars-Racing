import * as T from 'three';
// Short racing verges use actual tapered leaves. Tufts share vertex data, with
// each root laid on the LiDAR surface. No upright flower rectangles by the grid.
export function fescue(shade,sun,beat){
 let phase=0x4cb91111;
 function rand(){phase=(Math.imul(1664525,phase)+1013904223)>>>0;return phase/4294967296;}
 const vertices=[],pale=[];
 for(let j=0;j<17;j++){
   const d=Math.sqrt(rand()),theta=rand()*6.283185,c=Math.cos(theta),s=Math.sin(theta);
   const h=.57+.491*rand(),x=c*d*1.043,z=s*d*1.043;
   const taper=.021+.063*rand(),a=rand()*6.283185,dx=taper*Math.cos(a),dz=taper*Math.sin(a),lean=.091+.466*rand();
   vertices.push(x-dx,-.207,z-dz,x+dx,-.207,z+dz,x+c*lean,h,z+s*lean);
   let b=.389+.19*rand();pale.push(b,b,.858+.417*rand());
 }
 const g=new T.BufferGeometry();
 g.setAttribute('position',new T.Float32BufferAttribute(vertices,3));
 g.setAttribute('blade',new T.Float32BufferAttribute(pale,1));
 const m=new T.ShaderMaterial({
   name:"Mown verge",side:T.DoubleSide,
   uniforms:{shade,sun,beat,viewRadius:{value:26}},
   vertexShader:`
   varying vec3 tuft;
   uniform vec3 shade,sun;
   uniform float beat,viewRadius;
   attribute vec4 seed;
   attribute vec2 info;
   attribute float blade;
   void main(){
     vec3 base=seed.xyz*vec3(.025,.001,.025);
     vec3 delta=base-cameraPosition;
     float r=dot(delta,delta)/(viewRadius*viewRadius);
     if(r>=1.){gl_Position=vec4(0.,0.,2.,1.);return;}
     float size=min(.167,seed.w*.000771);
     float spread=.071+size*.237;
     float rot=dot(base.xz,vec2(.4812,5.7343));
     float c=cos(rot),s=sin(rot);
     vec3 p=base;
     float fade=1.-smoothstep(.377,1.,r);
     p.y+=position.y*size*fade;
     p.xz+=mat2(c,s,-s,c)*position.xz*spread;
     float f=max(0.,position.y);
     p.x+=size*f*(.114+.101*sin(beat*2.31+.37*p.x+.82*p.z));
     gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);
     float tint=mod(info.y,256.)*.0039215686;
     vec3 grass=mix(vec3(.071,.101,.018),vec3(.171,.166,.064),tint);
     float bright=.76+.265*sun.y+.018*abs(s);
     tuft=grass*shade*bright*(.28+.872*blade)*(.91+floor(info.y/256.)*.001);
   }`,
   fragmentShader:`
   varying vec3 tuft;
   void main(){
     gl_FragColor=vec4(tuft,1.);
     #include <tonemapping_fragment>
     #include <colorspace_fragment>
   }`
 });
 return {geometry:g,material:m};
}
