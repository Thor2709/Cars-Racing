// Track station is measured along the plan path. Lane is the horizontal offset from the fitted median.
import * as T from "three";
import data from "./circuit.json";
export const {road,L,turns,control,spatial,official}=data,N=road.length,V=T.Vector3,up=new V(0,1,0);
const clamp=T.MathUtils.clamp;
function surface(row,x){
  const u=clamp(x/row[5],-1,1);
  return row[2]+x*row[3]+u*u*(row[6]+u*(row[7]+u*row[8]))+(x-u*row[5])*u/row[5]*(2*row[6]+u*(3*row[7]+4*u*row[8]));
}
export function section(s){
  let q=s*N/L,j=Math.floor(q),a=road[j&(N-1)],b=road[(j+1)&(N-1)],t=q-j;
  return a.map((v,i)=>v+t*(b[i]-v));
}
let mapGround=null;
export function groundModel(w){mapGround=w;}
export function frame(s,lane=0){
  const ds=L/N,b=section(s),before=section(s-ds),after=section(s+ds);
  const pos=new V(b[0],b[2],b[1]);
  const right=new V(before[1]-after[1],0,after[0]-before[0]).normalize();
  // The same Rust function supplies the fine residual in the banking.
  const h=(x,row=b,offset=0)=>mapGround&&(Math.abs(x)>row[5]+.221||s+offset>=728&&s+offset<864)
    ?mapGround.level(s+offset,x):surface(row,x);
  pos.y=h(0);
  const bank=clamp((h(lane+.79)-h(lane-.79))/1.58,-.53,.53);
  const slope=(h(lane,after,ds)-h(lane,before,-ds))/(ds*2*Math.max(.3,1-b[4]*lane));
  const f=new V(right.z,slope,-right.x).normalize();
  const cross=new V(right.x,bank,right.z);
  const u=cross.clone().cross(f).normalize(),r=f.clone().cross(u).normalize();
  const at=(x=0,y=0,z=0)=>{
    const pt=pos.clone().addScaledVector(right,x);
    pt.y=h(x);
    return pt.addScaledVector(u,y).addScaledVector(f,z);
  };
  return {p:pos,r,u,f,bank,slope,at,right,k:b[4],half:b[5],row:b,
    quat:new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(r,u,f.clone().negate()))};
}
