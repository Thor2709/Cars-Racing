// Geometry comes from the model studies. Pressures, stiffness, heat capacities,
// wheel inertia, hydraulic leverage and the fictional cars are development estimates.
// All arrays and memories use FL, FR, RL, RR. Wheel forces are in newtons.
#[derive(Clone, Copy)]
struct Fitment {
    axle_id:u8,
    width: f32, sidewall: f32, diameter: f32, cold_kpa: f32,
    brake_share: f32, compound: f32, sport: bool, race: bool, period:bool,
}
// Front/rear tread width, section height, rotor OD, gauge pressure, nominal front
// static brake proportion, relative casing stiffness at the reference size.
// The lower section on production tyres accounts for much of their extra stiffness.
const EQUIPMENT: [[f32;10];FLEET] = [
    [266.,293.,101.,103.,370.,356.,211.,207.,0.616,1.13],
    [248.,266.,124.,130.,350.,330.,214.,215.,0.625,1.23],
    [258.,282.,98.,107.,365.,342.,206.,206.,0.613,1.12],
    [252.,395.,110.,199.,340.,326.,223.,190.,0.634,1.15],
    [315.,340.,124.,127.,373.,360.,190.,190.,0.613,1.20],
    [229.,265.,108.,112.,330.,318.,215.,237.,0.603,1.17],
    [218.,236.,135.,132.,345.,319.,214.,216.,0.620,1.25],
    [290.,315.,109.,113.,358.,358.,202.,202.,0.610,1.19],
    [225.,245.,112.5,110.25,304.,299.,250.,250.,0.642,1.03],
    [205.,245.,112.75,110.25,304.,309.,207.,300.,0.585,1.03],
    [185.,185.,148.,148.,292.,274.,201.,214.,0.660,0.978],
    [255.,255.,153.,153.,292.,274.,221.,241.,0.667,1.024],
    [235.,275.,94.,96.25,355.,330.,230.,250.,0.622,1.064],
    [275.,325.,96.25,97.5,400.,360.,230.,245.,0.635,1.097],
    [245.,275.,110.25,110.,348.,345.,240.,260.,0.659,1.02],
    [235.,235.,94.,94.,330.,330.,240.,240.,0.666,1.039],
    [245.,275.,98.,96.25,355.,360.,248.,248.,0.650,1.055],
];
fn fitment(i:usize,w:usize)->Fitment {
    let q=EQUIPMENT[i];let a=w/2;
    Fitment { axle_id:(2*i+a)as u8,width:q[a]*0.001, sidewall:q[2+a]*0.001, diameter:q[4+a]*0.001,
        cold_kpa:q[6+a],brake_share:q[8],compound:q[9],sport:i<8||i==12||i==13,
        race:i<8,period:i==10||i==11 }
}
impl Fitment{
    fn wheel_mass(self,radius:f32)->f32 {
        // Equivalent I / r² from a rim, a tread band and the brake hat.
        (2.8+17.5*self.width+12.8*radius+5.4*(self.diameter-0.3)+
           4.2*self.sidewall).clamp(8.6,21.)
    }
    fn suspension_mass(self,radius:f32)->f32 {
        (5.6+20.*self.width+74.*self.diameter+18.*radius+9.*self.sidewall).clamp(27.,62.)
    }
    fn radial_rate(self,pressure:f32)->f32 {
        // N/m, tyre at the hub. Pressure in kPa gauge.
        (self.axle().radial
        *(pressure/230.).powf(0.42)).clamp(145000.,353000.)
    }
    fn rotor_capacity(self)->f32 {
        // Vented effective iron mass x heat capacity in J/K.
        self.axle().rotor
    }
}
#[derive(Clone,Copy,Default)]
struct CornerState {
    thermal:ThermalState,
    inflation:f32,test_wear:f32,core:f32,rotor:f32,hot_pad:f32, wear:f32, pickup:f32,
    elastic:f32, dissipated:f32,
    eps_x:f32, eps_y:f32, slip_angle:f32, trail:f32,
    hydraulic:f32, line:f32, abs_target:f32, tc_open:f32, last_v:f32, decel:f32,
    fresh:bool, valve:f32, brake_hold:f32,drive_hold:f32, tire_work:f32,
}
impl CornerState{
    fn start()->Self{
        Self{thermal:ThermalState::warm(),core:58.,rotor:74.,hot_pad:64.,abs_target:1.,tc_open:1.,fresh:true,..Default::default()}
    }
    fn recover(&mut self){
        *self=Self{thermal:self.thermal,inflation:self.inflation,test_wear:self.test_wear,core:self.core,rotor:self.rotor,hot_pad:self.hot_pad,tire_work:self.tire_work,wear:self.wear,pickup:self.pickup,..Self::start()}
    }
    fn kpa(&self,e:Fitment)->f32 {
        // Fixed effective cavity volume, absolute kelvin and absolute pressure.
        ((e.cold_kpa+self.inflation+101.325)*(273.15+self.thermal.node[4] as f32)/293.15-101.325).clamp(120.,465.)
    }
}
#[derive(Clone,Copy)]
struct Conditions { moisture:f32, road:f32, air:f32 }
const BASE_AIR:Conditions=Conditions{moisture:0.,road:32.,air:20.};
static mut ATMOSPHERE:Conditions=BASE_AIR;
static mut CORNER:[[CornerState;4];8]=unsafe{std::mem::zeroed()};
// Additional ABI independent of State, Shaft, Drive and Contact.
// core C, pressure kPa gauge, friction work W, rotor C, pad C, fade factor,
// hydraulic MPa, valve (-1 dump, 0 hold, 1 build), tread loss fraction,
// rubber/grit pickup, pneumatic trail m, wheel Mz Nm, longitudinal strain,
// equivalent slip angle rad, Fmax X/Y N, wheel slip speed X/Y m/s,
// kerb fraction, grass fraction, gravel fraction, surface mm, rolling N,
// incident tyre damping W, lateral relaxation m, cornering N/rad,
// wear energy J, estimated hub speed m/s, brake heat W, normal stiffness N/m.
const CORNER_SIZE:usize=30;
static mut CORNER_LOG:[[[f32;CORNER_SIZE];4];8]=[[[0.;CORNER_SIZE];4];8];
#[no_mangle] pub unsafe extern "C" fn corner_data()->*const f32{CORNER_LOG.as_ptr().cast()}
#[no_mangle] pub extern "C" fn corner_stride()->usize{CORNER_SIZE}
#[no_mangle] pub unsafe extern "C" fn track_conditions(moisture:f32,road:f32,air:f32){
    if moisture.is_finite()&&road.is_finite()&&air.is_finite(){
        let changed=ATMOSPHERE.moisture!=moisture.clamp(0.,1.);
        if changed{invalidate_map();}
        ATMOSPHERE=Conditions{moisture:moisture.clamp(0.,1.), road:road.clamp(0.,64.),air:air.clamp(-10.,48.)};
        if changed {prepare_flow();}
        if LEN>0. {speeds(LEN);}
    }
}

