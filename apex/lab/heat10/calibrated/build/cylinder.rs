// Damper and installation model. Signs at the damper are positive in
// compression. The body solver supplies wheel stroke from laden static.
// Shaft motion ratios (shaft mm / wheel mm), rising rate (/m), hydraulic
// time constants (ms), and fractions of anti-dive and anti-squat. These
// layout priors are NOT production hard-point or damper-dyno data.
#[derive(Clone,Copy)]
struct Installation{
    motion:[f32;2],rise:[f32;2],response:f32,
    brake:[f32;2],drive:[f32;2],
}
const fn suspension(f:f32,r:f32,uf:f32,ur:f32,t:f32,b:[f32;2],d:[f32;2])->Installation{
    Installation{motion:[f,r],rise:[uf,ur],response:t,brake:b,drive:d}
}
const COUPE:Installation=suspension(0.83,0.80,0.48,0.76,4.7,[0.22,0.16],[0.17,0.25]);
const VINTAGE:Installation=suspension(0.75,0.92,0.43,0.12,7.2,[0.10,0.09],[0.09,0.18]);
const HARDPOINTS:[Installation;FLEET]=[
    COUPE,COUPE,COUPE,suspension(0.84,0.92,0.34,0.13,5.6,[0.13,0.09],[0.11,0.26]),
    suspension(0.73,0.82,1.15,0.92,3.8,[0.28,0.20],[0.17,0.32]),
    COUPE,VINTAGE,suspension(0.82,0.91,0.68,0.18,5.4,[0.18,0.09],[0.17,0.28]),
    // 951, G-series 911, DB5, AM V8.
    suspension(0.965,0.785,0.11,0.65,5.5,[0.17,0.12],[0.10,0.21]),
    suspension(0.960,0.82,0.16,0.55,5.4,[0.15,0.10],[0.12,0.25]),
    VINTAGE,
    suspension(0.706,0.887,0.58,0.05,6.9,[0.14,0.10],[0.10,0.29]),
    // VH and AM6 Vantage, G11, P2, VF II.
    suspension(0.728,0.806,0.93,0.76,4.9,[0.23,0.14],[0.17,0.29]),
    suspension(0.761,0.812,0.98,0.84,4.2,[0.28,0.19],[0.19,0.34]),
    suspension(0.804,0.848,0.65,0.94,5.6,[0.29,0.20],[0.23,0.26]),
    suspension(0.966,0.858,0.13,0.72,4.7,[0.21,0.16],[0.16,0.22]),
    suspension(0.946,0.857,0.14,0.60,5.2,[0.24,0.15],[0.15,0.27]),
];
impl Installation{
    fn ratio(self,end:usize,stroke:f32)->f32{
        self.motion[end]*(1.+self.rise[end]*stroke)
    }
    fn at(self,end:usize,stroke:f32)->f32{
        self.motion[end]*stroke*(1.+0.50*self.rise[end]*stroke)
    }
    fn spring_force(self,end:usize,stroke:f32,rate:f32)->f32{
        self.at(end,stroke)*self.ratio(end,stroke)*rate/self.motion[end].powi(2)
    }
    fn pitch_height(self,ax:f32,bias:f32,share:f32,wheels:&[Contact;4],cg:f32)->f32{
        let braking=ax<0.;
        let target=if braking{self.brake}else{self.drive};
        let nominal=if braking{bias}else{share};
        let f=wheels[0].fx+wheels[1].fx;let r=wheels[2].fx+wheels[3].fx;
        let total=f.abs()+r.abs();
        // The last available axle forces include the effects of ABS,
        // torque distribution and wheel lift. Regularise close to zero.
        let split=if (f+r)*ax>0.{(f.abs()+150.*nominal)/(total+150.)}else{nominal};
        cg*(target[0]*split+target[1]*(1.-split))
    }
}
#[derive(Default,Clone,Copy)]
struct Cylinder{
    compression:f32,   // elastic part of shaft travel in metres
    temperature:f32,   // Celsius
    ready:bool,
    target:f32, spool:f32,
    phase:u16,body_samples:u32,pulses:u32,
}
#[derive(Default,Clone,Copy)]
struct ShockStep{
    wheel:f32, dissipation:f32, power:f32, elastic:f32,
    shaft_velocity:f32, shaft_travel:f32, ratio:f32,
}
const SHOCK_STRIDE:usize=12;
const LEG_HZ:u32=120*RIDE_STEPS as u32;
// Stroke at wheel, stroke at shock, velocity at shock, installation
// derivative, force at wheel from spring and from shock, valve opening,
// oil temperature, joules stored, heat W, input W, anti-transfer ratio.
static mut CYLINDERS:[[Cylinder;4];8]=unsafe{std::mem::zeroed()};
static mut SHOCK_LOG:[[[f32;SHOCK_STRIDE];4];8]=[[[0.;SHOCK_STRIDE];4];8];
static mut CHASSIS_MODE:usize=1;
#[no_mangle]pub extern "C" fn shock_stride()->usize{SHOCK_STRIDE}
#[no_mangle]pub unsafe extern "C" fn shock_data()->*const f32{SHOCK_LOG.as_ptr().cast()}
#[no_mangle]pub unsafe extern "C" fn chassis_mode(mode:usize){CHASSIS_MODE=mode.min(2);}
#[no_mangle]pub unsafe extern "C" fn valve_cycles(car:usize,w:usize,body:u8)->u32{
    if car>=8||w>=4{return 0;}
    let s=CYLINDERS[car][w];
    if body==0{s.pulses}else{s.body_samples}
}
// A compressible volume in series with a passive digressive restriction.
// Solve the implicit midpoint pressure algebraically. With fluid extension
// x, valve speed u and imposed input speed v,
// x1=x0+dt*(v-u), F=k*(x0+x1)/2=c*u*(a+(1-a)/(1+abs(u)/knee)).
// Therefore F*v*dt = F*u*dt + d(0.5*k*x*x), even on stroke reversal.
fn restriction(stored:&mut f32,v:f32,k:f32,coeff:[f32;2],knee:f32,dt:f32)->(f32,f32){
    let aim=2.0*(*stored)/dt+v;
    if aim==0.{*stored= -*stored;return (0.,0.)}
    let r=aim.abs();
    let c=if aim>0.{coeff[0]}else{coeff[1]};
    let b=2.*c/(k*dt);
    let a=1.+0.365*b;
    let v1=(1.+b)*knee-r;
    let det=(v1*v1+4.*a*r*knee).sqrt();
    let u=aim.signum()*if v1>=0.{(2.*r*knee)/(v1+det)}else{(det-v1)/(2.*a)};
    let force=shock_force(u,c,knee);
    // Update using F/k to avoid cancellation at large inputs.
    *stored=2.*force/k-*stored;
    (force,force*u)
}
impl Cylinder{
    fn init(&mut self,t:f32,mode:usize){
        if !self.ready{
            self.temperature=t;
            self.spool=[0.24,0.45,0.72][mode];self.target=self.spool;
            self.ready=true;
        }
    }
    fn four_c(&mut self,body:f32,hub:f32,accel:f32,mode:usize)->f32{
        // Reconstructed semi-active control. Mode and rates follow the
        // 2004 Volvo training material. The actual control law is unknown.
        // The body and hub velocities use opposite vertical conventions.
        // Events are binned into 600 Hz force steps with integer counters
        // so sampling stays at 100 Hz and 500 Hz over a full second.
        let first=(self.phase as u32*500+LEG_HZ-1)/LEG_HZ;
        let end=((self.phase as u32+1)*500+LEG_HZ-1)/LEG_HZ;
        for pulse in first..end{
            if pulse%5==0{
                let rel=body+hub;
                let sky=body*rel;
                let ground=hub*rel;
                let u=sky/(0.0018+sky.abs());
                let w=ground/(0.016+ground.abs());
                let set=[0.236,0.415,0.638][mode];
                let rough=(hub.abs()-0.38).clamp(0.,1.);
                let turn=(accel/8.).clamp(0.,1.);
                // Increase body control only on a compatible stroke.
                // Soften a fast compression and retain tyre following.
                self.target=(set+0.389*u+[0.050,0.106,0.134][mode]*w
                   +[0.056,0.136,0.158][mode]*turn-0.140*rough).clamp(0.,1.);
                self.body_samples+=1;
            }
            // Electrical valve receives a target every 2 ms. Approximate
            // time constant 6 ms, with continuous state across commands.
            self.spool+=0.2834687*(self.target-self.spool);
            self.pulses+=1;
        }
        self.phase=(self.phase+1)%(LEG_HZ as u16);
        0.632+0.814*self.spool
    }
    fn stroke(&mut self,hw:Installation,end:usize,z:f32,v:f32,coeff:[f32;2],knee:f32,
             scale:f32,ambient:f32,speed:f32,dt:f32)->ShockStep{
        let mr=hw.ratio(end,z+0.5*dt*v);
        let vshaft=v*mr;
        let shaft_ref=hw.motion[end];
        let rig_rate=0.5*(coeff[0]+coeff[1])/(shaft_ref.powi(2)*hw.response*0.001);
        // Reference damping is at the wheel with temperate oil. A
        // modest thermal sensitivity represents leakage and viscosity.
        let efficiency=(1.-0.0022*(self.temperature-30.)).clamp(0.76,1.105);
        let b=scale*efficiency/shaft_ref.powi(2);
        let (force,p)=restriction(&mut self.compression,vshaft,rig_rate,
                                  [0.884*b*coeff[0],0.884*b*coeff[1]],knee*shaft_ref,dt);
        let seal=shock_force(vshaft,b*0.116*if v>0.{coeff[0]}else{coeff[1]},knee*shaft_ref);
        let total=force+seal;
        let thermal=p+seal*vshaft;
        let heat_capacity=1840.;
        let cooling=6.1+0.58*speed.abs().sqrt();
        self.temperature+=(thermal-(self.temperature-ambient)*cooling)*dt/heat_capacity;
        ShockStep{wheel:total*mr,dissipation:thermal,power:total*vshaft,
             elastic:0.5*rig_rate*self.compression.powi(2),ratio:mr,
             shaft_velocity:vshaft,shaft_travel:hw.at(end,z+0.5*dt*v)}
    }
}
#[cfg(test)]
mod damper_bench{
    use super::*;
    #[test]fn force_is_spring_energy_gradient(){
        for s in HARDPOINTS{for j in 0..2{for n in -14..=14{
            let z=n as f32*0.009;
            let u=|x|0.5*44100.*(s.at(j,x)/s.motion[j]).powi(2);
            let f=s.spring_force(j,z,44100.);
            let grad=(u(z+0.0002)-u(z-0.0002))/0.0004;
            assert!((grad-f).abs()<0.04+0.00016*f.abs(),"{} {}",f,grad);
        }}}
    }
    #[test]fn control_event_rates(){
        let mut a=Cylinder::default();
        for k in 0..LEG_HZ*10{
            let u=a.four_c((k as f32*0.06).sin(),0.1,-2.,1);
            assert!((0.631..=1.447).contains(&u));
        }
        assert_eq!(a.pulses,5000);assert_eq!(a.body_samples,1000);
    }
    #[test]fn pressure_dynamics_conserve_work(){
        let mut returned=0;
        for k in [0.22e6,0.96e6,1.6e6,4.75e6]{
            for rate in [240.,360.,720.]{
                let mut x=0.;
                let mut total=0f64;
                let mut heat=0f64;
                let dt=1./rate;
                for i in 0..5000{
                    let v=if i<3500{(0.13*i as f32).sin()*0.91+(0.853*i as f32).cos()*1.51}else{0.};
                    let start=0.5*k*x*x;
                    let (f,q)=restriction(&mut x,v,k,[2961.,5270.],0.214,dt);
                    let end=0.5*k*x*x;
                    assert!(q>=0.&&q.is_finite()&&f.is_finite());
                    if f*v<0.{returned+=1}
                    let work=f*v*dt;
                    let diff=work-q*dt-end+start;
                    assert!(diff.abs()<0.00015+work.abs()*2e-6,"{} {} {}",work,diff,v);
                    total+=work as f64;heat+=(q*dt)as f64;
                }
                assert!((total-heat).abs()<=heat*0.00001+0.00001&&x.abs()<1e-7);
            }
        }
        assert!(returned>100);
    }
    #[test]fn rapid_stroke_heats_and_parked_cools(){
        let mut a=Cylinder::default();a.init(18.,1);
        let hw=HARDPOINTS[12];let dt=1./360.;
        for i in 0..360*150{
            let v=(0.15*i as f32).sin()*0.39;
            a.stroke(hw,0,0.,v,[3010.,4722.],0.185,1.,18.,27.,dt);
        }
        let hot=a.temperature;assert!((20.0..42.).contains(&hot),"{}",hot);
        for _ in 0..360*210{a.stroke(hw,0,0.,0.,[3010.,4722.],0.185,1.,18.,0.,dt);}
        assert!(a.temperature<hot&&a.temperature>18.);
    }
}
