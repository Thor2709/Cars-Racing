// Axle coupling in SI. Inputs are wheel speeds in rad/s, torque in Nm.
// A mechanical ramps-and-plates estimate can only remove relative
// motion. The commanded electronic clutch is also passive. It changes
// clamping force rather than injecting an arbitrary yaw moment.
#[derive(Clone,Copy)]
struct Differential{ preload:f32, power:f32, coast:f32, active:bool }
fn rear_pack(id:usize)->Option<Differential>{
    // Effective locking fraction = 2 * clutch torque / input torque.
    // Optional period LSD selected on the late 930. The Aston e-diff
    // control law is an estimate and uses no information about the line.
    let [preload,power,coast]=match id{
        8=>[21.,0.40,0.23],
        9=>[25.,0.40,0.27],
        11=>[24.,0.38,0.18],
        12=>[19.,0.36,0.22],
        13=>[3.5,0.71,0.19],
        16=>[22.,0.40,0.20],
        0..=7=>[13.,0.335,0.118],
        _=>return None
    };
    Some(Differential{preload,power,coast,active:id==13})
}
impl Differential {
    fn transfer(self,angular_gap:f32,expected:f32,drive:f32,retard:f32,inv_i:f32,side:f32,v:f32)->f32{
        let base=0.5*(drive.abs()*self.power+retard.abs()*self.coast);
        let smart=if self.active{
            let excess=(angular_gap-expected).abs();
            let turn=expected.abs();
            let clip=edge_fade((side.abs()/v.abs().max(4.)-0.055)/0.16);
            // Release on ordinary turn-in, close for a spinning inside
            // tyre. Limit correction if large sideslip calls for recovery.
            (0.18/(1.+turn)+0.82*edge_fade((excess-0.36)/3.1))*(1.-0.57*clip)
        }else{1.};
        let limit=self.preload+base*smart;
        let friction=limit*angular_gap/(angular_gap.abs()+1.95);
        let catch=angular_gap.abs()/(DT*inv_i.max(0.001));
        clamp(friction,catch*0.82)
    }
}
#[derive(Clone,Copy,Default)]
struct DifferentialForce{
    road:[f32;4], motor_drag:f32,clutch:f32,dissipation:f32
}
// Convert transmission pull to torques at the axle. Use equivalent wheel
// inertia and split *torque*, so the smaller wheel does not take more work.
fn driveline(id:usize,s:&State,drive:f32,split:f32,retard:f32)->DifferentialForce{
    let mut out=DifferentialForce{motor_drag:retard,..Default::default()};
    let d=DIMS[id];
    for axle in 0..2{
        let i=axle*2;let j=i+1;
        let r=d[3+i];let b=d[3+j];
        let fraction=if i==0{split}else{1.-split};
        let lever=(r+b)*0.5*fraction;
        let propulsion=drive*lever;
        let drag=retard*lever;
        let common=0.5*(propulsion-drag);
        if i==2{
            if let Some(pack)=rear_pack(id){
                let inv_i=1./(fitment(id,i).wheel_mass(r)*r*r)+1./(fitment(id,j).wheel_mass(b)*b*b);
                let gap=s.spin[i]-s.spin[j];
                let expected=s.yaw*d[2]*2./(r+b);
                out.clutch=pack.transfer(gap,expected,propulsion,drag,inv_i,s.side,s.v);
                // Subtract the change in differential kinetic energy due
                // to the impulse itself when computing dissipated power.
                out.dissipation=out.clutch*(gap-0.5*out.clutch*inv_i*DT);
            }
        }
        out.road[i]=(common-out.clutch)/r;
        out.road[j]=(common+out.clutch)/b;
    }
    out
}
fn engine_overrun(car:&Variant,shaft:&Shaft,s:&State,motor:&Drive)->f32{
    // Drag vanishes as the car drops to clutch disengagement speed.
    // Loaded manual and locked automatic transmissions provide more
    // overrun braking than a slipping converter.
    let idle=edge_fade((shaft.rpm-car.idle-35.)/(car.idle*0.54));
    let converter=if car.converter&&s.gear<=2.{0.57}else{1.};
    let load=(shaft.ratio/3.5).clamp(0.25,2.5)*s.rev*clamp(s.v/1.45,1.);
    (1.-motor.pedal)*car.mass*car.coast*9.81*load*converter*idle*shaft.engaged
}
static mut AXLES:[[f32;8];8]=[[0.;8];8];
// FL, FR, RL, RR net drive demand N, engine drag N, axle clutch Nm,
// differential heat W, total contact patch rolling resistance N.
#[no_mangle]pub unsafe extern "C" fn axle_data()->*const f32{AXLES.as_ptr().cast()}
#[cfg(test)]
mod drivetrain_tests{
    use super::*;
    #[test]
    fn differential_passivity_and_balance(){
        for id in 0..FLEET{
            let d=DIMS[id];
            for delta in [-401.,-29.,-1.,-0.21,0.,0.21,1.,29.,401.]{
                for gas in [-5200.,0.,16000.]{
                    let mut s=State{v:19.,..Default::default()};
                    s.spin[2]=45.+delta;s.spin[3]=45.;
                    let out=driveline(id,&s,gas,0.2,83.);
                    let torque=out.road[2]*d[5]+out.road[3]*d[6];
                    assert!((torque-0.4*(gas-83.)*(d[5]+d[6])).abs()<0.002);
                    assert!(out.dissipation>=0.);
                    if rear_pack(id).is_none()||delta==0.{assert_eq!(out.clutch,0.);}
                    else{assert!(out.clutch*delta>0.);}
                }
            }
        }
    }
    #[test]
    fn controlled_clutch_relaxes_in_steady_turn(){
        let pack=rear_pack(13).unwrap();
        let f=|gap|pack.transfer(3.,gap,2400.,0.,1.42,0.,21.);
        assert!(f(3.)>0.&&f(3.)<0.5*f(0.))
    }
}