// Cold gauge pressure adjustment in kPa. The vehicle and the unladen
// reference stay unchanged when the player changes this control.
#[no_mangle]
pub unsafe extern "C" fn pressure_setup(front:f32,rear:f32){
    if front.is_finite()&&rear.is_finite(){
        for (i,corner) in CORNER[0].iter_mut().enumerate(){
            corner.inflation=if i<2 {front}else{rear}.clamp(-32.,32.);
        }
    }
}
#[no_mangle]
pub extern "C" fn reference_pressure(model:usize,w:usize)->f32{
    if model>=FLEET||w>=4{0.}else{fitment(model,w).cold_kpa}
}
// A car's wheel dimensions remain fixed for one executable. Evaluate
// size-dependent powers once per axle on this target using this target's
// f32 library. No rounding to a table or interpolation of dynamic loads.
#[derive(Clone,Copy)]
struct SectionData{
    spec:Fitment, section:TyreSection, radial:f32, rotor:f32,
    flex_den:f32, flex_scale:f32, response:f32,
}
impl SectionData{
    fn new(f:Fitment)->Self{
        let d=f.width/0.205;
        let profile=0.13325/f.sidewall;
        Self{spec:f,section:TyreSection::of(f),
          radial:195000.*d.powf(0.41)*profile.powf(0.31),
          rotor:485.*(8.35*(f.diameter/0.33).powf(2.65)).clamp(4.,16.5),
          flex_den:d.powf(0.52),flex_scale:d.powf(0.48),
          response:f.compound*d.powf(0.46)*profile.powf(0.48)}
    }
}
impl Fitment{
    #[inline]
    fn axle(self)->SectionData{
        static FIXED:std::sync::OnceLock<[SectionData;2*FLEET]>=std::sync::OnceLock::new();
        let all=FIXED.get_or_init(||std::array::from_fn(|i|SectionData::new(fitment(i/2,2*(i%2)))));
        let d=all[self.axle_id as usize];let f=d.spec;
        // A rig may override one or more dimensions after choosing the car.
        if f.width==self.width&&f.sidewall==self.sidewall&&f.diameter==self.diameter
            &&f.compound==self.compound&&f.period==self.period {d}
        else{SectionData::new(self)}
    }
}
#[cfg(test)]
mod axle_constants{
    use super::*;
    #[test]fn independently_evaluated_dimensions(){
        for i in 0..FLEET{
            for j in 0..4{
                let mut f=fitment(i,j);
                for q in 0..3{
                    if q==1{f.width*=1.013;}
                    if q==2{f.diameter+=0.01;f.period = !f.period;}
                    let d=f.axle();let b=SectionData::new(f);
                    assert_eq!([d.radial,d.rotor,d.flex_den,d.flex_scale,d.response,d.section.design],
                       [b.radial,b.rotor,b.flex_den,b.flex_scale,b.response,b.section.design]);
                }
            }
        }
    }
}
