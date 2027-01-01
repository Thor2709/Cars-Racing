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
// Three construction responses, continuously blended for intermediate
// sections. Narrow tall touring casings use the published regression. The
// two stiffer bands follow a low-section road radial and a reinforced
// larger-volume road radial. There is no tyre identity in the solver.
// Sizing is an estimate, not a substitute for the original carcass data.
#[derive(Default,Clone,Copy)]
struct TyreSection {
    short:f32,reinforced:f32,knee:f32,design:f32,utility:f32,
}
impl TyreSection {
    fn of(f:Fitment)->Self{
        let ar=f.sidewall/f.width;
        let short=edge_fade((0.65-ar)/0.247);
        let volume=edge_fade((f.width-0.207)/0.053)*edge_fade((ar-0.412)/0.167);
        let reinforced=if f.period{0.}else{volume};
        let knee=3920.*(f.width/0.245).powf(0.71);
        let light=3890.*(f.width/0.205).powf(0.51);
        let design=light+(knee-light)*short;
        let strong=6560.*(f.width/0.255).powf(0.81);
        let utility=reinforced*edge_fade((ar-0.568)/0.163);
        Self{short,reinforced,knee,design:design+(strong-design)*reinforced,utility}
    }
    fn blend(self,touring:f32,road:f32,heavy:f32)->f32{
        let base=touring+(road-touring)*self.short;
        base+(heavy-base)*self.reinforced
    }
    fn stiffness(self,n:f32,p:f32,d:f32,df:f32)->(f32,f32){
        let flex=reference_corner_stiffness(n/d.powf(0.52))*d.powf(0.48);
        let stiff=21.75*self.knee*(2.*(n/(2.*self.knee)).atan()).sin();
        let dp=(p-1.).clamp(-0.3,0.3);
        let large=27.7*self.design*(1.+0.31*dp)*
            (2.68*(n/(3.19*self.design*(1.+0.95*dp))).atan()).sin();
        let ky=self.blend(flex*(1.+0.09*dp),stiff*(1.+0.13*dp),large);
        let ca=(1.+0.23*df+0.021*df*df)*(1.-0.103*dp);
        let cb=(32.24+11.80*df)*(-0.101*df).exp()*(1.-0.68*dp+0.5*dp*dp);
        let high=cb+self.utility*(19.74-0.24*df-2.8*dp-cb);
        let kx=n*self.blend(19.95*(1.+0.138*df)*(1.-0.07*dp),22.29*ca,high);
        (kx,ky)
    }
}

