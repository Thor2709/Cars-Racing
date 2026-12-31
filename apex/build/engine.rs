// One single-threaded WASM instance. Distances in metres, time in seconds.
#![allow(static_mut_refs)]
include!("powertrain.rs");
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
#[no_mangle]
pub unsafe extern "C" fn states() -> *mut State {
    CARS.as_mut_ptr()
}
#[no_mangle]
pub unsafe extern "C" fn reset(len: f32) {
    LEN = len;
    CLOCK = 0.;
    reset_officials();
    for i in 0..8 {
        DRIVE[i] = Drive::fresh();
        AIR[i] = [0.;4];
        FILM[i]=[0.;4];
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
    CLOCK = STEPS as f32 / 120.;
    let prev = CARS;
    for i in 0..8 {
        let c = &mut CARS[i];
        let model = (selected + i) % 8;
        let rig = DIMS[model];
        let dyno = &mut DRIVE[i];
        let ai = i != 0 || auto != 0 || c.finish > 0.;
        let ix = idx(c.s);
        let r = road_at(c.s);
        let (bank, k, v) = (local_bank(c.s, &r, c.lane), r[4], c.v);
        let (wanted, ai_gas, ai_brake, tow, limit) = plan(c, &prev, i, ai, &rig, steering, &r);
        let gas = if ai { ai_gas } else { throttle };
        let stop = if ai { ai_brake } else { brake };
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

        let mass = [1260., 1450., 1210., 1520., 1480., 1340., 1650., 1500.][model];
        let power = [
            328000., 296000., 308000., 410000., 480000., 268000., 310000., 445000.,
        ][model];
        AIR[i]=LIDS[i].sample(model,c,tow);
        let [_,drag,front_aero,rear_aero] = AIR[i];
        let torque = dyno.update(c, model, gas, ai, boost, limit, tow);
        let drive = (power * torque / v.max(8.)).min(mass * (8.6 + dyno.flow * 1.25))
            * (0.91 + 0.09 * c.rev);
        c.steer += clamp(clamp(wanted, 0.49) - c.steer, DT * 1.65);
        // Axle load transfer from longitudinal and lateral acceleration.
        // Aero load is distributed over all four corners.
        let mut fx = 0.;
        let mut fy = 0.;
        let mut moment = 0.;
        let mut slip = 0.;
        for w in 0..4 {
            let front = w < 2;
            let x: f32 = if front { 0.49 } else { -0.51 } * rig[0];
            let y: f32 = if w % 2 == 0 { -0.5 } else { 0.5 } * rig[1 + w / 2];
            let track_x = c.lane + y / (1. + bank * bank).sqrt() + x * c.heading.sin();
            let track_s = c.s + x / (1. - k * c.lane).max(0.67);
            let t = road_at(track_s);
            let (kerb, dirt, rise) = shoulder(&t, track_x);
            let material = if dirt { pavement(track_s, track_x) } else { 0 };
            let corrugation = if kerb {
                rise * 0.23 * (track_s * 5.6).sin()
            } else if material > 0 {
                (if material == 2 { 0.018 } else { 0.011 }) * (track_s * 3.1 + y).sin()
                    + 0.003 * (track_s * 9.61).cos()
            } else {
                0.00072 * (track_s * 3.47 + y).sin()
            };
            let curvature = clamp(
                ground_at(track_s, &t, track_x)
                    - z
                    - (track_s - c.s) * slope
                    - (track_x - c.lane) * bank,
                0.049,
            );
            let rough = rise + corrugation + curvature;
            let relative = clamp((rough - dyno.patch[w]) / DT, 0.65);
            dyno.patch[w] = rough;
            let weight = mass
                * (g * 0.25
                    - c.ax * 0.48 * x.signum() / (2. * rig[0])
                    - c.ay * 0.48 * y.signum() / (2. * rig[1 + w / 2]))
                + 0.5 * if front { front_aero } else { rear_aero };
            let stiff = [
                50100., 43000., 48400., 36600., 56400., 41300., 31800., 52800.,
            ][model];
            let compression = c.travel[w] + rough;
            let velocity = c.rate[w] + relative;
            let bump = (compression - 0.066).max(0.) * 145000.;
            let spring = stiff * compression
                + (if velocity > 0. { 0.059 } else { 0.085 }) * stiff * velocity
                + bump;
            c.rate[w] = clamp(
                c.rate[w] + DT * (weight - mass * 2.4525 - spring) / (mass * 0.25),
                1.98,
            );
            c.travel[w] = clamp(c.travel[w] + DT * c.rate[w], 0.108);
            let fz = (mass * 2.4525 + spring).max(100.);
            dyno.load[w] = fz;
            let mu = if material == 2 {
                0.495
            } else if material == 1 {
                0.57
            } else if dirt {
                0.97
            } else if kerb {
                0.96
            } else {
                let clean = (-0.15 * (track_x - t[11]).powi(2)).exp();
                1.32 + clean * 0.071 - (dyno.surface[w] - 86.).abs() * 0.0025
            };
            let cap = mu * fz * (3500. / fz).powf(0.08);
            let delta = if front { c.steer } else { 0. };
            let lateral_speed = c.side + x * c.yaw;
            let axle_v = v - y * c.yaw;
            let alpha = delta - (lateral_speed / axle_v.max(6.)).atan();
            let lateral = cap * (1.37 * (alpha * 11.).atan()).sin();
            // Semi-implicit wheel torque step. Linear stiffness at low slip, then
            // combined-slip saturation. Bound wheel slip for ABS/traction control.
            let radius = rig[3 + w];
            let inertia = 11.5 * radius * radius;
            let road_speed = (axle_v * delta.cos() + lateral_speed * delta.sin()).max(0.);
            let reserve = (cap * cap - lateral * lateral).max(0.).sqrt();
            let drive_force = (drive * if front { 0.12 } else { 0.38 }).min(reserve * 0.965);
            // Allocate braking to the available tyre load. Differential front brake pressure
            // supplies a restoring yaw moment as the car departs from the requested curvature.
            let safe = clamp(v * c.steer / (rig[0] + 0.00039 * v * v), 12.5 / v.max(6.));
            let esp = if front {
                ((c.yaw - safe) * -y.signum() - 0.086).clamp(0., 0.45)
            } else {
                0.
            };
            let braking = (stop * fz * if front { 1.51 } else { 1.24 } + esp * fz)
                .min(reserve * if front { 0.988 } else { 0.879 });
            let inv_mass = radius * radius / inertia;
            let free_speed = (c.spin[w] * radius + DT * inv_mass * (drive_force - braking)).max(0.);
            let stiffness = cap * 13. / road_speed.max(2.);
            let longitudinal =
                (free_speed - road_speed) * stiffness / (1. + DT * inv_mass * stiffness);

            let ratio = (lateral * lateral + longitudinal * longitudinal).sqrt() / cap;
            let scale = 1. / ratio.max(1.);
            let peripheral = free_speed - DT * inv_mass * longitudinal * scale;
            let bandwidth = road_speed.max(1.) * 0.15;
            c.spin[w] = (road_speed + clamp(peripheral - road_speed, bandwidth)).max(0.) / radius;
            c.angle[w] = (c.angle[w] + c.spin[w] * DT) % std::f32::consts::TAU;
            let forward = (longitudinal * delta.cos() - lateral * delta.sin()) * scale;
            let across = (lateral * delta.cos() + longitudinal * delta.sin()) * scale;
            let resistance = match material {
                2 => 0.228 + v.min(50.) * 0.0056,
                1 => 0.064,
                _ => 0.,
            };
            fx += forward - fz * resistance * (road_speed * 0.63).min(1.);
            fy += across;
            moment += x * across - y * forward;
            let use_ratio = ratio.min(1.5);
            slip += use_ratio * 0.25;
            collect_mass(&mut FILM[i],w,material,road_speed,use_ratio,tow,dyno.surface[w]);
            dyno.surface[w] += DT
                * (use_ratio * use_ratio * v.min(60.) * 0.051 * (fz / 3500.).sqrt()
                    - (dyno.surface[w] - 34.) * 0.012);
        }
        c.grip = slip;
        c.heat = dyno.surface.iter().sum::<f32>() * 0.25;
        c.ax = (fx - drag) / mass - 9.81 * slope - 0.16;
        c.ay = fy / mass;
        c.v = (v + (c.ax + c.yaw * c.side) * DT).max(0.);
        if stop > 0. && c.v < 0.25 {
            c.v = 0.;
        }
        c.yaw += DT * (moment / (mass * 1.65) - c.yaw * 0.75);
        c.side += DT * (c.ay - (c.yaw * v + 9.81 * bank) / (1. + bank * bank).sqrt());
        if c.v < 4. {
            c.side *= 0.8;
            c.yaw *= 0.8;
        }
        let ds =
            (v * c.heading.cos() - c.side * c.heading.sin()).max(0.) / (1. - k * c.lane).max(0.6);
        c.heading = clamp(c.heading + DT * (c.yaw - k * ds), 0.8);
        c.lane += (v * c.heading.sin() + c.side * c.heading.cos()) * DT / (1. + bank * bank).sqrt();
        c.s += ds * DT;
        let [a, b, d, e] = c.travel;
        c.roll = (a + d - b - e) / (rig[1] + rig[2]);
        c.pitch = (d + e - a - b) / (rig[0] * 2.);
        c.heave = (a + b + d + e) * 0.25;
    }
    for i in 0..8 {
        for j in i + 1..8 {
            let (left, right) = CARS.split_at_mut(j);
            let a = &mut left[i];
            let b = &mut right[0];
            let gap = b.s - a.s;
            let lat = b.lane - a.lane;
            let da = DIMS[(selected + i) % 8];
            let db = DIMS[(selected + j) % 8];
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
        collision(car, &DIMS[(selected + i) % 8]);
    }
    control_cycle(&prev);
    CLOCK
}

include!("asphalt.rs");
#[no_mangle]
pub unsafe extern "C" fn advisory() -> f32 {
    LIMIT[idx(CARS[0].s + CARS[0].v * 0.5)]
}
#[no_mangle]
pub unsafe extern "C" fn rank() -> u32 {
    let a = CARS[0];
    1 + CARS[1..]
        .iter()
        .filter(|p| {
            if p.finish > 0. {
                a.finish == 0. || p.finish < a.finish
            } else {
                p.s > a.s
            }
        })
        .count() as u32
}
include!("wall.rs");
