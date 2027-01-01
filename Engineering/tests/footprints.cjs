// Strict plan-view body envelopes in the coordinate frame used by coords.js.
// No collision-solver padding, manual exceptions or model selection shortcuts.
module.exports=({road,L})=>{
 const scale=road.length/L, mask=road.length-1;
 function body(state,d){
  const k=scale*state[0],floor=Math.floor(k),t=k-floor;
  const coord=(j,q)=>road[(floor+j)&mask][q]*(1-t)+road[(floor+j+1)&mask][q]*t;
  const dx=coord(1,0)-coord(-1,0),dz=coord(1,1)-coord(-1,1),norm=Math.hypot(dx,dz);
  const angle=Math.atan2(dz,dx)+state[4];
  return {x:coord(0,0)-state[1]*dz/norm,z:coord(0,1)+state[1]*dx/norm,x1:Math.cos(angle),z1:Math.sin(angle),l:d[0]*.5,w:d[1]*.5};
 }
 function gap(a,b){
  const dx=b.x-a.x,dz=b.z-a.z;
  const cos=Math.abs(a.x1*b.x1+a.z1*b.z1),sin=Math.abs(a.x1*b.z1-a.z1*b.x1);
  return Math.max(
   Math.abs(dx*a.x1+dz*a.z1)-a.l-b.l*cos-b.w*sin,
   Math.abs(dz*a.x1-dx*a.z1)-a.w-b.w*cos-b.l*sin,
   Math.abs(dx*b.x1+dz*b.z1)-b.l-a.l*cos-a.w*sin,
   Math.abs(dz*b.x1-dx*b.z1)-b.w-a.w*cos-a.l*sin);
 }
 return {body,gap};
};
