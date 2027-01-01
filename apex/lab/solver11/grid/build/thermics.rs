// Reduced thermal network for each contact. W, J/K, s and degrees C.
// Three equal-width strips are in wheel coordinates, left to right. Time
// histories follow one tyre. There is no circumferential sector or IR camera.
// See docs/Thermal10.md for the source data and limits of the estimates.
const HEAT_BAND:usize=20;
static mut THERMAL:[[[f32;HEAT_BAND];4];8]=[[[0.;HEAT_BAND];4];8];
#[no_mangle]pub unsafe extern "C" fn thermal_data()->*const f32{THERMAL.as_ptr().cast()}
#[no_mangle]pub extern "C" fn thermal_stride()->usize{HEAT_BAND}
#[derive(Clone,Copy,Default)]
struct ThermalState{
    // Left, centre, right, carcass, sealed gas, rim, rotor and pads.
    // Double precision keeps small bulk and gas energy increments.
    node:[f64;8],load:[f32;3],road_w:f32,
}
#[derive(Clone,Copy,Default)]
struct HeatInput {
    slip:f32,roll:f32,brake:f32,vertical:f32,foot:f32,speed:f32,air_speed:f32,
    gamma:f32,shear:f32,load:f32,radius:f32,
    film:f32,float:f32,road:f32,air:f32,moisture:f32,
}
impl ThermalState{
    fn warm()->Self {
        Self{node:[69.,69.,69.,58.,58.,57.,74.,64.],load:[1./3.;3],road_w:0.}
    }
    fn bands(gamma:f32,shear:f32,p_ratio:f32)->[f32;3]{
        // Positive gamma moves the wheel bottom right. A positive contact
        // force loads the opposite shoulder. Pressure redistributes load
        // between the centre and the pair of shoulders.
        let c=(0.428+0.55*(p_ratio-1.)).clamp(0.21,0.49);
        let lr=0.5*(1.-c);
        let tilt=(6.2*gamma-0.807*shear).clamp(-0.97,0.97);
        [lr*(1.-tilt),c,lr*(1.+tilt)]
    }
    fn tread(&self)->f32{
        self.load[0]*self.node[0] as f32+self.load[1]*self.node[1] as f32+self.load[2]*self.node[2] as f32
    }
    // Approximate effective thickness in the actively cycling rubber.
    // Holding geometry fixed within a time step means no latent source
    // from changing capacity. Removed tread leaves at its local temperature.
    fn capacities(fit:Fitment,r:f32,wear:f32,cold:f32)->[f64;8]{
        let tau=std::f32::consts::TAU;
        let width=fit.width;
        let area=tau*r*width*0.81;
        let skin=area*1110.*1710.*(0.00279*(1.-0.44*wear));
        let carcass=(6.28+10.2*(r-0.3)+14.6*(width-0.2)+7.1*(fit.sidewall-0.1))*1640.;
        // Approximate void as an elliptical ring. Gas mass is fixed by
        // the cold fill pressure at 20 C. Air cv at constant volume.
        let volume=tau*(r-fit.sidewall*0.48)*0.77*width*(fit.sidewall-0.014).max(0.038);
        let gas=718.*(cold+101.325)*1000.*volume/(287.05*293.15);
        let rim=(r-fit.sidewall+0.019).clamp(0.136,0.315);
        let metal=(5.2+rim*rim*(71.+32.*(width/0.24)))*895.;
        [skin/3.,skin/3.,skin/3.,carcass,gas,metal,fit.rotor_capacity(),525.*fit.diameter/0.33].map(|q|q as f64)
    }
    fn power(&self,fit:Fitment,h:HeatInput,wear:f32,pressure:f32)->([f32;8],[f32;3],f32,f32) {
        let t=self.node.map(|q|q as f32);
        let size=fit.width/0.24;
        let v=h.speed.abs().min(106.);
        let wind=h.air_speed.abs().min(120.);
        let air=0.60*wind+0.40*v;
        let wet=edge_fade(h.film/0.64);
        let touch=(h.load/540.).clamp(0.,1.)*(1.-h.float);
        let load=Self::bands(h.gamma,h.shear,pressure/(fit.cold_kpa+40.));
        // Heat partition. Hysteresis from rolling and vertical deflection
        // primarily heats the tyre. Sliding also heats and scours the road.
        let roll=h.roll;
        let power=h.slip;
        // Rounded fit on seconds 5 to 90 of the reference rig. The
        // pavement receives the complementary share. A 28% surface
        // share approximates the heat partition into two unlike media.
        let to_skin=(0.282-0.040*wet)*power+0.147*roll;
        let mut road=0.620*power+0.074*roll;
        let mut ambient=(0.065+0.040*wet)*power+0.075*roll;
        let mut q=[0.;8];
        q[3]=0.033*power+0.704*roll+h.vertical;
        // Rolling fraction in contact. Outside the patch each strip
        // convects to the air. Wetting adds a separate cooling path.
        let contact=touch*h.foot/(std::f32::consts::TAU*h.radius);
        let to_ground=touch*(1.8+0.315*v)*size*(h.foot/0.082).clamp(0.32,2.15);
        let to_air=((4.8+0.35*air)*(1.-contact)+wet*(8.1+0.51*v))*size;
        let to_belt=(60.+29.*wear)*size/3.;
        let spread=2.53*size;
        for i in 0..3{
            let down=to_ground*load[i]*(t[i]-h.road);
            let outside=to_air*(t[i]-h.air)/3.;
            let belt=to_belt*(t[i]-t[3]);
            let base=if i==1{0.34}else{0.33};
            q[i]=to_skin*(0.96*load[i]+0.04*base)-down-outside-belt;
            road+=down;ambient+=outside;q[3]+=belt;
        }
        // Every internal link debits exactly one of its two endpoints.
        let mut link=|a:usize,b:usize,g:f32|{
            let w=(t[a]-t[b])*g;
            q[a]-=w;q[b]+=w;
        };
        link(0,1,spread);
        link(2,1,spread);
        link(3,4,(4.9+0.083*v)*size);
        link(4,5,(2.85+0.064*v)*size);
        link(3,5,1.8*size);
        let scale=fit.diameter/0.33;
        link(6,5,3.0*scale);
        link(7,6,54.*scale);
        let convection=|x:f32,g:f32|(x-h.air)*g;
        let x=convection(t[3],(3.6+0.113*air)*size);
        let y=convection(t[5],(3.9+0.221*air)*scale);
        let z=convection(t[6],(11.+1.23*air.min(82.))*scale*(1.+0.30*h.moisture))+
            4.2e-9*scale*((t[6]+273.15).powi(4)-(h.air+273.15).powi(4));
        let pad=convection(t[7],4.7);
        q[3]-=x;q[5]-=y;
        q[6]+=0.89*h.brake-z;
        q[7]+=0.11*h.brake-pad;
        ambient+=x+y+z+pad;
        (q,load,road,ambient)
    }
    fn advance(&mut self,fit:Fitment,h:HeatInput,wear:f32,cold:f32,kpa:f32,dt:f32,report:&mut [f32;HEAT_BAND]){
        let c=Self::capacities(fit,h.radius,wear,cold);
        let (q,split,road,air)=self.power(fit,h,wear,kpa);
        self.road_w=road;
        self.load=split;
        let mut retained=0.;
        let mut clipped=0.;
        let limit=[245.,245.,245.,185.,175.,340.,1150.,1120.];
        for i in 0..8{
            let old=self.node[i];
            let candidate=old+(q[i] as f64)*(dt as f64)/c[i];
            let next=candidate.clamp(-25.,limit[i]);
            retained+=(next-old)*c[i];
            clipped+=(candidate-next)*c[i];
            self.node[i]=next;
        }
        let t=self.node.map(|q|q as f32);
        let total=h.slip+h.roll+h.brake+h.vertical;
        *report=[t[0],t[1],t[2],t[4],t[5],self.tread(),total,road,air,
            (retained/dt as f64) as f32,(clipped/dt as f64) as f32,
            split[0],split[1],split[2],h.vertical,h.roll,h.brake,h.slip,h.air_speed,h.film];
    }
    fn grip(&self,fit:Fitment,core:f32,uniform:f32)->f32{
        let optimum=if fit.race{86.}else if fit.sport{78.}else{68.};
        let spread=if fit.race{54.}else{60.};
        let avg=self.tread();
        let mut gain=0.;
        // Evaluate the nonlinear compound map per strip before summing
        // force. Retain the pressure-weighted aggregate in the old ABI.
        for i in 0..3{
            let temperature=uniform+(self.node[i] as f32-avg);
            let delta=((0.84*temperature+0.16*core-optimum)/spread).clamp(-2.,2.);
            let g=(1.-0.174*delta.powi(2)/(1.+0.22*delta.powi(2))).max(0.57);
            gain+=g*self.load[i];
        }
        gain
    }
}
impl CornerState {
    fn heat(&mut self,fit:Fitment,temp:&mut f32,h:HeatInput,surface:Footprint,out:&mut[f32;HEAT_BAND]){
        let pressure=self.kpa(fit);
        self.thermal.advance(fit,h,self.wear,fit.cold_kpa+self.inflation,pressure,DT,out);
        *temp=out[5];
        self.core=self.thermal.node[3] as f32;
        self.rotor=self.thermal.node[6] as f32;
        self.hot_pad=self.thermal.node[7] as f32;
        // Heat-damaged strips wear faster, weighted by their share of
        // contact. Suspended dust on the tread decays with road travel.
        let lost=|i:usize|self.thermal.load[i]*edge_fade((out[i]-103.)/52.);
        let abrasion=h.slip*(1.+lost(0)+lost(1)+lost(2)+0.45*surface.gravel);
        self.tire_work=(self.tire_work+DT*abrasion).min(1.0e9);
        let width=fit.width/0.24;
        self.wear=(self.test_wear+self.tire_work/(if fit.race{38.0e6}else{107.0e6}*width)).clamp(0.,1.);
        let throw=surface.gravel*0.114+surface.grass*0.049;
        self.pickup=(self.pickup+DT*h.speed.abs()*(throw*(1.-self.pickup)-(1.-surface.loose())*self.pickup*0.016)).clamp(0.,1.);
    }
}
// Laboratory-only homogeneous initial condition. No effect on the circuit.
// Brake temperatures are deliberately independent of the tyre conditioning.
#[no_mangle]pub unsafe extern "C" fn test_tyre_temperature(t:f32){
    if PAD.is_some() && t.is_finite()&&(-10.0..=148.).contains(&t){
        for w in 0..4{
            let s=&mut CORNER[0][w];
            s.core=t;
            s.thermal.node[0..6].fill(t as f64);
            DRIVE[0].surface[w]=t;
        }
    }
}
#[cfg(test)]
mod heat_checks{
    use super::*;
    fn running()->HeatInput{
        HeatInput{slip:1275.,roll:480.,brake:4230.,vertical:110.,foot:0.085,
            speed:25.,air_speed:27.,gamma:-0.028,shear:0.58,load:4100.,radius:0.344,
            film:0.3,float:0.02,road:37.,air:22.,moisture:0.41}
    }
    fn step(t:&mut ThermalState,h:HeatInput,w:f32,id:usize,dt:f32)->[f32;HEAT_BAND]{
        let fit=fitment(id,0);
        let mut z=[0.;HEAT_BAND];
        let k=(fit.cold_kpa+101.325)*(t.node[4] as f32+273.15)/293.15-101.325;
        t.advance(fit,h,w,fit.cold_kpa,k,dt,&mut z);
        z
    }
    #[test]fn no_creation_with_equal_temperature(){
        let mut s=ThermalState::warm();
        let h=HeatInput{slip:0.,roll:0.,brake:0.,vertical:0.,road:26.,air:26.,..running()};
        s.node.fill(26.);
        for model in 0..17{
            let log=step(&mut s,h,0.95,model,DT);
            assert_eq!(s.node,[26.;8]);
            assert_eq!(log[6..11],[0.;5]);
        }
    }
    #[test]fn balance_and_timestep_at_all_widths(){
        for id in 0..17{
            let mut a=ThermalState::warm();
            let mut b=a;
            for j in 0..1200{
                let h=HeatInput{brake:if j<407{62188.}else{0.},slip:if j<407{7950.}else{450.},..running()};
                let z=step(&mut a,h,0.3,id,DT);
                assert!((z[6]-z[7]-z[8]-z[9]-z[10]).abs()<0.05);
                assert!(z[10].abs()<0.01);
                assert!((z[11]+z[12]+z[13]-1.).abs()<2e-6);
                step(&mut b,h,0.3,id,DT*0.5);
                step(&mut b,h,0.3,id,DT*0.5);
            }
            for j in 0..8{
                assert!((a.node[j]-b.node[j]).abs()<0.04,"id {id} node {j}");
            }
        }
    }
    #[test]fn mirrored_steering_reverses_shoulder_heating(){
        for id in 0..17{
            let mut a=ThermalState::warm();let mut b=a;
            // Higher slip than a coasting corner. On a cold road, the
            // loaded zone can lose heat faster at low sliding power.
            let h=HeatInput{slip:8400.,..running()};
            for _ in 0..720{
                step(&mut a,h,0.,id,DT);
                step(&mut b,HeatInput{gamma:-h.gamma,shear:-h.shear,..h},0.,id,DT);
            }
            assert!(a.node[0]>a.node[2]+0.4);
            assert!((a.node[0]-b.node[2]).abs()<0.0001);
            assert!((a.tread()-b.tread()).abs()<0.0001);
            assert!((a.node[4]-b.node[4]).abs()<0.0001);
        }
    }
    #[test]fn rotor_heats_rim_before_gas(){
        let mut a=ThermalState::warm();a.node.fill(35.);
        let mut b=a;
        let h=HeatInput{air:35.,road:35.,slip:0.,vertical:0.,roll:0.,brake:0.,..running()};
        for j in 0..3600{
            step(&mut a,HeatInput{brake:if j<300{90600.}else{0.},..h},0.,15,DT);
            step(&mut b,h,0.,15,DT);
            if j==0{assert_eq!(&a.node[..6],&b.node[..6]);}
        }
        assert!(a.node[5]>a.node[4]&&a.node[4]>b.node[4]);
    }
    #[test]fn signed_pavement_exchange_and_lift(){
        let mut a=ThermalState::warm();a.node.fill(16.);
        let h=HeatInput{roll:0.,slip:0.,vertical:0.,brake:0.,road:45.,air:16.,..running()};
        let z=step(&mut a,h,0.,9,DT);
        assert!(z[7]<0.&&a.tread()>16.);
        let z=step(&mut a,HeatInput{load:0.,..h},0.,9,DT);
        assert_eq!(z[7],0.);
    }
    #[test]fn wet_wind_and_wear_make_distinct_histories(){
        let mut a=ThermalState::warm();
        let mut b=a;let mut c=a;let mut d=a;
        // Make the wear sensitivity a heating comparison, starting
        // in equilibrium to avoid mistaking faster cooling for heating.
        for x in [&mut a,&mut b,&mut c,&mut d]{x.node.fill(32.);}
        let h=HeatInput{slip:5350.,film:0.,air_speed:0.,air:23.,road:32.,..running()};
        for _ in 0..840{
            step(&mut a,h,0.,13,DT);
            step(&mut b,HeatInput{film:1.1,..h},0.,13,DT);
            step(&mut c,HeatInput{air_speed:43.,..h},0.,13,DT);
            step(&mut d,h,1.,13,DT);
        }
        assert!(b.tread()<a.tread()&&c.tread()<a.tread()&&d.tread()>a.tread());
    }
    #[test]fn worn_skin_also_cools_faster_when_unloaded(){
        let mut a=ThermalState::warm();let mut b=a;
        let h=HeatInput{slip:0.,brake:0.,load:0.,vertical:0.,roll:0.,..running()};
        for _ in 0..600{
            step(&mut a,h,0.,13,DT);
            step(&mut b,h,1.,13,DT);
        }
        assert!(b.tread()<a.tread()&&a.tread()<69.);
    }
    #[test]fn pressure_follows_gas_and_recovery_keeps_heat(){
        for id in 0..17{
            let f=fitment(id,0);
            let mut s=CornerState::start();
            let start=s.kpa(f);
            s.core+=14.;
            assert_eq!(start,s.kpa(f));
            s.thermal.node[4]+=10.;
            let change=s.kpa(f)-start;
            assert!((change-(f.cold_kpa+101.325)*10./293.15).abs()<0.0001);
            let node=s.thermal.node;
            s.recover();
            assert_eq!(s.thermal.node,node);
        }
    }
}
// Only the selected driver's tyre set is prepared. The service brake
// stays at its normal initial state. Changing a menu control must never
// grant a different tyre during a lap, including after vehicle recovery.
#[no_mangle]pub unsafe extern "C" fn tyre_preparation(mode:u32,wear:f32)->u32{
    if STEPS!=0||CLOCK!=0.||mode>2||!wear.is_finite()||!(0.0..=1.0).contains(&wear){return 0;}
    let t=ATMOSPHERE.air as f64;
    let profile=match mode{
        1=>[t,t,t,t,t,t],
        2=>[112.,112.,112.,84.,73.,65.],
        _=>[69.,69.,69.,58.,58.,57.]
    };
    for w in 0..4{
        let s=&mut CORNER[0][w];
        s.thermal.node[..6].copy_from_slice(&profile);
        s.thermal.load=[1./3.;3];
        s.core=profile[3] as f32;
        s.wear=wear;
        s.test_wear=wear;
        s.tire_work=0.;
        let tread=profile[0] as f32;
        DRIVE[0].surface[w]=tread;
        CORNER_LOG[0][w][0]=s.core;
        CORNER_LOG[0][w][8]=s.wear;
        THERMAL[0][w][..6].copy_from_slice(&[tread,tread,tread,profile[4] as f32,profile[5] as f32,tread]);
    }
    CARS[0].heat=profile[0] as f32;
    1
}

