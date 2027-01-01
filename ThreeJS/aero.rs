// Effective area coefficients (m²), front and rear axle forces (N).
// All ride and yaw derivatives are estimates. The nominal zero-yaw
// specification is held at reference ride height and 1.225 kg/m³.
// AIR preserves the original four-value view for existing gauges.
#[derive(Default,Clone,Copy)]
struct Aero{travel:f32,raising:bool}
static mut LIDS:[Aero;8]=[Aero{travel:0.,raising:false};8];
static mut AIR:[[f32;4];8]=[[0.;4];8];
// Lateral body force, yaw moment, dynamic pressure, yaw of relative flow,
// front and rear platform loss, wake drag credit, local density.
static mut FLOW:[[f32;8];8]=[[0.;8];8];
#[no_mangle]pub unsafe extern "C" fn aero_data()->*mut f32 {AIR.as_mut_ptr().cast()}
#[no_mangle]pub unsafe extern "C" fn flow_data()->*const f32 {FLOW.as_ptr().cast()}
impl Aero{

    fn act(&mut self, speed: f32) -> f32 {
        // Separate thresholds keep the ram from chattering under a brief lift.
        if speed > 120.0 / 3.6 {
            self.raising = true;
        } else if speed < 60.0 / 3.6 {
            self.raising = false;
        }
        self.travel =
            (self.travel + if self.raising { DT / 1.26 } else { -DT / 1.54 }).clamp(0., 1.);
        self.travel * self.travel * (3. - 2. * self.travel)
    }

    #[cfg(test)]
    fn sample(&mut self,id:usize,s:&State,tow:f32)->[f32;4]{
        self.map(id,s,tow,BASE_AIR).0
    }
    fn map(&mut self,id:usize,s:&State,tow:f32,weather:Conditions)->([f32;4],[f32;8]){
        let wing=if id==5{self.act(s.v)}else{0.};
        let spec=factory(id);
        let (area,front,back)=if let Some(v)=spec{
            (v.cd_area,v.aero_f,v.aero_r)
        }else{
            let cd=[0.68,0.92,0.81,0.89,0.71,0.594,0.95,0.70][id];
            let cl=[1.05,0.65,1.23,0.43,1.65,0.382,0.36,1.55][id];
            let b=[0.414,0.438,0.392,0.463,0.478,0.485,0.46,0.418][id];
            (cd+0.042*wing,cl*b,cl*(1.-b))
        };
        let race=spec.is_none();
        let rig=DIMS[id];
        let wb=rig[0];
        let balance=spec.map_or(0.5,|car|car.balance);
        let density=1.225*293.15/(273.15+weather.air);
        let q=0.5*density*(s.v*s.v+s.side*s.side);
        let beta=s.side.atan2(s.v.abs().max(0.001));
        let cross=beta.sin();let skew=cross*cross;
        let wake=tow.clamp(0.,0.29);
        let reverse=if s.v<0.{0.24}else{1.};
        let yf=1.-0.45*skew;
        // Nose rise increases front clearance. The high compression
        // shoulder models flow separation when the underfloor is choked.
        let front_travel=s.heave-s.pitch*wb*(1.-balance);
        let rear_travel=s.heave+s.pitch*wb*balance;
        let sensitivity=if race{1.}else{0.39};
        let flatness=1.-0.084*edge_fade((s.roll.abs()-0.012)/0.085);
        let influence=|travel:f32,forward:bool|{
            let high=edge_fade((-travel-0.004)/0.079);
            let low=edge_fade((travel-0.045)/0.049);
            let close=clamp(travel,0.036)*if forward{1.62}else{1.18};
            1.+sensitivity*(close-0.22*high-0.37*low)
        };
        let front_factor=influence(front_travel,true)*flatness*yf*(1.-wake*0.92);
        let rear_factor=influence(rear_travel,false)*flatness*yf*(1.-wake*0.51);
        let pitch_trim=clamp(s.pitch,0.065)*(if race{0.42}else{0.18});
        let down_front=q*((front*front_factor*reverse)-pitch_trim);
        let down_rear=q*((back*rear_factor+0.218*wing*yf*(1.-wake*0.50))*reverse+pitch_trim);
        let pitch_drag=0.011*edge_fade((s.pitch.abs()-0.012)/0.083);
        let longitudinal=(area+0.47*skew+pitch_drag)*(1.-wake);
        let drag=q*longitudinal*beta.cos().max(0.);
        let side_area=rig[7]*rig[8]*if race{0.188}else{0.165};
        let side= -q*side_area*cross*(1.-0.42*wake);
        let arm=wb*if id==9{-0.078}else if race{-0.161}else{-0.115};
        let yaw=arm*side-0.125*density*s.v.abs()*side_area*wb*wb*s.yaw;
        ([wing,drag,down_front,down_rear],[side,yaw,q,beta,front_factor,rear_factor,q*area*wake,density])
    }
}
#[cfg(test)]
mod air_checks{
    use super::*;
    #[test]fn yaw_symmetry_and_drag_work(){
        for id in 0..FLEET{
            for speed in [-9.,0.,12.,50.,96.]{
                let test=|lat|Aero::default().map(id,&State{v:speed,side:lat,..Default::default()},0.,BASE_AIR);
                let (a,aa)=test(-6.);let (b,bb)=test(6.);
                assert_eq!(a,b);
                assert_eq!(aa[0],-bb[0]);assert_eq!(aa[1],-bb[1]);
                assert!(bb[0]*6.-a[1]*speed.abs()<=0.);
            }
        }
    }
    #[test]fn wake_changes_balance_and_ride_changes_force(){
        let mut a=Aero::default();
        let state=State{v:60.,..Default::default()};
        let plain=a.sample(4,&state,0.);
        let low=a.sample(4,&State{heave:0.101,..state},0.);
        let wake=a.sample(4,&state,0.2);
        assert!(low[2]<plain[2]&&low[3]<plain[3]);
        assert!(wake[2]/plain[2]<wake[3]/plain[3]);
    }
}
#[cfg(test)]
mod aerodynamic_tests {
    use super::*;
    #[test]
    fn ram_is_stable_at_threshold() {
        let mut a = Aero::default();
        for _ in 0..300 {
            assert_eq!(a.act(31.), 0.);
        }
        for _ in 0..200 {
            a.act(35.);
        }
        for _ in 0..300 {
            assert_eq!(a.act(28.), 1.);
        }
        for _ in 0..200 {
            a.act(14.);
        }
        assert_eq!(a.act(19.), 0.);
    }
    #[test]
    fn deployment_changes_only_rear_load_and_drag_at_fixed_speed() {
        let s = State {
            v: 30.,
            ..Default::default()
        };
        let a = Aero::default().sample(5, &s, 0.);
        let b = Aero {
            travel: 1.,
            raising: true,
        }
        .sample(5, &s, 0.);
        assert_eq!(a[0], 0.);
        assert_eq!(b[0], 1.);
        assert!(a[1] < b[1] && a[3] < b[3]);
        assert_eq!(a[2], b[2]);
    }
    #[test]
    fn pressure_and_slipstream() {
        let v = |x: f32| State {
            v: x,
            ..Default::default()
        };
        let mut a = Aero::default();
        for id in [0usize, 1, 2, 3, 4, 6, 7] {
            let low = a.sample(id, &v(20.), 0.);
            let high = a.sample(id, &v(40.), 0.);
            let wake = a.sample(id, &v(40.), 0.15);
            for j in 1..4 {
                assert_eq!(low[j] * 4.0, high[j]);
                assert!(wake[j] < high[j]);
            }
        }
    }
}
