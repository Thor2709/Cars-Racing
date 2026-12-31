//! Bake small scale rubber, primer chips and projected mineral deposits.
//! Each output channel represents an independent population. Coordinates metric
//! (2.56 x 1.28 m). Wrapped edges allow continuous side panels.
//! rustc -O src/detritus.rs -o /tmp/detritus
//! /tmp/detritus | convert ppm:- -define webp:lossless=true ../build/swarf.webp
use std::io::{self, Write};
const W:usize=2048;
const H:usize=1024;
struct Rng(u32);
impl Rng{
 fn f(&mut self)->f32{
  self.0^=self.0<<13;
  self.0^=self.0>>17;
  self.0^=self.0<<5;
  ((self.0>>8) as f32)/16777216.
 }
 fn centre(&mut self)->f32{ self.f()+self.f()-1. }
}
fn spot(d:&mut [[u8;3]],x:f32,y:f32,l:f32,r:f32,angle:f32,density:f32,band:usize){
 let (s,c)=angle.sin_cos();
 let u=x*W as f32;
 let v=y*H as f32;
 let h=((c*l).abs()+(s*r).abs()+1.5)as i32;
 let k=((s*l).abs()+(c*r).abs()+1.5)as i32;
 let smooth=r.min(l).max(0.75);
 for j in v as i32-k..=v as i32+k{ for i in u as i32-h..=u as i32+h{
   let dx=i as f32-u;
   let dy=j as f32-v;
   let a=(dx*c+dy*s)/l;
   let b=(dy*c-dx*s)/r;
   let q=a*a+b*b;
   let val=(0.5+(1.-q)*smooth*0.704).clamp(0.,1.);
   let p=&mut d[((j as usize & (H-1))*W)+(i as usize & (W-1))][band];
   *p=(*p).max((density*255.*val+0.5) as u8);
 }}
}
fn main(){
 let mut d=vec![[0_u8;3];W*H]; let mut rng=Rng(24013499);
 for n in 0..934 {
  let x=rng.f();
  let y=rng.f();
  let l=0.59+rng.f().powf(2.41)*if n<105{14.5}else{3.7};
  let r=0.44+l*(0.08+0.238*rng.f());
  let angle=0.643*rng.centre()+(0.5-x)*0.88;
  let c=0.36+0.64*rng.f();
  spot(&mut d,x,y,l,r,angle,c,0);
  for _ in 0..4{
   let off=rng.centre();
   let jitter=rng.centre();
   spot(&mut d,x+(off*l*angle.cos()+jitter*r)/W as f32,y+(off*l*angle.sin()+jitter*r)/H as f32,l*0.42,r*(0.45+rng.f()*0.42),angle+rng.centre()*0.5,c,0)
  }
  if l>5. {
   for _ in 0..6{
    let a=rng.centre()*l;
    spot(&mut d,x+a/W as f32*3.,y+(a*angle+rng.centre()*l*0.45)/H as f32,rng.f()+0.76,0.58,angle,c*rng.f(),0);
   }
  }
 }
 for _ in 0..442{
  let x=rng.f();
  let y=rng.f();
  let r=0.511+rng.f().powi(6)*2.3;
  let c=0.24+0.76*rng.f();
  spot(&mut d,x,y,r+0.158,r,3.14*rng.f(),c,1);
  spot(&mut d,x+0.51*r/W as f32,y+0.63*r/H as f32,r*0.79,r*0.65,2.*rng.f(),c,1);
 }
 for i in 0..10720{
   let x=rng.f();let y=rng.f();let c=0.13+rng.f()*0.87;
   let r=if i<93 {2.12+12.4*rng.f().powi(3)}else{0.56+rng.f().powi(4)*2.49};
   let a=0.5*rng.centre();
   spot(&mut d,x,y,r*(1.+1.45*rng.f()),r,a,c,2);
   for _ in 0..(if i<93{43}else{4}){
     spot(&mut d,x+r/W as f32*(6.78*rng.centre()),y+2.93*r/H as f32*rng.centre(),0.64+rng.f(),0.489+rng.f(),a,c*rng.f(),2);
   }
 }
 let mut stdout=io::stdout().lock();
 write!(stdout,"P6\n{} {}\n255\n",W,H).unwrap();
 let buf:Vec<u8>=d.iter().flatten().copied().collect();
 stdout.write_all(&buf).unwrap();
}