// Instrument values during the countdown precede the first contact
// calculation. Fill only known state. Loads and work remain zero.
#[no_mangle]
pub unsafe extern "C" fn grid_readings(model:usize)->u32{
    if model>=FLEET||STEPS!=0||CLOCK!=0.{return 0;}
    for w in 0..4{
        let slot=&mut CORNER_LOG[0][w];
        let s=CORNER[0][w];
        slot[0]=s.core;
        slot[1]=s.kpa(fitment(model,w));
        slot[3]=s.rotor;
        slot[4]=s.hot_pad;
        slot[5]=1.;
        slot[8]=s.wear;
        slot[9]=s.pickup;
        TRACE_DATA[0][w][3]=ATMOSPHERE.road;
    }
    1
}
#[cfg(test)]
mod grid_instruments{
    use super::*;
    #[test]fn sensors_before_first_contact(){
        unsafe {
            let state=(STEPS,CLOCK,CORNER[0],THERMAL[0],CORNER_LOG[0],TRACE_DATA[0],DRIVE[0],CARS[0],ATMOSPHERE);
            STEPS=0;CLOCK=0.;CORNER[0]=[CornerState::start();4];ATMOSPHERE.air=13.;ATMOSPHERE.road=15.;
            assert_eq!(tyre_preparation(1,0.9),1);
            assert_eq!(grid_readings(FLEET),0);
            for car in 0..FLEET{
                assert_eq!(grid_readings(car),1);
                for w in 0..4{
                    let r=CORNER_LOG[0][w];
                    assert_eq!((r[0],r[3],r[4],r[8]),(13.,74.,64.,0.9));
                    assert_eq!(r[1],CORNER[0][w].kpa(fitment(car,w)));
                    assert_eq!(TRACE_DATA[0][w][3],15.);
                }
            }
            STEPS=1;
            assert_eq!(grid_readings(0),0);
            (STEPS,CLOCK,CORNER[0],THERMAL[0],CORNER_LOG[0],TRACE_DATA[0],DRIVE[0],CARS[0],ATMOSPHERE)=state;
        }
    }
}
