// A pair of body-aligned rectangles resolves contact with the player.
// Momentum and restitution are evaluated in a shared road-tangent frame.
#[derive(Clone,Copy)]
struct Axis(f32,f32);
impl Axis{
 fn dot(self,b:Self)->f32{self.0*b.0+self.1*b.1}
 fn norm(self)->Self{Axis(-self.1,self.0)}
 fn add(self,b:Self,t:f32)->Self{Axis(self.0+b.0*t,self.1+b.1*t)}
 fn dir(a:f32)->Self{let (s,c)=a.sin_cos();Axis(c,s)}
}
fn vehicle_mass(id:usize)->f32{
    factory(id).map_or_else(||[1260.,1450.,1210.,1520.,1480.,1340.,1650.,1500.][id],|c|c.mass)
}
fn contact_pair(a:&mut State,b:&mut State,ia:usize,ib:usize,gap:f32,bend:f32){
    let s=Axis(gap,b.lane-a.lane);
    if s.dot(s)>39. {return}
    let ra=DIMS[ia];let rb=DIMS[ib];
    let p=Axis::dir(a.heading-0.5*bend*gap);
    let q=Axis::dir(b.heading+0.5*bend*gap);
    let mut direction=p;let mut overlap=90.;
    // Separating axes of both shells. Deflate the rectangular footprint
    // slightly to account for the rounded front and rear corners.
    for d in [p,p.norm(),q,q.norm()]{
        let left=ra[7]*p.dot(d).abs()+ra[8]*p.norm().dot(d).abs();
        let right=rb[7]*q.dot(d).abs()+rb[8]*q.norm().dot(d).abs();
        let u=s.dot(d);
        let depth=0.479*(left+right)-u.abs();
        if depth<0.{return}
        if depth<overlap{
            overlap=depth;
            direction=if u<0.{Axis(-d.0,-d.1)}else{d};
        }
    }
    let ma=vehicle_mass(ia);let mb=vehicle_mass(ib);
    let wa=mb/(ma+mb);let wb=1.-wa;
    let kick=overlap+0.002;
    a.s-=direction.0*kick*wa;a.lane-=direction.1*kick*wa;
    b.s+=direction.0*kick*wb;b.lane+=direction.1*kick*wb;
    let vel=|c:&State,x:Axis|Axis(0.,0.).add(x,c.v).add(x.norm(),c.side);
    let av=vel(a,p);let bv=vel(b,q);
    let relative=av.add(bv,-1.);
    let approach=relative.dot(direction);
    if approach>0.{
        let slip=clamp(relative.dot(direction.norm()),0.23*approach);
        let impulse=Axis(0.,0.).add(direction,1.16*approach).add(direction.norm(),slip);
        let gain=clamp(0.13*(s.0*impulse.1-s.1*impulse.0),1.8);
        a.v-=wa*p.dot(impulse);a.side-=wa*p.norm().dot(impulse);
        b.v+=wb*q.dot(impulse);b.side+=wb*q.norm().dot(impulse);
        a.yaw-=wa*gain;a.yaw=clamp(a.yaw,3.);
        b.yaw-=wb*gain;b.yaw=clamp(b.yaw,3.);
    }
}
#[cfg(test)]mod impact_test{
    use super::*;
    #[test]fn unequal_masses_conserve_linear_momentum(){
       let mut a=State{v:30.,..Default::default()};let mut b=State{v:10.,s:3.5,..Default::default()};
       let m=vehicle_mass(8);let n=vehicle_mass(14);
       let p=m*a.v+n*b.v;
       contact_pair(&mut a,&mut b,8,14,3.5,0.);
       assert!(a.v<30. && b.v>10. && b.v>a.v && b.s-a.s>4.35);
       assert!((m*a.v+n*b.v-p).abs()<0.1);
    }
}
