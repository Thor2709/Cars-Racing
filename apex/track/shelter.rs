//! Circuit-scale light maps for the ground beyond the dynamic shadow cascades.
//! Each input vertex is in east, elevation, south order. No rendering API required.
use std::fs;
const N:usize=3200;
const CELLS:usize=N*N;
fn read(path:&str)->Vec<f32>{
 let buf=fs::read(path).unwrap();
 assert_eq!(buf.len()%4,0);
 buf.chunks_exact(4).map(|x|f32::from_le_bytes([x[0],x[1],x[2],x[3]])).collect()
}
fn write(path:&str,x:&[f32]){
 let mut v=Vec::<u8>::with_capacity(x.len()*4);
 for a in x{v.extend(a.to_le_bytes());}
 fs::write(path,v).unwrap();
}
#[inline]fn pixel(v:f32)->usize{v.clamp(0.,(N-1) as f32) as usize}
fn skyline(top:&mut [f32],xyz:&[f32]){
 for abc in xyz.chunks_exact(9){
   let x=[abc[0]*2.-0.5,abc[3]*2.-0.5,abc[6]*2.-0.5];
   let z=[abc[2]*2.-0.5,abc[5]*2.-0.5,abc[8]*2.-0.5];
   let y=[abc[1],abc[4],abc[7]];
   let dx1=x[1]-x[0];let dz1=z[1]-z[0];let dx2=x[2]-x[0];let dz2=z[2]-z[0];
   let det=dx1*dz2-dx2*dz1;
   if det.abs()<0.0002{continue}
   let min_x=pixel(x[0].min(x[1]).min(x[2]).ceil());
   let min_z=pixel(z[0].min(z[1]).min(z[2]).ceil());
   let max_x=pixel(x[0].max(x[1]).max(x[2]));
   let max_z=pixel(z[0].max(z[1]).max(z[2]));
   for r in min_z..=max_z{
     let a=r as f32-z[0];
     for c in min_x..=max_x{
       let u=c as f32-x[0];
       let b=(u*dz2-a*dx2)/det;
       let d=(a*dx1-u*dz1)/det;
       if b>=-0.00001&&d>=-0.00001&&b+d<=1.00001{
          let h=y[0]+b*(y[1]-y[0])+d*(y[2]-y[0]);
          let i=r*N+c;
          top[i]=top[i].max(h);
       }
     }
   }
 }
}
fn sweep(top:&[f32],ground:&[f32],sun:[f32;3],dst:&str){
 assert!(sun[0].abs()>sun[2].abs()&&sun[1]>0.);
 let step=sun[1]*0.5/sun[0].abs();
 let mut soft=vec![0f32;CELLS];
 // Walk along the dominant axis. The upper envelope loses slope times distance
 // at each cell. Several parallel walks integrate one subpixel of penumbra.
 for h in 0..4{
   let slope=(sun[2]+0.002*(h as f32-1.5))/sun[0];
   let mut mask=vec![-80f32;N*3+4];
   for j in 0..N{
     let x=if sun[0]>0.{N-1-j}else{j};
     let d=((x as f32-N as f32*0.5)*slope+(h as f32+0.5)*0.25).floor() as i32;
     for z in 0..N{
       let index=z*N+x;
       let k=(z as i32 + N as i32 - d) as usize;
       let e=(mask[k]-step).max(top[index]);mask[k]=e;
       let depth=e-ground[index];
       let visible=((depth-0.113)*2.145).clamp(0.,1.);
       soft[index]+=visible*0.25;
     }
   }
 }
 write(dst,&soft);
}
fn main(){
 let mut top=read("cache/walls.f32");let ground=read("cache/yard.f32");
 assert_eq!(top.len(),CELLS);assert_eq!(ground.len(),CELLS);
 let geo=read("cache/buildings.f32");
 skyline(&mut top,&geo);
 write("cache/skyline.f32",&top);
 println!("Footprints {} sqm",top.iter().zip(&ground).filter(|(a,b)|**a>**b+1.).count()/4);
 let rays=read("cache/angles.f32");
 for (i,x) in rays.chunks_exact(3).enumerate(){
   sweep(&top,&ground,[x[0],x[1],x[2]],&format!("cache/cast{}.f32",i));
 }
}

