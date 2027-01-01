// Effective installed brake hardware. SI at the disc. Dimensions below
// use mm, the effective piston area is cm² on ONE side of the disc.
// For floating calipers it is the sum of the active piston areas.
// For fixed opposed calipers it is half the full piston area.
// Master bore, pedal leverage, assistance, piston areas F/R, pad swept
// depth F/R and pad friction. Estimates for each build, no claim to
// identify the OE part. Diameter and nominal bias are in fitment.rs.
const BRAKE_PARTS:[[f32;8];FLEET]=[
    [25.4, 4.6, 2.15, 22.8, 14.5, 54., 47., 0.458],
    [25.4, 4.7, 2.42, 26.9, 18.1, 51., 47., 0.46],
    [23.8, 4.5, 2.11, 19.4, 13.6, 54., 49., 0.455],
    [25.4, 4.7, 2.29, 23.56, 26.9, 51., 47., 0.454],
    [25.4, 4.9, 2.35, 25.05, 18.1, 54., 49., 0.467],
    [23.8, 4.3, 2.06, 21.4, 15.45, 50., 45., 0.451],
    [25.4, 4.7, 2.38, 25.05, 18.1, 50., 48., 0.468],
    [25.4, 4.7, 2.23, 23.56, 15.45, 52., 49., 0.47],
    [23.81, 4.3, 2.02, 23.56, 14.86, 49., 43., 0.413],
    [23.81, 4.35, 1.98, 22.68, 14.14, 48., 45., 0.414],
    [22.23, 4.45, 1.85, 26.8, 15.47, 44., 41., 0.397],
    [25.4, 4.6, 2.38, 31.04, 18.07, 45., 41., 0.404],
    [25.4, 4.4, 2.39, 23.56, 16.53, 52., 46., 0.459],
    [25.4, 4.6, 2.39, 25.05, 18.1, 58., 51., 0.458],
    [25.4, 4.2, 2.42, 30.19, 16.62, 57., 53., 0.412],
    [25.4, 4.3, 2.46, 26.88, 15.02, 51., 47., 0.412],
    [25.4, 4.25, 2.47, 28.35, 16.62, 55., 49., 0.419],
];
const PEDAL_N:f32=465.;
#[derive(Clone,Copy,Default)]
struct Disc {
    yaw:f32,       // emergency outside-front brake command
    limit:f32,     // hydraulic MPa, gauge
    piston:f32,    // one bank, mm²
    lever:f32,     // effective pad radius m
    rolling:f32,   // loaded tyre radius m
    friction:f32,  // warm coefficient
    response:f32,  // time constant of hydraulic circuit, seconds
}
impl Disc{
    fn radius(diameter:f32,depth_mm:f32)->f32{
        // Uniform pressure centroid of an annulus, ignoring chamfers.
        let outer=0.5*diameter-0.004;
        let inner=(outer-0.001*depth_mm).max(0.);
        (2./3.)*(outer*outer+inner*(inner+outer))/(outer+inner)
    }
    fn pair(id:usize,balance:f32)->[Self;2]{
        let [bore,pedal,servo,f,r,h,k,mu]=BRAKE_PARTS[id];
        let master=PEDAL_N*pedal*servo/(std::f32::consts::FRAC_PI_4*bore*bore);
        let mut axles=[Self::default();2];
        for a in 0..2{
            let fit=fitment(id,2*a);
            let piston=if a==0{f}else{r}*100.;
            let lever=Self::radius(fit.diameter,if a==0{h}else{k});
            // Equal caliper torque gives different tread forces if
            // exported left and right wheel radii are staggered.
            // The axle balance therefore uses the harmonic radius.
            let (rl,rr)=(DIMS[id][3+2*a],DIMS[id][4+2*a]);
            let rolling=2.*rl*rr/(rl+rr);
            axles[a]=Self{yaw:0.,limit:master,piston,lever,rolling,friction:mu,
                response:0.0031+0.0000016*piston+0.0011*(a as f32)};
        }
        let front=axles[0].capacity();
        let rear=axles[1].capacity();
        // Proportioning can restrict either circuit but cannot make
        // extra pressure. The balance control requests a force split.
        let bias=(fitment(id,0).brake_share+balance).clamp(0.47,0.79);
        let max=(front/bias).min(rear/(1.-bias));
        axles[0].limit*=max*bias/front;
        axles[1].limit*=max*(1.-bias)/rear;
        axles
    }
    fn clamp_n(self,pressure:f32)->f32{2.*self.piston*pressure.max(0.)}
    fn torque(self,pressure:f32)->f32{self.clamp_n(pressure)*self.lever*self.friction}
    fn capacity(self)->f32{self.torque(self.limit)/self.rolling}
}
// Additional brake and energy data. ABI separate from the pre-existing
// wheel view. Nominal pressure, actual pressure, clamp force, delivered
// disc torque limit, pedal force requested, recoverable tread joules,
// signed contact power and actual friction loss in watts.
static mut ENERGY:[[[f32;8];4];8]=[[[0.;8];4];8];
#[no_mangle] pub unsafe extern "C" fn energy_data()->*const f32{ENERGY.as_ptr().cast()}
#[no_mangle] pub extern "C" fn energy_stride()->usize{8}
#[no_mangle] pub extern "C" fn brake_spec(id:usize,axle:usize,what:usize)->f32{
    if id>=FLEET||axle>1{return 0.}
    let p=Disc::pair(id,0.)[axle];
    [p.piston,p.lever,p.friction,p.limit,p.torque(p.limit),p.capacity(),p.response,PEDAL_N].get(what).copied().unwrap_or(0.)
}

