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
    #[cfg(test)]
    fn map(&mut self,id:usize,s:&State,tow:f32,weather:Conditions)->([f32;4],[f32;8]){
        let (a,b,_)=self.loads(id,s,tow,weather,[0.;2],&mut Passage::default());
        (a,b)
    }
    fn loads(&mut self,id:usize,s:&State,tow:f32,weather:Conditions,local:[f32;2],
             history:&mut Passage)->([f32;4],[f32;8],[f32;12]){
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
        let p=&PROFILE[id];
        let density=1.225*293.15/(273.15+weather.air);
        let delayed=history.rear(local[1],s.v,wb);
        let vx=s.v-local[0];
        let vy=s.side-0.5*(local[1]+delayed);
        let q=0.5*density*(vx*vx+vy*vy);
        let beta=vy.atan2(vx.abs().max(0.00001));
        let (cross,along)=beta.sin_cos();let skew=cross*cross;
        // Displace the wake out of the following lane in a crosswind.
        let wake=tow.clamp(0.,0.29)/(1.+2.8*skew+0.03*local[1].abs());
        let reverse=if vx<0.{0.24}else{1.};
        let yf=(1.-0.94*skew).max(0.);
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
        // Hold the rated CdA when level in calm air. Incremental induced
        // drag about this datum responds to axle load and platform attitude.
        // The finite-span approximation is only a first-order sensitivity.
        let reference=front+back+0.218*wing;
        let current=(down_front+down_rear)/q.max(0.01);
        let induced=clamp((current.powi(2)-reference.powi(2))/
            (std::f32::consts::PI*rig[8].powi(2)*0.74),0.095);
        let projected_area=projected(p,beta);
        let yaw_drag=0.113*(projected_area-p[0]).max(0.)*cross.abs()+0.17*skew;
        let longitudinal=(area+yaw_drag+pitch_drag+induced)*(1.-wake);
        let drag=q*longitudinal*along.max(0.);
        let drag_signed=drag*vx.signum();
        // Two stations. A common pressure centre partitions the force.
        // Relative flow at each station includes yaw rate. Opposite force
        // couples therefore damp yaw even without a lateral translation.
        let mid=(0.5-balance)*wb;
        let span=p[10].sqrt();
        let (xf,xr)=(mid+span,mid-span);
        let broad=edge_fade((cross.abs()-0.50)/0.50);
        let sign=if vx<0.{-1.}else{1.};
        let offset=wb*side_law(cross,p).1*sign-p[9]*broad;
        let fraction=(0.5+0.5*offset/span).clamp(0.08,0.92);
        let station=|x:f32,w:f32|{
            let lat=s.side+x*s.yaw-w;
            let square=vx*vx+lat*lat;
            let cs=side_law(lat/square.sqrt().max(0.0001),p).0;
            -0.5*density*square*cs*(1.-0.42*wake)
        };
        let syf=fraction*station(xf,local[1]);
        let syr=(1.-fraction)*station(xr,delayed);
        let side=syf+syr;
        let yaw=xf*syf+xr*syr;
        // Wheel-height force would incorrectly credit aero as tyre shear.
        // Pass the resultant at its estimated pressure height to ride_step.
        let roll=-side*p[8];
        let drag_height=p[11]*0.78;
        ([wing,drag,down_front,down_rear],
          [side,yaw,q,beta,front_factor,rear_factor,q*area*wake,density],
          [local[0],local[1],delayed,vx,vy,drag_signed,roll,drag_height,
           syf,syr,projected_area,induced*q])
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
