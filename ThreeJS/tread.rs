// A reduced force model for real-time combined driving. It retains a
// two-axis transient strain, dimensionless friction envelope, variable
// load response, camber thrust, aligning trail and separate sliding work.
// Equations, units, source ranges and estimates are in docs/Dynamics07.md.
fn reference_length(fz:f32,speed:f32)->f32{
    // Alcázar Vargas et al., Sensors 2022, Eq 6 / table 2.
    // Fit only over their rig window. Outside it, do not extrapolate the
    // quadratic into zero or negative lengths.
    let n=fz.clamp(2000.,6000.);
    -0.14 + 0.021*speed.abs().clamp(30./3.6,70./3.6)+n*(0.00019-0.000000016*n)
}
fn reference_corner_stiffness(fz:f32)->f32{
    // Equation 7, table 3. This is the reference 205/65 R15 only.
    52000.*(2.7*(0.00011*fz.clamp(0.,6000.)).atan()).sin()
}
#[derive(Clone, Copy,Default)]
struct TyreCurve {
    peak_x:f32,peak_y:f32,kx:f32,ky:f32,len_x:f32,len_y:f32,
    cx:f32,ex:f32,cy:f32,ey:f32,pressure:f32,foot:f32,
}
impl TyreCurve {
    fn new(fit:Fitment,cs:&CornerState,temp:f32,fz:f32,speed:f32,mu:f32,ratio:f32,loose:f32)->Self{
        let pressure=cs.kpa(fit);
        let p=pressure/(fit.cold_kpa+40.);
        let d=fit.width/0.205;
        let profile=0.13325/fit.sidewall;
        let reference=(3900.*d.powf(0.55)).max(2400.);
        let load=(fz/reference).clamp(0.15,3.2);
        let adhesion=(1.-(0.146-0.093*loose)*(load-1.)).clamp(0.723,1.168);
        let optimum=if fit.race{86.}else if fit.sport{78.}else{68.};
        // Smooth temperature curve. Compound dispersion and depth are
        // estimates; a measured temperature curve for one tyre is not universal.
        let delta=((0.84*temp+0.16*cs.core-optimum)/if fit.race{54.}else{60.}).clamp(-2.,2.);
        let temp_scale=(1.-0.174*delta.powi(2)/(1.+0.22*delta.powi(2))).max(0.57);
        let pressure_cost=(1.-0.43*(p-1.).powi(2)).max(0.81);
        let grit=(1.-0.183*cs.pickup*(1.-loose)).clamp(0.7,1.);
        let wear=if fit.race {1.-0.243*edge_fade((cs.wear-0.37)/0.63)}
            else{1.-0.055*edge_fade((cs.wear-0.51)/0.49)};
        let n=fz.max(0.);
        let peak_y=mu*adhesion*temp_scale*pressure_cost*grit*wear*n;
        let peak_x=peak_y*ratio;
        let factor=fit.compound*d.powf(0.46)*profile.powf(0.48);
        // Distinct stiffness knees. The tall-sidewall limit is the
        // published 205/65 rig regression. The performance end is a
        // centered fit against a generic sedan 245/40. Reference sets
        // are fingerprints of behaviour, not measurements of these cars.
        let aspect=fit.sidewall/fit.width;
        let low=edge_fade((0.655-aspect)/0.272);
        let section=fit.width/0.245;
        let knee=3929.*section.powf(0.71);
        let df=(n/knee-1.).clamp(-0.98,1.47);
        let flex=reference_corner_stiffness(n/d.powf(0.52))*d.powf(0.48);
        let stiff=21.45*knee*(2.*(n/(1.99*knee)).atan()).sin();
        let ky=(flex+(stiff-flex)*low)*fit.compound*(p.powf(0.12))*(1.-0.46*loose)*(1.-0.21*cs.wear);
        let longitudinal=0.23*df;
        let kx=n*(20.2+2.05*low)*(1.+longitudinal+0.021*df*df)*
            fit.compound.sqrt()*(1.-0.52*loose)*p.powf(-0.105);
        let foot=(n/(pressure*1000.*fit.width*0.82)).clamp(0.019,0.265);
        let len_y=reference_length(n,speed)*(1.+0.35*loose)*(1./factor).clamp(0.61,1.18);
        let len_x=(0.121+foot*0.71+speed.abs().min(38.)*0.0015)*(1.+0.50*loose);
        Self{peak_x,peak_y,kx,ky,len_y,len_x,
            cx:1.605+0.029*low-0.284*loose,
            ex:(0.422+0.19*df+0.05*df*df).clamp(0.2,0.73)*(1.-0.65*loose),
            cy:1.36+if fit.sport{0.085}else{0.}-0.118*loose,
            ey:-0.044-0.012*df+0.104*loose,pressure,foot}
    }
    // Normalised pure slip. Longitudinal and lateral shapes are different.
    // For combined slip, both use r = hypot(x,y). Each gain is bounded by
    // 1/r. Summing the squared normalized forces therefore never exceeds 1.
    fn gain(r:f32,shape:f32,curvature:f32)->(f32,f32){
        if r<0.0005{return(1.,0.)}
        let b=r/shape;
        let u=b-curvature*(b-b.atan());
        let a=shape*u.atan();
        let (f,df)=a.sin_cos();
        let m=f/r;
        let d=df*(1.-curvature*b*b/(1.+b*b))/(1.+u*u);
        (m,(d-m)/r)
    }
    fn response(self,x:f32,y:f32)->(f32,f32,f32){
        let r=(x*x+y*y).sqrt();
        let (gx,d)=Self::gain(r,self.cx,self.ex);
        let gy=if y.abs()>0.000001{Self::gain(r,self.cy,self.ey).0}else{1.};
        (x*gx*self.peak_x,y*gy*self.peak_y,gx+d*x*x/r.max(0.00001))
    }
}
// phi(t) is a distance-domain first order relaxation. Integrating the
// relative velocity (rather than dividing by speed) remains finite as
// speed tends to zero, exposing a bristle displacement while parking.
fn transient(length:f32,travel:f32)->(f32,f32){
    let r=travel.max(0.24);
    let a=(-DT*r/length.max(0.03)).exp();
    (a,(1.-a)/r)
}
#[derive(Clone, Copy)]
struct Tread {
    curve:TyreCurve, old:f32, scale:f32, y:f32, speed:f32
}
impl Tread {
    fn evaluate(self,band:f32)->(f32,f32,f32) {
        let x=self.old+self.scale*(band-self.speed);
        self.curve.response(x,self.y)
    }
    // Balance wheel impulse against tyre reaction, respecting the
    // set-valued brake at zero rpm. Scalar solve is safeguarded by the
    // physical force bound. No slip state is clamped to the target peak.
    fn solve(self,free:f32,brake:f32,h:f32)->(f32,f32,f32) {
        let rhs=if brake>0.{
            let (at_stop,lat,_)=self.evaluate(0.);
            let z=free-h*at_stop;
            if z.abs()<=h*brake{return (0.,at_stop,lat);}
            free-(h*brake).copysign(z)
        }else{free};
        let max=h*self.curve.peak_x;
        let mut lo=rhs-max;let mut hi=rhs+max;
        let c=max*self.scale;
        let mut u=(rhs-c*(self.old/self.scale.max(1.0e-8)-self.speed))/(1.+c);
        u=u.clamp(lo,hi);
        for _ in 0..10{
            let (fx,fy,grad)=self.evaluate(u);
            let error=(u-rhs)+h*fx;
            if error.abs()<=0.000017{return(u,fx,fy);}
            if error>0.{hi=u;}else{lo=u;}
            let derivative=1.+c*grad;
            let trial=u-error/derivative.max(0.2);
            u=if trial>lo&&trial<hi{trial}else{(lo+hi)*0.5};
        }
        let(fx,fy,_)=self.evaluate(u);
        (u,fx,fy)
    }
}
impl CornerState{
    fn heat(&mut self,fit:Fitment,temp:&mut f32,power:f32,work_roll:f32,v:f32,
            cond:Conditions,surface:Footprint,load:f32) {
        let d=fit.width/0.24;
        let skin_cap=2680.*d;
        let core_cap=12400.*d;
        let ins=(self.core-*temp)*93.*d;
        let cool_air=(cond.air-*temp)*(4.8+v.min(100.)*0.34+17.*cond.moisture)*d;
        let ground=(cond.road-*temp)*(4.4+v.min(100.)*0.385)*(load/3700.).clamp(0.,1.6);
        let film=power*0.59;
        let rim=(self.rotor-self.core)*0.74+(cond.air-self.core)*(1.84+0.052*v);
        *temp=(*temp+DT*(ins+cool_air+ground+film+work_roll*0.057)/skin_cap).clamp(-20.,220.);
        self.core=(self.core+DT*(rim-ins+work_roll*0.254+power*0.033)/core_cap).clamp(-20.,160.);
        let abrasion=power*(1.+edge_fade((*temp-103.)/52.)+0.45*surface.gravel);
        self.tire_work=(self.tire_work+DT*abrasion).min(1.0e9);
        self.wear=(self.test_wear+self.tire_work/(if fit.race{38.0e6}else{107.0e6}*d)).clamp(0.,1.);
        let throw=surface.gravel*0.114+surface.grass*0.049;
        self.pickup=(self.pickup+DT*v*(throw*(1.-self.pickup)-(1.-surface.loose())*self.pickup*0.016)).clamp(0.,1.);
    }
}
impl Contact {
    #[allow(clippy::too_many_arguments)]
    fn coupled(&mut self,cs:&mut CornerState,log:&mut [f32;CORNER_SIZE],fit:Fitment,
        w:usize,vx:f32,vy:f32,spin:&mut f32,radius:f32,mu:f32,ratio:f32,drive:f32,
        brake:f32,hand:f32,capacity:f32,aids:u32,road:Footprint,
        fz:f32,steer:f32,gamma:f32,temp:&mut f32,atmos:Conditions,crr:f32)->(f32,f32,f32){
        let (sn,co)=steer.sin_cos();
        let v=vx*co+vy*sn;
        let transverse=vy*co-vx*sn;
        self.speed=v;
        self.steer=steer;
        self.fz=fz;
        self.material=road.material() as f32;
        let u0=*spin*radius;
        let speed=v.abs();
        let loose=road.loose();
        let force=cs.command(fit,w,v,u0,transverse,drive,brake,hand,capacity,aids,loose);
        self.abs=force.abs;
        self.tc=force.tc;
        let curve=TyreCurve::new(fit,cs,*temp,fz,speed,mu,ratio,loose);
        let h=DT/fit.wheel_mass(radius);
        let free=u0+h*force.drive;
        let travel=speed.max(transverse.abs()*0.64);
        let (ax,bx)=transient(curve.len_x,travel.max(0.43*u0.abs()));
        let (ay,by)=transient(curve.len_y,travel);
        let thrust=camber_slip(gamma,v,loose>0.5)*speed;
        let lateral=-transverse+thrust;
        let unladen=(fz/190.).clamp(0.,1.);
        cs.eps_y=(ay*cs.eps_y+by*lateral).clamp(-2.,2.)*unladen;
        let xx=curve.kx/curve.peak_x.max(1.);
        let yy=curve.ky/curve.peak_y.max(1.);
        let step=Tread{curve,old:cs.eps_x*ax*xx,scale:bx*xx,y:cs.eps_y*yy,speed:v};
        let (u,fx,fy)=step.solve(free,force.service+force.parking,h);
        cs.eps_x=(cs.eps_x*ax+bx*(u-v)).clamp(-3.,3.)*unladen;
        cs.slip_angle=cs.eps_y.atan();
        self.alpha=cs.slip_angle;
        // This channel describes actual rolling slip, distinct from
        // the stored tread strain used to compute forces.
        self.kappa=(u-v)/speed.max(0.82);
        self.fx=fx;self.fy=fy;
        self.friction=curve.peak_y/fz.max(1.);
        self.use_grip=((fx/curve.peak_x.max(1.)).powi(2)+(fy/curve.peak_y.max(1.)).powi(2)).sqrt().min(1.);
        *spin=clamp(u,147.)/radius;
        let slip=(u-v)*fx-transverse*fy;
        let work=slip.max(0.);
        let cr=road.resistance(crr,curve.pressure/(fit.cold_kpa+40.),speed,atmos.moisture);
        let resistance=fz*cr*(v/0.62).clamp(-1.,1.);
        let friction_w=force.service*(u.abs()+u0.abs())*0.5;
        cs.heat(fit,temp,work,resistance.abs()*speed,speed,atmos,road,fz);
        cs.braking_heat(fit,atmos,v,friction_w);
        let shear=(cs.eps_y*yy).powi(2)+(cs.eps_x*xx).powi(2);
        cs.trail=0.32*curve.foot/(1.+0.565*shear)*(1.-0.54*loose);
        let aligning=-cs.trail*fy*clamp(v/0.82,1.);
        let damping=log[23];
        let rate=log[29];
        *log=[cs.core,curve.pressure,work,cs.rotor,cs.hot_pad,force.fade,force.pressure,cs.valve,
            cs.wear,cs.pickup,cs.trail,aligning,cs.eps_x,cs.slip_angle,curve.peak_x,curve.peak_y,
            u-v,transverse,road.kerb,road.grass,road.gravel,road.rough*1000.,resistance,damping,
            curve.len_y,curve.ky,cs.tire_work,v,friction_w,rate];
        ((fx-resistance)*co-fy*sn,(fx-resistance)*sn+fy*co,aligning)
    }
}

