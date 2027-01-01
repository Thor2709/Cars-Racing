// Survey coordinates in the race engine are east, south. The wind is
// the velocity of the air over ground, so a westerly has positive east.
// The synthetic coastal field is repeatable and evaluated at each car.
// Wind speeds here are effective near-car values, not 10 m weather data.
include!("profile.rs");
#[derive(Default,Clone,Copy)]
struct Breeze{
    east:f32,south:f32,field:u32,
}
static mut BREEZE:Breeze=Breeze{east:0.,south:0.,field:0};
static mut GUST:[[f32;12];8]=[[0.;12];8];
static mut WAKE:[Passage;8]=[Passage{ready:false,behind:0.};8];
#[no_mangle]pub unsafe extern "C" fn wind_data()->*const f32{GUST.as_ptr().cast()}
#[no_mangle]pub extern "C" fn wind_stride()->usize{12}
#[no_mangle]pub unsafe extern "C" fn wind_mode(n:u32){
    BREEZE=match n{
      1=>Breeze{east:5.,south:0.,field:1},
      2=>Breeze{east:5.2,south:-3.9,field:2},
      3=>Breeze{east:-5.,south:0.,field:3},
      _=>Breeze::default()
    };
}
// Uniform flow for a gust rig. The external driver supplies a new value at
// each 120 Hz sample. Keep the rear pressure history over these updates.
#[no_mangle]pub unsafe extern "C" fn wind_vector(east:f32,south:f32){
    if east.is_finite()&&south.is_finite(){
        BREEZE=Breeze{east:clamp(east,26.),south:clamp(south,26.),field:4};
    }
}
impl Breeze{
    fn sample(self,x:f32,z:f32,time:f32)->[f32;2]{
        if self.field!=2{return [self.east,self.south];}
        // Advect a superposition of long and short waves. Spacing depends
        // on position, not progress on a lap. Nearby cars share a gust.
        let x=x-self.east*time;
        let z=z-self.south*time;
        let a=x*0.8-z*0.6;
        let b=x*0.6+z*0.8;
        let drift=1.7*(a*0.0291+b*0.0082).sin()
           +1.08*(b*0.0781-a*0.0412).cos()+0.68*(a*0.207+b*0.028).sin();
        let shear=1.07*(b*0.038+a*0.025).sin()+0.71*(b*0.218-a*0.082).cos();
        [self.east+0.8*drift+0.6*shear,self.south-0.6*drift+0.8*shear]
    }
    unsafe fn local(self,c:&State,r:&Section)->[f32;2]{
        if self.field==0{return [0.,0.]}
        let d=LEN/N as f32;
        let a=road_at(c.s-d);let b=road_at(c.s+d);
        let dx=b[0]-a[0];let dz=b[1]-a[1];
        let inv=1./dx.hypot(dz).max(0.001);
        let u=dx*inv;let v=dz*inv;
        let [e,s]=self.sample(r[0]-c.lane*v,r[1]+c.lane*u,CLOCK);
        let (sn,cs)=c.heading.sin_cos();
        let ca=cs*u-sn*v;let sa=sn*u+cs*v;
        [ca*e+sa*s,ca*s-sa*e]
    }
}
// Lag of the crosswind component at the leeward end. A first-order
// filter has a DC group delay of about one wheelbase/road speed. This
// is a surrogate for gust passage and wake reattachment, not CFD.
#[derive(Default,Copy,Clone)]
struct Passage{ready:bool,behind:f32}
impl Passage{
    fn rear(&mut self,y:f32,speed:f32,wb:f32)->f32{
        if !self.ready{self.behind=y;self.ready=true;}
        let ds=DT*speed.abs().max(5.);
        self.behind+=(y-self.behind)*ds/(ds+wb);
        self.behind
    }
}
fn projected(p:&[f32;12],beta:f32)->f32{
    let theta=beta.abs().min(std::f32::consts::FRAC_PI_2).to_degrees();
    let (offset,angle,step)=if theta<30.{(0,theta,10.)}else{(3,theta-30.,15.)};
    let pos=angle/step;
    let j=(pos as usize).min(6-offset);
    p[offset+j]+(p[offset+j+1]-p[offset+j])*(pos-j as f32)
}
fn side_law(sine:f32,p:&[f32;12])->(f32,f32){
    // Small-yaw slope approximates the steady trace in the generic
    // oscillating-body experiment. Above 30 degrees blend to a plate
    // normal to the flow. The pressure centre is NOT a mesh centroid.
    let y=sine.abs().min(1.);
    let broad=edge_fade((y-0.50)/0.50);
    let force=sine*((2.010+0.148*y*y)*p[0]*(1.-broad)+0.92*p[7]*broad);
    let centre=(0.181-0.134*y*y)*(1.-broad);
    (force,centre)
}
#[cfg(test)]
mod wind_study{
    use super::*;
    fn aero(id:usize,forward:f32,side:f32,yaw:f32,wind:[f32;2])->([f32;4],[f32;8],[f32;12]){
        Aero::default().loads(id,&State{v:forward,side,yaw,..Default::default()},
            0.,BASE_AIR,wind,&mut Passage::default())
    }
    #[test]fn moving_air_and_mirror_symmetry(){
        for id in 0..FLEET{
            for v in [-12.,0.,33.,77.]{
                let (b,c,d)=aero(id,v,0.,0.,[v,0.]);
                assert_eq!(b[1],0.);assert_eq!(b[2],0.);assert_eq!(b[3],0.);
                assert_eq!(c[0],0.);assert_eq!(c[1],0.);assert_eq!(d[6],0.);
                for wind in [0.,1.,5.,16.,26.]{
                    let (a,f,g)=aero(id,v,-1.25,0.23,[-5.,wind]);
                    let (aa,ff,gg)=aero(id,v,1.25,-0.23,[-5.,-wind]);
                    assert_eq!(a,aa);assert_eq!(f[0],-ff[0]);assert_eq!(f[1],-ff[1]);
                    assert_eq!(g[6],-gg[6]);
                    assert!((f[0]-(g[8]+g[9])).abs()<0.1);
                    let x=-g[5]*g[3]+f[0]*g[4]+0.23*f[1];
                    assert!(x<=0.002,"relative power {} W",x);
                }
            }
            let a=aero(id,33.,0.,0.,[0.,0.]);
            let b=aero(id,28.,0.,0.,[-5.,0.]);
            assert_eq!(a.0,b.0);
            assert!(aero(id,2.,0.,0.,[5.,0.]).2[5]<0.);
            assert!(aero(id,50.,0.,0.12,[0.,0.]).1[1]<0.);
            let g=aero(id,40.,0.,0.,[0.,5.]);
            assert!(g.1[0]>0.&&g.2[6]<0.);
        }
    }
    #[test]fn silhouette_and_steady_force(){
        for p in PROFILE{
            for (j,b) in [0f32,10.,20.,30.,45.,60.,75.,90.].iter().enumerate(){
                let a=projected(&p,b.to_radians());assert!((p[j]-a).abs()<0.00001);
                assert!(a>1.5&&a<9.);
            }
            assert!(p[10]>0.45&&p[10]<3.);
            for (n,&deg) in [10f32,20.,30.].iter().enumerate(){
                let (area,lever)=side_law(deg.to_radians().sin(),&p);
                let cy=area/p[0];
                assert!((cy-[0.35,0.70,1.05][n]).abs()<0.055);
                assert!((cy*lever-[0.062,0.12,0.15][n]).abs()<0.016);
            }
        }
    }
    #[test]fn smooth_wind_and_timing(){
        let mut a=Passage::default();
        assert_eq!(a.rear(0.,32.,2.5),0.);
        assert!(a.rear(5.,32.,2.5)<1.);
        for _ in 0..150{a.rear(5.,32.,2.5);}
        assert!((a.behind-5.).abs()<0.0002);
        let b=Breeze{east:5.2,south:-3.9,field:2};
        let here=b.sample(12.,-7.,0.);let there=b.sample(17.2,-10.9,1.);
        assert!((here[0]-there[0]).abs()+(here[1]-there[1]).abs()<0.0001);
    }
}
