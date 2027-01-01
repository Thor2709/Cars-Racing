// One single-threaded WASM instance. Distances in metres, time in seconds.
#![allow(static_mut_refs)]
include!("impulse.rs");
include!("patch.rs");
include!("suspension.rs");
include!("fitment.rs");
include!("pavement.rs");
include!("water.rs");
include!("drainage.rs");
include!("texture.rs");
include!("testpad.rs");
include!("roadload.rs");
include!("driveline.rs");
include!("brakes.rs");
include!("stability.rs");
include!("cylinder.rs");
include!("breeze.rs");
include!("ride.rs");
include!("tread.rs");
include!("controls.rs");
include!("roadcars.rs");
include!("powertrain.rs");
include!("telemetry.rs");
const N: usize = 4096;
const DT: f32 = 1. / 120.;
#[derive(Clone, Copy, Default)]
#[repr(C)]
pub struct State {
    s: f32,
    lane: f32,
    v: f32,
    side: f32,
    heading: f32,
    yaw: f32,
    steer: f32,
    ax: f32,
    ay: f32,
    roll: f32,
    pitch: f32,
    heave: f32,
    heat: f32,
    grip: f32,
    brake: f32,
    gear: f32,
    finish: f32,
    rev: f32,
    travel: [f32; 4],
    rate: [f32; 4],
    spin: [f32; 4],
    angle: [f32; 4],
}
static mut CARS: [State; 8] = unsafe { std::mem::zeroed() };
include!("tarmac.rs");
include!("aero.rs");
include!("pickup.rs");
include!("racecontrol.rs");
include!("runoff.rs");
static mut LIMIT: [f32; N] = [0.; N];
static mut LEN: f32 = 0.;
static mut CLOCK: f32 = 0.;
static mut DRIVER_MARGIN: f32 = 1.;
#[no_mangle]
pub unsafe extern "C" fn states() -> *mut State {
    CARS.as_mut_ptr()
}
#[no_mangle]
pub unsafe extern "C" fn reset(len: f32) {
    LEN = len;
    CLOCK = 0.;
    DRIVER_MARGIN = 1.;
    ATMOSPHERE=BASE_AIR;
    PAD=None;
    reset_officials();
    clear_traces();
    invalidate_map();
    PASS.fill(Passing::default());
    INPUT = Human::default();
    HANDBRAKE=false;
    for i in 0..8 {
        STABILITY_BRAKE[i]=0.;
        MODULATOR[i]=YawControl::default();
        VECTOR_DATA[i]=[0.;8];
        SURFACE_DATA[i]=[[0.;8];4];
        CYLINDERS[i]=[Cylinder::default();4];
        SHOCK_LOG[i]=[[0.;SHOCK_STRIDE];4];
        CORNER[i]=[CornerState::start();4];
        CORNER_LOG[i]=[[0.;CORNER_SIZE];4];
        DRIVE[i] = Drive::fresh();
        PATCH[i] = [Contact::default(); 4];
        ENERGY[i]=[[0.;8];4];
        SHAFT[i] = Shaft::default();
        AIR[i] = [0.; 4];
        FLOW[i] = [0.; 8];
        GUST[i] = [0.;12];WAKE[i]=Passage::default();
        FILM[i] = [0.; 4];
        LIDS[i] = Aero::default();
        CARS[i] = State {
            s: -60.8 + i as f32 * 8.,
            lane: [2.59, -3.24][i % 2],
            heat: 69.,
            gear: 1.,
            ..Default::default()
        }
    }
    speeds(len);
}
unsafe fn idx(s: f32) -> usize {
    ((s * N as f32 / LEN).floor() as i32 & 4095) as usize
}
fn clamp(a: f32, l: f32) -> f32 {
    a.clamp(-l, l)
}
#[no_mangle]
pub unsafe extern "C" fn tick(
    throttle: f32,
    brake: f32,
    steering: f32,
    auto: i32,
    selected: usize,
    boost: f32,
) -> f32 {
    STEPS += 1;
    DRIVER_MARGIN = factory(grid_id(selected, 0)).map_or(1., Variant::speed_margin);
    CLOCK = STEPS as f32 / 120.;
    let prev = CARS;
    battle(&prev,auto==0);
    for i in 0..8 {
        let c = &mut CARS[i];
        if c.finish > 0. {
            if CLOCK - c.finish < 3.5 {
                c.s += DT * c.v;
                c.v = (c.v - 3.7 * DT).max(0.);
                for k in 0..4 {
                    c.angle[k] = (c.angle[k] + c.spin[k] * DT) % std::f32::consts::TAU;
                }
            }
            continue;
        }
        let model = grid_id(selected, i);
        let rig = DIMS[model];
        let spec = factory(model);
        let dyno = &mut DRIVE[i];
        let ai = i != 0 || auto != 0 || c.finish > 0.;
        let ix = idx(c.s);
        let r = road_at(c.s);
        let (bank, k, v) = (local_bank(c.s, &r, c.lane), r[4], c.v);
        let (wanted, ai_gas, ai_brake, tow, limit) = plan(
            c,
            &prev,
            i,
            ai,
            &rig,
            selected,
            auto == 0,
            &r,
            spec.map_or(1., Variant::speed_margin) * if i == 0 { 1. } else { CONFIG.field },
        );
        let reversing = !ai && INPUT.reverse;
        // Changing gear against the direction of travel requires braking.
        // Do not apply a phantom pedal when a coast becomes a spin.
        let oppose = if reversing { v > 0.25 } else { v < -0.22 };
        let shift_brake=oppose && (reversing || throttle>0.015 || c.gear<0.);
        let hand=!ai&&HANDBRAKE;
        let aids=if ai{7}else{CONFIG.aids};
        let throttle_scale=MODULATOR[i].trim(c,aids,hand,rig[0]);
        let gas = if oppose {
            0.
        } else if ai {
            ai_gas
        } else {
            throttle.clamp(0., 1.)
        };
        let gas=gas*throttle_scale;
        let stop = if ai {
            ai_brake
        } else {
            INPUT.pressure(CONFIG, if shift_brake { 1. } else { brake })
        };
        c.brake = stop;
        let dsample = LEN / N as f32;
        let z = ground_at(c.s, &r, c.lane);
        let zt = |i: usize| ground_at(i as f32 * dsample, &ROAD[i], c.lane);
        let ph = zt((ix + 6) % N);
        let mh = zt((ix + N - 6) % N);
        let slope = (ph - mh) / (12. * dsample);
        let hill = clamp(
            (ph + mh - 2. * zt(ix)) * v * v / (36. * dsample * dsample),
            3.1,
        );
        let g = (9.81 - bank * k * v * v) / (1. + bank * bank).sqrt() + hill;

        let mass = vehicle_mass(model);
        let current=BREEZE.local(c,&r);
        (AIR[i],FLOW[i],GUST[i])=LIDS[i].loads(model,c,tow,ATMOSPHERE,current,&mut WAKE[i]);
        let [_, _, front_aero, rear_aero] = AIR[i];
        let drag=GUST[i][5];
        let shaft = &mut SHAFT[i];
        if c.gear < 1. {
            c.gear = 1.
        }
        let (mut drive, drive_front, static_front, cg) = if let Some(car) = spec {
            let force = shaft.transmit(model,car, c, dyno, &rig, gas, tow);
            (force, shaft.front, car.balance, car.h_cg)
        } else {
            let power = [
                328000., 296000., 308000., 410000., 480000., 268000., 310000., 445000.,
            ][model];
            let torque = dyno.update(c, model, gas, ai, boost, limit, tow);
            let pull = (power * torque / v.max(8.)).min(mass * (8.6 + dyno.flow * 1.25))
                * (0.91 + 0.09 * c.rev);
            (pull, 0.24, 0.50, 0.48)
        };
        if reversing && !oppose {
            c.gear = -1.;
            let rev = (-v / 15.).clamp(0., 1.);
            drive = -drive.min(mass * 4.9) * (1. - rev.powi(5));
            c.rev = c.rev.max(rev);
        }
        if ai {
            c.steer += clamp(clamp(wanted, 0.49) - c.steer, DT * 1.65);
            if i == 0 {
                INPUT.rack = 0.;
                INPUT.brake = 0.;
            }
        } else {
            c.steer = INPUT.angle(
                CONFIG,
                steering,
                c.v,
                rig[0],
                spec.map_or(1.30, |v| v.friction),
            );
        }
        // Axle load transfer from longitudinal and lateral acceleration.
        // Aero load is distributed over all four corners.
        let coast=spec.map_or(0.,|spec|engine_overrun(spec,shaft,c,dyno));
        let diff=driveline(model,c,drive,drive_front,coast);
        let [fl,fr,rl,rr]=diff.road;
        AXLES[i]=[fl,fr,rl,rr,diff.motor_drag,diff.clutch,diff.dissipation,0.];
        let controller=&mut MODULATOR[i];
        let vector=controller.request(c,rig[0],&PATCH[i],aids,hand);
        let old_travel = c.travel;
        let old_hubs = PATCH[i].map(|p| p.z);
        let mut point=[Running::default();4];
        let mut fx = 0.;
        let mut fy = 0.;
        let mut moment=FLOW[i][1];
        let discs=Disc::pair(model,if ai{0.}else{CONFIG.bias});
        STABILITY_BRAKE[i]=0.;
        let mut slip = 0.;
        for w in 0..4 {
            let front = w < 2;
            let x=(if front{1.-static_front}else{-static_front})*rig[0];
            let nominal=sign_side(w)*0.5*rig[1+w/2];
            let delta=if front {ackermann(c.steer,nominal,rig[0])} else {0.};
            let radius = rig[3+w];
            // Sample all four links at the start of this substep so a
            // coupled rear axle is independent of wheel iteration order.
            let stroke=old_travel[w]+old_hubs[w];
            let gamma=inclination(model,w,c.roll,stroke,delta,old_hubs[3]-old_hubs[2]);
            let dy=lateral_shift(model,w,c.roll,stroke);
            let contact_offset=radius*gamma.sin();
            let y=nominal+dy+contact_offset*delta.cos();
            let x=x-contact_offset*delta.sin();
            let (sn, cs) = c.heading.sin_cos();
            let track_x = c.lane + (y * cs + x * sn) / (1. + bank * bank).sqrt();
            let track_s = c.s + (x * cs - y * sn) / (1. - k * c.lane).max(0.64);
            let t = road_at(track_s);
            let fit=fitment(model,w);
            let road=scan_patch(track_s,track_x,&t,fit,c.heading+delta,v);
            let delta_h=road.height-z-(track_s-c.s)*slope-(track_x-c.lane)*bank;
            let rough=clamp(delta_h,0.082)+road.rough;
            point[w]=Running{x,y,delta,radius,gamma,road,rough};
        }
        let grade=slope*c.heading.cos()+bank*c.heading.sin();
        ride_step(RideInput{mass,front:static_front,cg,g,model,down_f:front_aero,down_r:rear_aero,drag,grade,
           aero_side:FLOW[i][0],aero_roll:GUST[i][6],drag_height:GUST[i][7]},
           c,&mut PATCH[i],&CORNER[i],&mut CORNER_LOG[i],&point,
           &mut CYLINDERS[i],&mut SHOCK_LOG[i],if i==0{CHASSIS_MODE}else{1},ATMOSPHERE.air);
        for w in 0..4{
            let Running{x,y,delta,radius,gamma,road,..}=point[w];
            let front=w<2;
            let fit=fitment(model,w);
            let corner_state=&mut CORNER[i][w];
            let channels=&mut CORNER_LOG[i][w];
            let material=road.material();
            let wheel=&mut PATCH[i][w];
            let fz=wheel.fz;
            dyno.patch[w] = wheel.z;
            dyno.load[w] = fz;
            let water=road.wet(fit,corner_state,v,ATMOSPHERE);
            let mu=road.friction(spec.map_or(1.32,|t|t.friction),fit.race,ATMOSPHERE,water);
            SURFACE_DATA[i][w]=[water.depth,water.grains,water.tread,water.float,
                water.loss,water.splash,road.paint,road.clean];
            let tractive=diff.road[w];
            let peak_ratio=spec.map_or(1.,|v|v.long_ratio);
            // Staggered 275/325 Pilot Sport S 5 AML fit. Resolve one
            // front/rear grip contrast against launch, stopping and
            // steady-turn tests. Same curve on power and under braking.
            // This is an inferred effective split, not Michelin data.
            let tread_x=if model==13{if front{0.885}else{1.115}}else{1.};
            let mu_ratio=1.+(peak_ratio*tread_x-1.)*(1.-road.loose());
            let (demand,stability)=vector.brake(w,stop);
            controller.effort=controller.effort.max((stop-demand).abs().max(stability));
            STABILITY_BRAKE[i]=controller.effort.max(1.-throttle_scale);
            // The pressure regulator acts on a pair of calipers.
            // The conversion to tread force uses this corner's radius.
            let disc=Disc{rolling:radius,yaw:stability,..discs[w/2]};
            let capacity=disc.capacity();
            let normal=0.5*mass*9.81;
            let braking=demand*capacity+stability*fz;
            let parking=if hand&&!front{normal*1.42}else{0.};
            let crr=rolling_drag(model,v);
            let (forward,across,alignment)=wheel.coupled(corner_state,channels,fit,&mut ENERGY[i][w],stop,
                v-y*c.yaw,c.side+x*c.yaw,&mut c.spin[w],radius,mu,mu_ratio,
                tractive,braking,parking,disc,aids,road,fz,delta,gamma,&mut dyno.surface[w],ATMOSPHERE,crr);
            c.angle[w] = (c.angle[w] + c.spin[w] * DT) % std::f32::consts::TAU;
            mark_surface(i,w,road,fit,wheel,corner_state,water,channels[22]);
            let use_ratio = wheel.use_grip;
            let road_speed = wheel.speed.abs();
            AXLES[i][7]+=channels[22];
            let spray=water.splash.min(0.21*fz)*v.signum();
            fx+=forward-spray;fy+=across;
            moment+=x*across-y*(forward-spray)+alignment;
            slip += use_ratio * 0.25;
            collect_mass(
                &mut FILM[i],
                w,
                material,
                road_speed,
                use_ratio,
                tow,
                dyno.surface[w],
            );
        }
        VECTOR_DATA[i]=[controller.yaw_reference,vector.vent,controller.charge,vector.detect,
           vector.correction,controller.diff,controller.effort,c.side.atan2(v.abs().max(2.2))];
        c.grip = slip;
        c.heat = dyno.surface.iter().sum::<f32>() * 0.25;
        c.ax = (fx - drag) / mass
            - 9.81 * grade;
        c.ay=(fy+FLOW[i][0])/mass;
        let gyration = if spec.is_some() {
            0.078 * (rig[7] * rig[7] + rig[8] * rig[8])
        } else {
            1.65
        };
        let rotation=c.yaw*DT;
        c.yaw+=DT*moment/(mass*gyration);
        let yaw_step=0.5*(rotation+c.yaw*DT);
        let ay=c.ay-9.81*(bank*c.heading.cos()-slope*c.heading.sin())/
            (1.+bank*bank).sqrt();
        let (vx,vy)=transport_body(v,c.side,c.ax,ay,yaw_step);
        // Passive motion through 90 degrees is not a request to put
        // the gearbox in reverse. Restrict powered reversing separately.
        let along=if reversing&&!oppose && v>=-18.&&c.side.abs()<1.{vx.max(-18.)}else{vx};
        let in_motion=along*along+vy*vy>1.26;
        c.v=if in_motion||reversing&&!oppose||v< -0.22{along}else{along.max(0.)};
        c.side=vy;
        let still=parking_blend(c.v,c.side);
        if stop>0.&&c.v.abs()<0.25&&c.side.abs()<0.25{
            c.v=0.;
            if v.abs()<0.1&&c.side.abs()<0.08&&c.yaw.abs()<0.15{
                c.side=0.;
                c.yaw=0.;
            }
        }
        c.side*=1.-0.126*still;
        c.yaw*=1.-0.157*still;
        if stop>0.&&c.v==0.&&c.side.abs()<0.04{
            c.side=0.;
            c.yaw=0.;
        }
        let ds = if c.v == 0. && v == 0. && c.side.abs() < 1e-4 {
            0.
        } else {
            (v * c.heading.cos() - c.side * c.heading.sin()) / (1. - k * c.lane).max(0.6)
        };
        let turn = yaw_frame(c.s, c.s + ds * DT);
        c.heading = shortest_arc(c.heading + yaw_step - turn);
        c.lane += (v * c.heading.sin() + c.side * c.heading.cos()) * DT / (1. + bank * bank).sqrt();
        c.s += ds * DT;
    }
    commit_traces();
    for i in 0..8 {
        for j in i + 1..8 {
            let (left, right) = CARS.split_at_mut(j);
            let a = &mut left[i];
            let b = &mut right[0];
            if a.finish > 0. || b.finish > 0. {
                continue;
            }
            let gap = race_gap(b.s - a.s);
            if i == 0 && auto == 0 {
                contact_pair(
                    a,
                    b,
                    grid_id(selected, i),
                    grid_id(selected, j),
                    gap,
                    road_at(a.s)[4],
                );
                continue;
            }
            let lat = b.lane - a.lane;
            let da = DIMS[grid_id(selected, i)];
            let db = DIMS[grid_id(selected, j)];
            let longitudinal = (da[7] + db[7]) * 0.49;
            let lateral = (da[8] + db[8]) * 0.469;
            if gap.abs() < longitudinal && lat.abs() < lateral {
                if gap.abs() > 2.8 {
                    let imp = (a.v - b.v) * 0.55;
                    if imp * gap > 0. {
                        a.v -= imp;
                        b.v += imp
                    }
                    let push = (longitudinal - gap.abs()) * 0.5 * gap.signum();
                    a.s -= push;
                    b.s += push;
                } else {
                    let push = (lateral + 0.01 - lat.abs()) * lat.signum() * 0.5;
                    a.lane -= push;
                    b.lane += push;
                }
            }
        }
    }
    for (i, car) in CARS.iter_mut().enumerate() {
        collision(car, &DIMS[grid_id(selected, i)], i == 0 && auto == 0);
    }
    control_cycle(&prev);
    CLOCK
}