#[cfg(test)]
mod force_validation{
    use super::*;
    #[test]fn rig_operating_point(){
        let l=reference_length(4000.,60./3.6);
        assert!((l-0.714).abs()<0.00001);
        let k=reference_corner_stiffness(4000.);
        assert!((46500.0..47000.).contains(&k));
        for f in (2000..=6000).step_by(1000){
            let mut last=0.;
            for vk in (30..=70).step_by(10){
                let length=reference_length(f as f32,vk as f32/3.6);
                assert!(length>last && length>0.30&&length<0.95);
                last=length;
                let (a,b)=transient(length,vk as f32/3.6);
                let mut x=0.;
                for n in 1..=25{
                    x=x*a+b*vk as f32/3.6;
                    let exact=1.-(-n as f32*DT*(vk as f32/3.6)/length).exp();
                    assert!((x-exact).abs()<0.00002);
                }
            }
        }
    }
    #[test]fn inner_wheel_turns_more_than_the_outer(){
        let (l,r)=(ackermann(0.38,-0.8,2.5),ackermann(0.38,0.8,2.5));
        assert!(r>l&&r>0.38&&l<0.38);
        assert_eq!(r,-ackermann(-0.38,-0.8,2.5));
    }
    #[test]fn combined_forces_are_bounded_and_symmetric(){
        for i in 0..FLEET{
            for w in [0,2]{
                let fit=fitment(i,w);
                assert!(fit.wheel_mass(DIMS[i][3+w])>7.);
                for n in [0.,250.,2000.,4000.,8000.,13000.]{
                    let q=TyreCurve::new(fit,&CornerState::start(),65.,n,28.,1.15,1.045,0.);
                    for x in -26..=26{
                        for y in -26..=26{
                            let (fx,fy,_)=q.response(x as f32*0.35,y as f32*0.35);
                            let (g,h,_)=q.response(-x as f32*0.35,-y as f32*0.35);
                            assert_eq!((fx,fy),(-g,-h));
                            assert!((fx/q.peak_x.max(1.)).powi(2)+(fy/q.peak_y.max(1.)).powi(2)<=1.000002);
                            assert!(fx*x as f32>=0.&&fy*y as f32>=0.);
                            if n==0.{assert_eq!((fx,fy),(0.,0.));}
                        }
                    }
                }
            }
        }
    }
    #[test]fn locked_and_free_rotor(){
        for speed in [-30.,-1.,0.,2.,30.,61.]{
            let fit=fitment(16,0);
            let curve=TyreCurve::new(fit,&CornerState::start(),69.,3750.,speed,1.,1.,0.);
            let t=Tread{curve,old:0.,scale:0.52,y:0.,speed};
            let (u,fx,fy)=t.solve(speed,0.,0.00075);
            assert!(fx.abs()<0.02&&fy.abs()<0.01&&(speed-u).abs()<0.0001);
            let (u,_,_)=t.solve(0.,8000.,0.00075);
            assert_eq!(u,0.);
        }
    }
}
