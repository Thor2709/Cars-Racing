// Four independent hydraulic channels. No controller reads available mu or
// peak tyre forces. The simulated chassis supplies a reference hub velocity.
// Hardware-specific valve maps are unavailable, so these rise, hold and bleed
// rates are estimates. The mechanical handbrake bypasses the modulator.
#[derive(Clone,Copy)]
struct Actuation {
    drive:f32, service:f32, parking:f32, fade:f32, pressure:f32, abs:f32, tc:f32,
}
impl CornerState {
    fn command(&mut self, fit:Fitment,_w:usize,speed:f32,band:f32,side:f32,drive:f32,
               requested:f32,parking:f32,cap:f32,aids:u32,loose:f32)->Actuation{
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
        self.line+=(demand-self.line).clamp(-dt*25.,dt*16.);
        if self.line>hydraulic+0.0001{mode=1.;}
        else if self.line<hydraulic-0.0001{mode=-1.;}
        else{mode=0.;}
        self.valve=mode;
        let fade=(1.-0.33*edge_fade((self.hot_pad-if fit.sport{485.}else{380.})/260.)
                   -0.24*edge_fade((self.hot_pad-675.)/200.)).max(0.43);
        let service=cap*self.line*fade;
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
        Actuation {drive:drive*self.tc_open,service,parking,fade,pressure:10.2*self.line,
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
        let step=|s:&mut CornerState,v:f32|s.command(fit,0,25.,v,0.,0.,4600.,0.,5500.,ABS,0.);
        for _ in 0..20{step(&mut s,25.);}
        let held=s.line;
        for _ in 0..6{step(&mut s,4.);}
        assert!(s.line<0.10&&s.line<held);
        for _ in 0..40{step(&mut s,25.);}
        assert!((held-s.line).abs()<0.005)
    }
    #[test] fn heating_cooling_and_fade(){
        let mut s=CornerState::start();let fit=fitment(10,2);
        let f=|s:&mut CornerState|s.command(fit,2,28.,23.,0.,0.,3500.,0.,4700.,0,0.).fade;
        assert!(f(&mut s)>0.98);
        for _ in 0..1440{s.braking_heat(fit,BASE_AIR,20.,166000.);}
        let peak=s.rotor;
        assert!(peak>410.&&f(&mut s)<0.94);
        for _ in 0..30000{s.braking_heat(fit,BASE_AIR,30.,0.);}
        assert!(s.rotor<peak*0.3&&f(&mut s)>0.95)
    }
}