// Four independent hydraulic channels. No controller reads available mu or
// peak tyre forces. The simulated chassis supplies a reference hub velocity.
// Hardware-specific valve maps are unavailable, so these rise, hold and bleed
// rates are estimates. The mechanical handbrake bypasses the modulator.
#[derive(Clone,Copy)]
struct Actuation {
    drive:f32, service:f32, parking:f32, fade:f32, pressure:f32, abs:f32, tc:f32,
}
impl CornerState {
    fn command(&mut self, fit:Fitment,disc:Disc,speed:f32,band:f32,side:f32,drive:f32,
               requested:f32,parking:f32,aids:u32,loose:f32)->Actuation{
        let cap=disc.capacity();
        let v=speed.abs();
        let sign=if v<0.12{1.}else{speed.signum()};
        let wheel=band*sign;
        let diff=(v-wheel)/v.max(2.4);
        let dt=DT;
        if self.fresh {self.last_v=band;self.fresh=false;}
        // Finite difference filtered like a wheel-speed sensor. Retain
        // either sign, so recovery is sensed immediately after release.
        let accel=((self.last_v-band)*sign/dt).clamp(-160.,160.);
        self.decel+=0.56*(accel-self.decel);
        self.last_v=band;
        let braking=(requested/cap.max(10.)).clamp(0.,1.);
        let hydraulic=self.line;
        self.brake_hold=(self.brake_hold-dt).max(0.);
        let mode;
        let curve=(side.abs()/v.max(3.)).min(0.22);
        let high=(0.136+0.048*loose-0.36*curve).clamp(0.059,0.19);
        // During emergency stabilisation the outside wheel must be able
        // to trade lateral force for longitudinal force at high slip angle.
        // Preserve ABS pressure release, increase its permitted slip window
        // locally. Ordinary pedal braking keeps the smaller cornering target.
        let high=high+edge_fade((disc.yaw-0.32)/0.61)*0.185;
        let enabled=aids&ABS!=0&&requested>2.&&v>1.48&&parking<0.1;
        if !enabled{
            self.abs_target=1.;
            self.brake_hold=0.;
        }else {
            // Bleed proportional to excess slip, hold as the wheel recovers
            // and creep back towards pedal demand. Enter before full lock
            // if wheel angular deceleration already indicates a falling load.
            let projected=diff+0.009*(self.decel-12.).max(0.)/v.max(5.);
            let fall=projected>high&&self.decel>0. || diff>high*1.32&&self.decel> -14.;
            if fall && hydraulic>0.{
                let drop=(0.018+1.33*(projected-high).max(0.)+0.00052*(self.decel-15.).max(0.)).min(0.243);
                self.abs_target=(hydraulic-drop).max(0.);
                self.brake_hold=0.016;
                
            }else if diff<high*0.74&&self.brake_hold<=0. {
                let rise=if diff<0.033{6.7}else{1.63};
                self.abs_target=(self.abs_target+rise*dt).min(1.);
                
            }else if diff>high*0.74{
                self.abs_target=self.abs_target.min(hydraulic);
            }
        }
        let demand=braking.min(self.abs_target);
        // Finite flow and circuit compliance. Fast pressure relief for
        // ABS, slower refill against wheel cylinder and hose elasticity.
        let desired=demand*disc.limit;
        let rise=if fit.period{141.}else{181.};
        let bleed=if enabled{263.}else{194.};
        let tau=if desired<self.hydraulic{0.0024}else{disc.response};
        let rate=1.-(-dt/tau).exp();
        self.hydraulic+=((desired-self.hydraulic)*rate).clamp(-dt*bleed,dt*rise);
        self.hydraulic=self.hydraulic.clamp(0.,disc.limit);
        if self.hydraulic<0.00005{self.hydraulic=0.;}
        self.line=self.hydraulic/disc.limit;
        if self.line>hydraulic+0.0001{mode=1.;}
        else if self.line<hydraulic-0.0001{mode=-1.;}
        else{mode=0.;}
        self.valve=mode;
        let fade=(1.-0.33*edge_fade((self.hot_pad-if fit.sport{485.}else{380.})/260.)
                   -0.24*edge_fade((self.hot_pad-675.)/200.)).max(0.43);
        let service=disc.torque(self.hydraulic)*fade/disc.rolling;
        // Signed launch slip uses the requested direction also in reverse.
        let excess=(band-speed)*drive.signum()/v.max(3.);
        let spin_threshold=(0.115+loose*0.052-0.32*curve).max(0.05);
        self.drive_hold=(self.drive_hold-dt).max(0.);
        if aids&TRACTION!=0 && drive.abs()>2.{
            let rate=(excess-spin_threshold)*25.;
            if rate>0.{
                self.tc_open=(self.tc_open-(rate*dt+0.014).min(0.238)).max(0.);
                self.drive_hold=0.018;
            }else if self.drive_hold<=0. {
                self.tc_open=(self.tc_open+dt*if excess<spin_threshold*0.55{4.2}else{0.84}).min(1.)
            }
        }else{self.tc_open=1.;}
        Actuation {drive:drive*self.tc_open,service,parking,fade,pressure:self.hydraulic,
            abs:if enabled{((braking-self.abs_target)/braking.max(0.001)).clamp(0.,1.)}else{0.},
            tc:1.-self.tc_open}
    }
    fn braking_heat(&mut self,fit:Fitment,c:Conditions,v:f32,power:f32){
        let radius_scale=fit.diameter/0.33;
        let rotor=self.rotor;let pad=self.hot_pad;
        let ambient=c.air;
        let transfer=(pad-rotor)*54.*radius_scale;
        let wind=(11.+1.23*v.abs().min(82.))*radius_scale*(1.+0.30*c.moisture);
        let radiation=4.2e-9*radius_scale*((rotor+273.15).powi(4)-(ambient+273.15).powi(4));
        self.rotor=(rotor+DT*(power*0.89+transfer-wind*(rotor-ambient)-radiation)/fit.rotor_capacity()).clamp(ambient,1150.);
        self.hot_pad=(pad+DT*(power*0.11-transfer-(pad-ambient)*4.7)/(525.*radius_scale)).clamp(ambient,1120.);
    }
}
#[cfg(test)]
mod brakes_check{
    use super::*;
    #[test]
    fn valve_responds_to_lock_and_rebuilds(){
        let mut s=CornerState::start();let fit=fitment(14,0);
        let step=|s:&mut CornerState,v:f32|s.command(fit,Disc::pair(14,0.)[0],25.,v,0.,0.,7800.,0.,ABS,0.);
        for _ in 0..20{step(&mut s,25.);}
        let held=s.line;
        for _ in 0..6{step(&mut s,4.);}
        assert!(s.line<0.10&&s.line<held);
        for _ in 0..40{step(&mut s,25.);}
        assert!((held-s.line).abs()<0.005)
    }
    #[test] fn heating_cooling_and_fade(){
        let mut s=CornerState::start();let fit=fitment(10,2);
        let f=|s:&mut CornerState|s.command(fit,Disc::pair(10,0.)[1],28.,23.,0.,0.,3500.,0.,0,0.).fade;
        assert!(f(&mut s)>0.98);
        for _ in 0..1440{s.braking_heat(fit,BASE_AIR,20.,166000.);}
        let peak=s.rotor;
        assert!(peak>410.&&f(&mut s)<0.94);
        for _ in 0..30000{s.braking_heat(fit,BASE_AIR,30.,0.);}
        assert!(s.rotor<peak*0.3&&f(&mut s)>0.95)
    }
}

