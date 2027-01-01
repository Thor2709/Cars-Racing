// One single-threaded WASM instance. Distances in metres, time in seconds.
#![allow(static_mut_refs)]
include!("impulse.rs");
include!("patch.rs");
include!("suspension.rs");
include!("controls.rs");
include!("roadcars.rs");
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
    reset_officials();
    PASS.fill(Passing::default());
    INPUT = Human::default();
    HANDBRAKE=false;
    for i in 0..8 {
        STABILITY_BRAKE[i]=0.;
        DRIVE[i] = Drive::fresh();
        PATCH[i] = [Contact::default(); 4];
        SHAFT[i] = Shaft::default();
        AIR[i] = [0.; 4];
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
        let oppose = if reversing { v > 0.25 } else { v < -0.22 };
        let gas = if oppose {
            0.
        } else if ai {
            ai_gas
        } else {
            throttle.clamp(0., 1.)
        };
        let hand = !ai && HANDBRAKE;
        let stop = if ai {
            ai_brake
        } else {
            INPUT.pressure(CONFIG, if oppose { 1. } else { brake })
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
        AIR[i] = LIDS[i].sample(model, c, tow);
        let [_, drag, front_aero, rear_aero] = AIR[i];
        let shaft = &mut SHAFT[i];
        if c.gear < 1. {
            c.gear = 1.
        }
        let (mut drive, drive_front, static_front, cg) = if let Some(car) = spec {
            let force = shaft.transmit(car, c, dyno, &rig, gas, tow);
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
        let aids = if ai { 7 } else { CONFIG.aids };
        let old_travel = c.travel;
        let old_hubs = PATCH[i].map(|p| p.z);
        let sport = spec.is_none() || model == 13 || model == 12;
        let mut fx = 0.;
        let mut fy = 0.;
        let mut moment = 0.;
        STABILITY_BRAKE[i]=0.;
        let mut slip = 0.;
        for w in 0..4 {
            let front = w < 2;
            let share = if front {
                static_front
            } else {
                1. - static_front
            };
            let x: f32 = if spec.is_some() {
                (if front {
                    1. - static_front
                } else {
                    -static_front
                }) * rig[0]
            } else {
                (if front { 0.49 } else { -0.51 }) * rig[0]
            };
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
            let (kerb, dirt, rise) = shoulder(track_s, &t, track_x);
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
            let wheel = &mut PATCH[i][w];
            // The wheel centres are read from each GLB. The distances
            // to the CG, static corner load and spring preload depend on
            // that car's front/rear mass split.
            let corner = mass * share * 0.5;
            let weight = corner * g
                - mass * cg * c.ax * x.signum() / (2. * rig[0])
                - mass * share * cg * c.ay * y.signum() / rig[1 + w / 2]
                + 0.5 * if front { front_aero } else { rear_aero };
            let stiff = spec.map_or_else(
                || {
                    [
                        50100., 43000., 48400., 36600., 56400., 41300., 31800., 52800.,
                    ][model]
                },
                |q| q.rate(front),
            );
            let other = w ^ 1;
            let bar = stiff
                * (if front { 0.26 } else { 0.195 })
                * (old_travel[w] + old_hubs[w] - old_travel[other] - old_hubs[other]);
            let fz = wheel.vertical(
                rough,
                &mut c.travel[w],
                &mut c.rate[w],
                stiff,
                spec.map_or(0.059, |q| q.damping(front, true)),
                spec.map_or(0.085, |q| q.damping(front, false)),
                bar,
                corner,
                weight,
                g,
                sport,
            );
            dyno.patch[w] = wheel.z;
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
                if let Some(car) = spec {
                    let hot = (dyno.surface[w] - 73.).abs() * 0.0021;
                    (car.friction + clean * 0.047 - hot).max(0.52)
                } else {
                    1.32 + clean * 0.071 - (dyno.surface[w] - 86.).abs() * 0.0025
                }
            };
            let drive_share = 0.5 * if front { drive_front } else { 1. - drive_front };
            let tractive = drive * drive_share;
            let mu_ratio = if material == 0 && !dirt {
                spec.map_or(1., |v| v.long_ratio)
            } else {
                1.
            };
            let stability = if aids & STABILITY != 0 && v > 5. {
                let safe = clamp(v * c.steer / (rig[0] + 0.00049 * v * v), mu * 9.81 / v);
                if front {
                    ((c.yaw - safe) * -y.signum() - 0.103).clamp(0., 0.42)
                } else {
                    0.
                }
            } else {
                0.
            };
            STABILITY_BRAKE[i]=STABILITY_BRAKE[i].max(stability);
            // Nominal brake proportioning at the hydraulic circuit. ABS
            // modulates individual corners, including a lightly loaded rear.
            let bias = (static_front + 0.116 + if ai { 0. } else { CONFIG.bias }).clamp(0.47, 0.79);
            let normal = 0.5 * mass * 9.81;
            let braking = stop * normal * (if front { bias } else { 1. - bias }) * 1.64
                + stability * fz
                + if hand && !front { normal * 1.42 } else { 0. };
            let (forward, across) = wheel.forces(
                v - y * c.yaw,
                c.side + x * c.yaw,
                &mut c.spin[w],
                radius,
                mu,
                mu_ratio,
                tractive,
                braking,
                if hand && !front { aids & !ABS } else { aids },
                if kerb { 3 } else { material },
                fz,
                delta,
                gamma,
                sport,
            );
            c.angle[w] = (c.angle[w] + c.spin[w] * DT) % std::f32::consts::TAU;
            let use_ratio = wheel.use_grip;
            let road_speed = wheel.speed.abs();
            let resistance = match material {
                2 => 0.228 + v.abs().min(50.) * 0.0056,
                1 => 0.064,
                _ => 0.,
            };
            fx += forward - fz * resistance * clamp(wheel.speed * 0.63, 1.);
            fy += across;
            moment += x * across - y * forward;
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
            dyno.surface[w] += DT
                * (use_ratio * use_ratio * v.abs().min(60.) * 0.051 * (fz / 3500.).sqrt()
                    - (dyno.surface[w] - 34.) * 0.012);
        }
        plane(&mut c.travel, &rig, static_front);
        plane(&mut c.rate, &rig, static_front);
        c.grip = slip;
        c.heat = dyno.surface.iter().sum::<f32>() * 0.25;
        let resistance = if let Some(car) = spec {
            let engine =
                (1. - dyno.pedal) * car.coast * 9.81 * (shaft.ratio / 3.5).clamp(0.25, 2.5) * c.rev;
            (car.roll * 9.81 * (1. + 0.000125 * v * v) + engine) * clamp(v / 1.45, 1.)
        } else {
            0.16 * clamp(v / 0.95, 1.)
        };
        c.ax = (fx - drag * clamp(v, 1.)) / mass
            - 9.81 * (slope * c.heading.cos() + bank * c.heading.sin())
            - resistance;
        c.ay = fy / mass;
        let vx = v + (c.ax + c.yaw * c.side) * DT;
        c.v = if reversing && !oppose || v < -0.22 {
            vx.max(-18.)
        } else {
            vx.max(0.)
        };
        if stop > 0. && c.v.abs() < 0.25 {
            c.v = 0.;
            if v.abs() < 0.1 && c.side.abs() < 0.08 && c.yaw.abs() < 0.15 {
                c.side = 0.;
                c.yaw = 0.;
            }
        }
        let gyration = if spec.is_some() {
            0.078 * (rig[7] * rig[7] + rig[8] * rig[8])
        } else {
            1.65
        };
        c.yaw += DT * (moment / (mass * gyration) - c.yaw * 0.75);
        c.side += DT
            * (c.ay
                - (c.yaw * v + 9.81 * (bank * c.heading.cos() - slope * c.heading.sin()))
                    / (1. + bank * bank).sqrt());
        if c.v.abs() < 4. {
            c.side *= 0.8;
            c.yaw *= 0.8;
        }
        if stop > 0. && c.v == 0. && c.side.abs() < 0.04 {
            c.side = 0.;
            c.yaw = 0.;
        }
        let ds = if c.v == 0. && v == 0. && c.side.abs() < 1e-4 {
            0.
        } else {
            (v * c.heading.cos() - c.side * c.heading.sin()) / (1. - k * c.lane).max(0.6)
        };
        let turn = yaw_frame(c.s, c.s + ds * DT);
        c.heading = shortest_arc(c.heading + DT * c.yaw - turn);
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
