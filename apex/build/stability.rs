// Independent yaw control. Signals are wheel motion and valve activity,
// steering request, sideslip and yaw rate. This controller has no track,
// road coefficient, player route, pressure oracle or direct yaw actuator.
#[derive(Default,Clone,Copy)]
struct YawControl {
    cut:f32,
    track_error:f32, counter:f32, yaw_reference:f32, charge:f32, split:f32, yaw_servo:f32, diff:f32, effort:f32
}
#[derive(Clone,Copy,Default)]
struct BrakeVector{vent:f32,correction:f32,detect:f32,under:f32}
static mut MODULATOR:[YawControl;8]=unsafe{std::mem::zeroed()};
static mut VECTOR_DATA:[[f32;8];8]=[[0.;8];8];
// yaw target, pressure bias, yaw integral, split detector, selective braking,
// wheel-speed asymmetry, normalized maximum change in demand, sideslip estimate.
#[no_mangle]pub unsafe extern "C" fn vector_data()->*const f32{VECTOR_DATA.as_ptr().cast()}
impl YawControl {
    fn trim(&mut self,c:&State,aids:u32,hand:bool,wb:f32)->f32{
        if aids&STABILITY==0||hand||c.v<4. {self.cut=0.;return 1.;}
        let angle=c.side.atan2(c.v).abs();
        let error=(c.yaw-clamp(c.v*c.steer/(wb+0.00054*c.v*c.v),11.2/c.v)).abs();
        let abnormal=edge_fade((angle-0.036)/0.081);
        let turn=edge_fade((error-0.097)/0.214);
        let target=(abnormal*(0.68+0.32*turn)).max(turn*0.76*edge_fade((angle-0.015)/0.066));
        self.cut+=(target-self.cut).clamp(-2.27*DT,8.7*DT);
        1.-self.cut*0.96
    }
    fn request(&mut self,s:&State,wb:f32,wheels:&[Contact;4],aids:u32,hand:bool)->BrakeVector{
        let speed=s.v;
        self.effort=0.;
        let drive=aids&STABILITY!=0&&!hand&&speed>1.5;
        let target=clamp(speed*s.steer/(wb+0.00054*speed*speed),11.2/speed.abs().max(1.));
        self.yaw_reference+=DT*(target-self.yaw_reference)/(DT+0.089);
        // Positive deviation means the car turns to the right faster
        // than intended. Release the right and/or apply the left brakes.
        let dev=s.yaw-self.yaw_reference;
        let beta=s.side.atan2(speed.abs().max(2.2));
        let difference=|w:usize|{
            let a=wheels[w];let b=wheels[w+1];
            0.64*(a.abs-b.abs)+1.6*(clamp(b.kappa,0.44)-clamp(a.kappa,0.44))
        };
        self.diff=0.62*difference(0)+0.38*difference(2);
        let braking=s.brake>0.09&&drive;
        let straight=1.-edge_fade((self.yaw_reference.abs()-0.044)/0.153);
        if braking {
            // Latch an asymmetric stop while the pedal stays down. The
            // lower-speed wheel goes into repeated pressure release first.
            let side_error=self.diff.abs();
            let contrast=edge_fade((side_error-0.095)/0.26);
            let begin=edge_fade((dev.abs()-0.018)/0.073);
            self.split=(self.split-DT*0.044).max(contrast.max(begin)*straight);
        }else{self.split=0.;}
        // When the driver countersteers smoothly, the front tyre
        // supplies part of the correcting moment. Keep the yaw target
        // close to straight-ahead during an established split stop.
        let help=braking&&self.split>0.52&&self.charge.abs()>0.0001&&self.charge*s.steer<0.;
        let counter=if help{edge_fade((s.steer.abs()-0.0004)/0.0024)}else{0.};
        self.counter+=(counter-self.counter).clamp(-2.4*DT,4.9*DT);
        let assisted=self.counter*(1.-edge_fade((s.steer.abs()-0.095)/0.052));
        let enabled=self.split*straight.max(assisted);
        let dev=s.yaw-self.yaw_reference*(1.-assisted);
        let fast=edge_fade((speed-11.)/15.);
        // Reset drift estimate upon leaving an asymmetric stop. A second
        // integral removes the sustained yaw offset under split grip.
        let aimed=(0.065-0.134*edge_fade((s.steer.abs()-0.011)/0.022)-0.024*fast)*assisted;
        let directed=dev-self.charge.signum()*aimed+clamp(self.track_error*2.3,0.017)*(1.-assisted);
        if enabled>0.2 {
            self.charge=clamp(self.charge+DT*directed,0.013);
            if assisted<0.1{
                self.track_error=clamp(self.track_error+dev*DT,0.013);
            }else{self.track_error*=0.97;}
            let response=(7.35+fast*1.26)*dev+(89.5+fast*30.5)*self.charge;
            let signal=clamp(response,0.995);
            self.yaw_servo+=clamp(signal-self.yaw_servo,20.*DT);
        }else{
            self.track_error*=0.79; self.charge*=0.79;
            self.yaw_servo*=0.79;
        }
        if !drive{return BrakeVector::default()}
        let hold=0.53+0.47*edge_fade((speed-1.5)/5.1);
        let vent=enabled*self.yaw_servo*hold;
        let limit=(speed*0.072).clamp(0.,1.);
        let yaw=dev-0.44*beta;
        let correction=(yaw.abs()-0.111).clamp(0.,0.417)*yaw.signum()*limit;
        let under=if dev*self.yaw_reference<0. &&s.brake<0.55 && beta.abs()<0.09{
            ((dev.abs()-0.135)*0.47).clamp(0.,0.117)*limit*self.yaw_reference.signum()
        }else{0.};
        BrakeVector{vent,correction,under,detect:enabled}
    }
}
impl BrakeVector {
    fn brake(self,w:usize,stop:f32)->(f32,f32){
        let side=sign_side(w);
        let active=if w<2 {
            (-side*self.correction).clamp(0.,0.425)
        }else{
            (side*self.under).clamp(0.,0.117)
        };
        let pressure=stop*(1.-(self.vent*side).max(0.));
        (pressure,active)
    }
}
#[cfg(test)]
mod stability_checks{
    use super::*;
    #[test]fn sign_of_moment_and_control_bypass(){
        let p=[Contact::default();4];
        for sign in [-1.,1.]{
            let s=State{yaw:sign*0.24,v:20.,brake:1.,..Default::default()};
            let mut modulator=YawControl::default();
            for _ in 0..12{
                modulator.request(&s,2.66,&p,STABILITY|ABS,false);
            }
            let v=modulator.request(&s,2.66,&p,STABILITY|ABS,false);
            let (lp,la)=v.brake(0,1.);let (rp,ra)=v.brake(1,1.);
            assert!((lp-rp)*sign>0.8&&(la-ra)*sign>0.);
            let bypass=modulator.request(&s,2.66,&p,ABS,false);
            for w in 0..4{assert_eq!(bypass.brake(w,0.76),(0.76,0.));}
        }
    }
}