#[cfg(test)]
mod hydraulic_tests{
    use super::*;
    #[test]fn radius_and_caliper(){
        let area=std::f32::consts::FRAC_PI_4*(36.0_f32.powi(2)+41.3_f32.powi(2));
        assert!((area/50.-47.12).abs()<0.04);
        let test=Disc{yaw:0.,limit:8.,piston:area,lever:0.141,rolling:0.32,friction:0.41,response:0.01};
        assert!((test.clamp_n(8.)-37699.).abs()<45.);
        assert!((test.torque(8.)-2179.).abs()<4.);
        assert_eq!(test.torque(0.),0.);
        assert_eq!(test.torque(6.),2.*test.torque(3.));
    }
    #[test]fn bias_only_restricts_pressure(){
        for i in 0..FLEET{
            for d in [-0.095,-0.013,0.,0.07,0.12]{
                let [f,r]=Disc::pair(i,d);
                let bias=(fitment(i,0).brake_share+d).clamp(0.47,0.79);
                assert!((f.capacity()/(f.capacity()+r.capacity())-bias).abs()<0.000002);
                let [b,l,s,..]=BRAKE_PARTS[i];
                let p=PEDAL_N*l*s/(std::f32::consts::FRAC_PI_4*b*b);
                assert!(f.limit<=p+0.001&&r.limit<=p+0.001);
                assert!((f.limit.max(r.limit)-p).abs()<0.001);
                assert!(f.lever<fitment(i,0).diameter*0.5);
                assert!(r.lever<fitment(i,2).diameter*0.5);
            }
        }
    }
    #[test]fn charge_bleed_no_pressure_memory(){
        let brake=Disc::pair(15,0.)[0];let f=fitment(15,0);let mut s=CornerState::start();
        for i in 0..54{
            let cap=brake.capacity();
            let wanted=if i<25{cap}else{0.};
            let r=s.command(f,brake,24.,24.,0.,0.,wanted,0.,0,0.);
            assert!(r.pressure>=0.&&r.pressure<=brake.limit+0.0001);
            if i==0{assert!(r.pressure>0.&&r.pressure<brake.limit*0.3);}
            if i==24{assert!((r.service/cap-1.).abs()<0.001);}
        }
        assert_eq!(s.hydraulic,0.);
    }
}