#[derive(Clone, Copy,Default)]
struct TyreCurve {
    peak_x:f32,peak_y:f32,kx:f32,ky:f32,len_x:f32,len_y:f32,
    cx:f32,ex:f32,cy:f32,ey:f32,pressure:f32,foot:f32,
    ix:f32,iy:f32,bias:f32,load:f32,tall:f32,utility:f32,high:f32,utility_cross:f32,
}
impl TyreCurve {
    fn new(fit:Fitment,cs:&CornerState,temp:f32,fz:f32,speed:f32,mu:f32,ratio:f32,loose:f32)->Self{
        let pressure=cs.kpa(fit);
        let p=pressure/(fit.cold_kpa+40.);
        let d=fit.width/0.205;
        let profile=0.13325/fit.sidewall;
        let s=TyreSection::of(fit);
        let n=fz.max(0.);
        let df=(n/s.design-1.).clamp(-0.98,1.47);
        // Peak normal load sensitivity is different on the two axes.
        let lx=s.blend(0.108,0.140,0.099);
        let ly=s.blend(0.154,0.169,0.133);
        let adhesion=|slope:f32|(1.-slope*(1.-0.63*loose)*df).clamp(0.723,1.168);
        let temp_scale=cs.thermal.grip(fit,cs.core,temp);
        let pressure_cost=(1.-0.43*(p-1.).powi(2)).max(0.81);
        let grit=(1.-0.183*cs.pickup*(1.-loose)).clamp(0.7,1.);
        let wear=if fit.race {1.-0.243*edge_fade((cs.wear-0.37)/0.63)}
            else{1.-0.055*edge_fade((cs.wear-0.51)/0.49)};
        let common=mu*temp_scale*pressure_cost*grit*wear*n;
        let dp=(p-1.).clamp(-0.3,0.3);
        let peak_y=common*adhesion(ly)*(1.+s.reinforced*(0.077*dp+0.18*dp*dp));
        let peak_x=common*ratio*adhesion(lx)*(1.-s.reinforced*0.044*dp*dp);
        let factor=fit.compound*d.powf(0.46)*profile.powf(0.48);
        let (x,y)=s.stiffness(n,p,d,df);
        let ky=y*fit.compound*(1.-0.46*loose)*(1.-0.21*cs.wear);
        let kx=x*fit.compound.sqrt()*(1.-0.52*loose);
        let foot=(n/(pressure*1000.*fit.width*0.82)).clamp(0.019,0.265);
        let len_y=reference_length(n,speed)*(1.+0.35*loose)*(1./factor).clamp(0.61,1.18);
        let len_x=(0.121+foot*0.71+speed.abs().min(38.)*0.0015)*(1.+0.50*loose);
        let h=s.reinforced;
        let high=edge_fade((fit.sidewall/fit.width-0.640)/0.070);
        // Shape parameters are estimates over the tested pressure and
        // load window. Saturate curvature outside the normal load band.
        Self{peak_x,peak_y,kx,ky,len_y,len_x,
            cx:s.blend(1.59,1.641,1.56+0.178*s.utility)-0.284*loose,
            ex:s.blend(0.34+0.14*df,0.463+0.242*df+0.063*df*df,0.282+0.265*s.utility+0.035*df+0.058*df*df).clamp(0.16,0.78)*(1.-0.65*loose),
            cy:s.blend(1.414,1.35,1.47)+if fit.sport{0.079}else{0.}-0.118*loose,
            ey:s.blend(-0.03,-0.008-0.006*df,-0.32-0.53*df).clamp(-0.92,0.18)+0.104*loose,pressure,foot,
            // Slip units per dimensionless demand, used for weighting.
            ix:peak_x/kx.max(1.),iy:peak_y/ky.max(1.),bias:h,load:df,
            tall:(1.-h)*(1.-s.short),utility:s.utility,high,
            utility_cross:high*edge_fade((fit.width-0.207)/0.051)}
    }
    // Offset-free force and its derivative. Arguments are initial
    // stiffness times slip divided by peak force, with signs retained.
    fn pure(x:f32,c:f32,e:f32)->(f32,f32){
        let b=x/c;
        let u=b-e*(b-b.atan());
        let (v,d)=(c*u.atan()).sin_cos();
        (v,d*(1.-e*b*b/(1.+b*b))/(1.+u*u))
    }
    // A lateral demand releases longitudinal force, and vice versa.
    // Recover some force as the slip on the primary axis gets large.
    fn cross(z:f32,c:f32,e:f32)->(f32,f32){
        let u=z-e*(z-z.atan());
        let (si,co)=(c*u.atan()).sin_cos();
        if co<=0. { return (0.,0.) }
        (co,-si*c*(1.-e*z*z/(1.+z*z))/(1.+u*u))
    }
    // The implicit solve changes only wheel spin. All lateral and
    // construction terms are invariant over its Newton iterations.
    #[inline] fn prepared(self,y:f32)->CrossTerms{
        if y==0. {return CrossTerms{zero:true,..Default::default()}}
        let b=Self::pure(y,self.cy,self.ey).0;
        let h=self.bias;
        // The offsets are estimated over moderate angles. Force should
        // remain bounded when contact is lost or forces saturate together.
        let k=self.ix.clamp(0.024,0.081);
        let l=self.iy.clamp(0.04,0.134);
        let alpha=y*l;
        // Derive the weighting curves from section and aspect ratio.
        // High-volume designs release side force more slowly with drive
        // slip. Keep E below one to avoid a nonmonotone resistance
        // branch at high angles. All families retain the same envelope.
        let tall=self.high;
        let wide=self.utility_cross;
        let ordinary=1.-tall;
        let narrow=tall-wide;
        let bx=(17.2+0.86*h)*ordinary+10.8*narrow+8.6*wide;
        let ax=bx*k;
        let sx=(14.6+3.24*h)*ordinary+14.7*narrow+6.6*wide;
        let by=(19.1+6.25*h)*ordinary+5.9*tall;
        let ay=by*k/(1.+(((12.84+2.85*h)*ordinary+3.1*tall)*alpha).powi(2)).sqrt();
        CrossTerms{zero:false,b,ax,ay,z:sx*alpha,
            cx:0.966+0.149*narrow+0.12*wide,
            ex:(-0.40-h*(0.78+0.12*self.load))*ordinary+0.57*narrow+0.914*wide,
            cy:(0.966-0.024*h)*ordinary+1.064*narrow+1.02*wide,
            ey:(0.274+h*(0.16+0.086*self.load))*ordinary+0.05*tall}
    }
    #[cfg(test)]
    fn response(self,x:f32,y:f32)->(f32,f32,f32){
        self.mixed(x,&self.prepared(y))
    }
    #[inline]
    fn mixed(&self,x:f32,c:&CrossTerms)->(f32,f32,f32){
        let (a,da)=Self::pure(x,self.cx,self.ex);
        if c.zero{return (a*self.peak_x,0.,da)}
        let CrossTerms{b,ax,ay,..}=*c;
        let p=1.+(ax*x).powi(2);
        let zx=c.z/p.sqrt();
        let (gx,gxp)=Self::cross(zx,c.cx,c.ex);
        let (gy,gyp)=Self::cross(x*ay,c.cy,c.ey);
        let fx=a*gx;let fy=b*gy;
        let dx=da*gx-a*gxp*zx*ax*ax*x/p;
        let dy=b*gyp*ay;
        // Some empirical weighting functions exceed the friction ellipse
        // in the shoulder. Project both forces and the Jacobian together.
        let r2=fx*fx+fy*fy;
        let f=1./r2.max(1.).sqrt();
        let derivative=if r2>1.{(dx-fx*(fx*dx+fy*dy)/r2)*f}else{dx};
        (fx*f*self.peak_x,fy*f*self.peak_y,derivative)
    }
    // Pneumatic trail in metres. The point where the resultant lateral
    // force acts first trails the geometric centre, then moves forward
    // as more tread slides. At large slip it can cross that centre.
    fn pneumatic(self,k:f32,angle:f32,radius:f32,camber:f32)->f32{
        let h=self.bias;
        let d=self.load;
        let b=(10.73+1.42*h-1.07*self.tall-2.12*self.utility-(1.45-0.45*h)*d-0.52*d*d)*(1.+1.8*camber.abs());
        let e=(-1.61-1.53*h+(0.20-1.34*h)*d+0.96*h*d*d).clamp(-4.2,0.28);
        let size=(0.0925-0.008*h+0.029*self.tall-0.018*self.utility+(-0.0065+0.007*h)*d)*(1.+d);
        let length=(radius*size).min((0.46+0.038*self.tall)*self.foot);
        // Combined equivalent angle. Use the strain direction set by the
        // stiffness ratio. Expect the moment to collapse under hard ABS.
        let slip=k*self.kx/self.ky.max(100.);
        let z=b*(angle*angle+slip*slip).sqrt().min(1.8);
        let phase=(1.205-0.036*h-0.074*self.tall)*(z-e*(z-z.atan())).atan();
        length*phase.cos()*angle.cos()
    }
    // Recoverable, linear elastic energy, approximated from the force
    // actually transmitted. In full sliding the stored part stays bounded.
    fn elastic(self,fx:f32,fy:f32)->f32{
        0.5*(self.len_x*fx*fx/self.kx.max(1.)+self.len_y*fy*fy/self.ky.max(1.))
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
#[derive(Clone, Copy,Default)]
struct CrossTerms {
    zero:bool,b:f32,ax:f32,ay:f32,z:f32,cx:f32,ex:f32,cy:f32,ey:f32
}
#[derive(Clone, Copy)]
struct Tread {
    curve:TyreCurve, old:f32, scale:f32, y:f32, speed:f32
}
impl Tread {
    #[inline] fn evaluate(&self,band:f32,lat:&CrossTerms)->(f32,f32,f32) {
        let x=self.old+self.scale*(band-self.speed);
        self.curve.mixed(x,lat)
    }
    // Balance wheel impulse against tyre reaction, respecting the
    // set-valued brake at zero rpm. Scalar solve is safeguarded by the
    // physical force bound. No slip state is clamped to the target peak.
    fn solve(self,free:f32,brake:f32,h:f32)->(f32,f32,f32) {
        let ab=self.curve.prepared(self.y);
        // A rolling wheel cannot come to rest when its free speed is
        // larger than the combined brake and tyre impulse bound. Use
        // the full static branch near zero, with roundoff allowance.
        let rhs=if brake>0. && free.abs()>h*(self.curve.peak_x+brake)*1.00001+0.0001{
            free-(h*brake).copysign(free)
        }else if brake>0.{
            let (at_stop,lat,_)=self.evaluate(0.,&ab);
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
            let (fx,fy,grad)=self.evaluate(u,&ab);
            let error=(u-rhs)+h*fx;
            if error.abs()<=0.000017{return(u,fx,fy);}
            if error>0.{hi=u;}else{lo=u;}
            let derivative=1.+c*grad;
            let trial=u-error/derivative.max(0.2);
            u=if trial>lo&&trial<hi{trial}else{(lo+hi)*0.5};
        }
        let(fx,fy,_)=self.evaluate(u,&ab);
        (u,fx,fy)
    }
}
impl Contact {
    #[allow(clippy::too_many_arguments)]
    fn coupled(&mut self,cs:&mut CornerState,log:&mut [f32;CORNER_SIZE],fit:Fitment,
        energy:&mut [f32;8],pedal:f32,vx:f32,vy:f32,spin:&mut f32,radius:f32,mu:f32,ratio:f32,drive:f32,
        brake:f32,hand:f32,disc:Disc,aids:u32,road:Footprint,
        fz:f32,steer:f32,gamma:f32,temp:&mut f32,atmos:Conditions,crr:f32,
        heat:&mut [f32;HEAT_BAND],vertical:f32,air_speed:f32,water:WetState)->(f32,f32,f32){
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
        let force=cs.command(fit,disc,v,u0,transverse,drive,brake,hand,aids,loose);
        self.abs=force.abs;
        self.tc=force.tc;
        let mut curve=TyreCurve::new(fit,cs,*temp,fz,speed,mu,ratio,loose);
        // Large inclination puts less tread in useful contact. The sign
        // of the corresponding thrust enters separately below.
        let inclination=gamma.clamp(-0.18,0.18).powi(2)*(1.-loose);
        curve.peak_x*=1.-0.71*inclination;
        curve.peak_y*=1.-1.98*inclination;
        curve.ix*=1.-0.71*inclination;
        curve.iy*=1.-1.98*inclination;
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
        let stored=curve.elastic(fx,fy);
        // Contact power contains work done in winding up the tread.
        // Only loss heats the two masses. Released energy can do work
        // on the wheel. Clamp negligible negative losses on reversals.
        let work=(slip+(cs.elastic-stored)/DT).max(0.);
        cs.elastic=stored;
        cs.dissipated=work;
        *energy=[disc.limit,force.pressure,disc.clamp_n(force.pressure),
            force.service*radius,pedal*PEDAL_N,stored,slip,work];
        let cr=road.resistance(crr,curve.pressure/(fit.cold_kpa+40.),speed,atmos.moisture);
        let resistance=fz*cr*(v/0.62).clamp(-1.,1.);
        // If a wheel sticks, line pressure specifies a capacity. Heating
        // must use the reaction actually needed to bring the rotor to rest.
        let demand=force.service+force.parking;
        let used=if u==0.{(free/h-fx).abs().min(demand)}else{demand};
        let friction_w=0.5*(u0.abs()+u.abs())*used;
        let flux=HeatInput{slip:work,roll:resistance.abs()*speed,brake:friction_w,vertical,
            foot:curve.foot,speed,air_speed,gamma,shear:fy/fz.max(200.),load:fz,radius,
            film:water.depth,float:water.float,road:atmos.road+road.layer.excess,
            air:atmos.air,moisture:atmos.moisture};
        cs.heat(fit,temp,flux,road,heat);
        cs.trail=curve.pneumatic(cs.eps_x,cs.slip_angle,radius,gamma)*unladen*(1.-0.54*loose);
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
#[cfg(test)]
mod tyre_section_checks{
    use super::*;
    #[test]fn force_gradient(){
        let mut checked=0;
        for id in [0,3,8,10,11,13,14,15,16]{
            for f in [780.,2200.,4400.,6200.,8840.]{
                let c=TyreCurve::new(fitment(id,0),&CornerState::start(),67.,f,12.,1.043,1.062,0.);
                for i in -47..=47{
                    let x=i as f32*0.121;
                    for y in [-4.5,-2.357,-0.561,-0.003,0.,0.039,0.408,1.584,3.23]{
                        let (mid,_,slope)=c.response(x,y);
                        let h=0.0008;
                        let left=(mid-c.response(x-h,y).0)/(h*c.peak_x);
                        let right=(c.response(x+h,y).0-mid)/(h*c.peak_x);
                        // At entry to the friction projection only the
                        // one-sided derivatives need to be bounded.
                        assert!(slope.is_finite()&&slope.abs()<2.);
                        if (left-right).abs()<0.004{
                            assert!((0.5*(right+left)-slope).abs()<0.003,"{:?}",(id,f,x,y,left,right,slope));
                            checked+=1;
                        }
                    }
                }
            }
        }
        assert!(checked>37600);
    }
    #[test]fn residual_brake_and_drive(){
        for i in 0..FLEET{
            let f=fitment(i,0);
            for n in [0.,125.,1350.,5000.,7200.,12500.]{
                let c=TyreCurve::new(f,&CornerState::start(),69.,n,15.,1.2,1.09,0.);
                for v in [-8.0_f32,0.,0.75,7.,21.,65.]{
                    let (a,b)=transient(c.len_x,v.abs());
                    for k in [-0.15,-0.004,0.,0.18]{
                        for y in [-2.,0.,1.8]{
                            let s=c.kx/c.peak_x.max(1.);
                            let t=Tread{old:k*a*s,scale:s*b,speed:v,curve:c,y};
                            for drive in [-2.5,0.,1.7,5.]{
                                let h=DT/f.wheel_mass(0.34);
                                let free=v+drive;
                                let brake=if drive<0. {2000.}else{0.};
                                let(u,x,_)=t.solve(free,brake,h);
                                let err=u-free+h*x;
                                let res=if u==0.{(err.abs()-brake*h).max(0.)}else{(err+h*brake*u.signum()).abs()};
                                assert!(res<0.0005,"{:?}",(i,n,v,k,y,drive,res));
                            }
                        }
                    }
                }
            }
        }
    }
    #[test]fn elastic_energy_and_trail(){
        let c=TyreCurve::new(fitment(15,0),&CornerState::start(),68.,4000.,30.,1.03,1.04,0.);
        assert_eq!(c.elastic(0.,0.),0.);
        assert!(c.pneumatic(0.,0.,0.33,0.)>0.02);
        assert!(c.pneumatic(0.,0.29,0.33,0.)<0.);
        assert!(c.pneumatic(0.17,0.017,0.33,0.)<c.pneumatic(0.,0.017,0.33,0.));
        let(a,b)=transient(c.len_y,18.);
        let(mut y,mut u,mut work,mut heat)=(0.,0.,0.,0.);
        for t in 0..96{
            let v=if t<5{0.08}else{0.};
            y=a*y+b*v;
            let fy=c.response(0.,y*c.ky/c.peak_y).1;
            let e=c.elastic(0.,fy);
            work+=DT*fy*v;
            heat+=(DT*fy*v+u-e).max(0.);
            if t==0{assert!(heat<0.70*work)}
            u=e;
        }
        assert!(work>0.&&u<0.00001&&(work-heat).abs()<0.000001);
    }
}