include!("asphalt.rs");
#[no_mangle]
pub unsafe extern "C" fn advisory() -> f32 {
    LIMIT[idx(CARS[0].s + CARS[0].v * 0.5)] * DRIVER_MARGIN
}
#[no_mangle]
pub unsafe extern "C" fn rank() -> u32 {
    rank_of(0)
}
include!("wall.rs");

// The tyre and air impulses act in the body frame at the start of
// the integration step. Rotate the resulting velocity into the new frame
// once. A change in heading alone must not change kinetic energy.
fn transport_body(u:f32,v:f32,ax:f32,ay:f32,delta:f32)->(f32,f32){
    let (sn,cs)=delta.sin_cos();
    let x=u+DT*ax;
    let y=v+DT*ay;
    (cs*x+sn*y,cs*y-sn*x)
}
fn parking_blend(u:f32,v:f32)->f32{
    let z=u*u+v*v;
    if z>1.26{return 0.}
    1.-edge_fade((z.sqrt()-0.08)/1.04)
}
#[cfg(test)]mod velocity_checks{
    use super::*;
    #[test]fn yaw_does_not_supply_translational_work(){
        for deg in (-180..=180).step_by(2){
            let (s,c)=(deg as f32).to_radians().sin_cos();
            for r in [-4.,-0.5,0.,0.5,4.]{
                let (x,y)=transport_body(20.*c,20.*s,0.,0.,r*DT);
                assert!((x*x+y*y-400.).abs()<0.00025);
                assert_eq!(parking_blend(x,y),0.);
            }
        }
    }
    #[test]fn a_sideways_car_is_not_parked(){
        assert_eq!(parking_blend(0.,0.),1.);
        assert_eq!(parking_blend(0.,20.),0.);
        let (x,y)=transport_body(0.,20.,0.,-9.81,0.);
        assert_eq!(x,0.);
        assert!((y-19.91825).abs()<0.00001);
        let (x,y)=transport_body(0.,20.,0.,0.,-0.01);
        assert!(x<0.&&y>19.99);
    }
}
// Laboratory fixture for 09 A only. Add to the end of engine.rs in a separate
// build. It can set a homogeneous initial temperature without changing solver
// code. Never required at runtime. test_surface must have been called.
#[no_mangle]pub unsafe extern "C" fn test_tyre_temperature(t:f32){
 if PAD.is_some() && t.is_finite()&&(-10.0..=148.).contains(&t){
  for w in 0..4{
   CORNER[0][w].core=t;
   DRIVE[0].surface[w]=t;
  }
 }
}
