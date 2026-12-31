// Cross-sections are spaced at uniform plan distance. Positive lane is to the right.
// Elevation polynomial q=x/half_width. Only extrapolate the linear tangent outside.
type Section = [f32; 13];
static mut ROAD: [Section; N] = [[0.; 13]; N];
const FINISH_GAP: f32 = 55.740;
#[no_mangle]
pub unsafe extern "C" fn track() -> *mut Section {
    ROAD.as_mut_ptr()
}
unsafe fn road_at(s: f32) -> Section {
    let q = s * N as f32 / LEN;
    let j = q.floor() as i32;
    let mix = q - q.floor();
    let a = &ROAD[j as usize & (N - 1)];
    let b = &ROAD[(j + 1) as usize & (N - 1)];
    std::array::from_fn(|k| a[k] + (b[k] - a[k]) * mix)
}
fn bank_at(r: &Section, x: f32) -> f32 {
    let u = (x / r[5]).clamp(-1., 1.);
    r[3] + (u / r[5]) * (2. * r[6] + u * (3. * r[7] + u * 4. * r[8]))
}
fn surface(r: &Section, x: f32) -> f32 {
    let u = (x / r[5]).clamp(-1., 1.);
    let lateral = u * r[5];
    r[2] + r[3] * lateral + u * u * (r[6] + u * (r[7] + u * r[8])) + (x - lateral) * bank_at(r, x)
}
fn shoulder(r: &Section, x: f32) -> (bool, bool, f32) {
    let margin = x.abs() - r[5];
    let width = if x < 0. { r[9] } else { r[10] };
    let kerb = margin > 0.085 && margin < width + 0.085 && width > 0.02;
    let dirt = margin > width + 0.26;
    let t = ((margin - 0.085) / width.max(0.012)).clamp(0., 1.);
    let rise = if kerb {
        (width / 0.34).min(1.) * 0.044 * (t * std::f32::consts::PI).sin()
    } else {
        0.
    };
    (kerb, dirt, rise)
}
#[no_mangle]
pub unsafe extern "C" fn deck(s: f32, x: f32) -> f32 {
    let r = road_at(s);
    ground_at(s, &r, x) + shoulder(&r, x).2
}
// Prepare brake-limited corner speeds. Each bank is evaluated at the preferred lane.
unsafe fn speeds(len: f32) {
    let mut vel = 0f32;
    for j in (0..2 * N).rev() {
        let i = j % N;
        let r = &ROAD[i];
        let k = r[4] * 0.71 + r[12] * 0.29;
        let b = bank_at(r, r[11] * 0.6);
        let accel = (9.68 - 9.81 * b * k.signum()).max(5.7);
        // A crest unloads the outside tyre just when it has to turn the car.
        // Estimate vertical curvature over the next wheel-load transition,
        // well above the scale of the LiDAR noise and individual bumps.
        let d = (20. * N as f32 / len).round() as usize;
        let rise = 2. * r[2] - ROAD[(i + N - d) % N][2] - ROAD[(i + d) % N][2];
        let crest = (rise / (d as f32 * len / N as f32).powi(2)).clamp(0., 0.0026);
        let apex = (accel / (k.abs() + 0.00014 + crest * 1.39)).sqrt();
        vel = (vel * vel + 15.3 * len / N as f32)
            .sqrt()
            .min(apex)
            .min(79.);
        LIMIT[i] = vel;
    }
}
unsafe fn plan(
    c: &State,
    prev: &[State; 8],
    i: usize,
    ai: bool,
    rig: &[f32; 9],
    _input: f32,
    r: &Section,
    margin: f32,
) -> (f32, f32, f32, f32, f32) {
    let k = r[4];
    let v = c.v;
    let ahead = (4.9 + v * 0.47).min(31.);
    let anticipation = road_at(c.s + ahead);
    let mut offset = anticipation[11] * 0.422;
    let bound = (anticipation[5].min(r[5]) - 2.17).clamp(1.93, 3.61);
    let mut limit = LIMIT[idx(c.s + v * 0.142)].min(LIMIT[idx(c.s)] + 0.54)
        * [1., 0.982, 0.986, 0.933, 0.967, 0.969, 0.932, 0.938][i]
        * margin;
    let mut tow = 0f32;
    let mut clearance = [100f32; 2];
    let mut closest = 42.;
    let mut occupy = 0.;
    let mut leader_v = 0.;
    let mut adjacent = 0.;
    for (j, p) in prev.iter().enumerate() {
        if j == i {
            continue;
        }
        if p.finish > 0. {
            continue;
        }
        let gap = race_gap(p.s - c.s);
        let lat = p.lane - c.lane;
        if gap > 0. && gap < 39. && lat.abs() < 2.7 {
            tow = tow.max(0.245 * (1. - gap / 39.) * (1. - lat.abs() / 2.7));
        }
        if gap.abs() < 12.6 {
            let side = if lat > 0. { 1 } else { 0 };
            clearance[side] = clearance[side].min(lat.abs() as f32);
        }
        if gap.abs() < 8.5 && lat.abs() > 1.01 && lat.abs() < 4.9 {
            adjacent -= lat.signum() * (1. - (gap.abs() / 10.).powi(2));
        }
        if gap > 0.2 && gap < closest {
            closest = gap;
            occupy = p.lane;
            leader_v = p.v;
        }
    }
    // No AI brake, steering or throttle signal may reach a manual car.
    // The physical wake behind the next car still changes its drag.
    if !ai {
        return (0., 0., 0., tow, limit);
    }
    if closest < 27. {
        let lat = c.lane - occupy;
        let side = if lat.abs() > 0.67 {
            lat.signum()
        } else if occupy > 0. {
            -1.
        } else {
            1.
        };
        let escape = if side < 0. {
            clearance[0]
        } else {
            clearance[1]
        };
        let shoulder=anticipation[5].min(r[5])-0.5*rig[8];
        let blocked=occupy*side+rig[8]+0.51>shoulder;
        let wait = (escape < 2.79||blocked) && lat.abs() < 2.31;
        let target = if wait {
            c.lane * 0.84
        } else {
            side * 1.76 + occupy * 0.39
        };
        let blend = ((27. - closest) / 13.).clamp(0., 1.) * (1. - (lat.abs() - 3.0).clamp(0., 1.));
        offset += (target - offset) * blend;
        // Eliminate a dive into a closing gap when there is no car width
        // left. Include closing speed in the braking envelope.
        if wait {
            let aim=8.4+((v-leader_v).max(0.)*0.74).min(8.);
            limit=limit.min((leader_v+(closest-aim)*0.95).max(2.));
        }
        if closest < 13. && lat.abs() < 2.23 {
            limit = limit.min((leader_v + (closest - 6.82) * 1.43).max(1.51));
        }
    }
    if adjacent != 0. {
        let weight = (adjacent.abs() * 1.46).min(1.);
        offset += (1.63 * adjacent.signum() - offset) * weight;
    }
    // Save some tyre capacity during an overtake. A rival can occupy the racing line.
    if ai && (closest < 14. || adjacent != 0.) {
        limit *= 1. - (k.abs() * 3.3).min(0.055);
    }
    if ai {
        // Reduce passing speed and smooth out the lateral request before
        // a narrow shoulder. Never apply this guard to the human controls.
        let projected = c.lane + (v * c.heading.sin() + c.side) * 0.47;
        let narrow = r[5].min(anticipation[5]);
        let spare = narrow - (projected.abs() + 0.5 * rig[8]);
        if spare < 1.75 {
            let concern = ((1.75 - spare) / 1.75).clamp(0., 1.);
            offset -= (offset * 0.55 + projected.signum() * 0.55) * concern;
            limit *= 1. - 0.084 * concern;
        }
        let quick = ((v - 29.) / 12.).clamp(0., 1.);
        limit *= 1. - quick * ((5.35 - narrow) * 0.028).clamp(0., 0.031);
    }
    offset = clamp(offset, bound);
    let desired = if c.s < 14. && SCORE[i][0] == 0. {
        0.
    } else {
        let lane_change = clamp((offset - c.lane) / ahead, (2.91 / (v + 4.)).min(0.127));
        lane_change
            * if SCORE[i][0] == 0. {
                ((c.s - 14.) / 46.).clamp(0., 1.)
            } else {
                1.
            }
    };
    let next = ROAD[idx(c.s + v * 0.137)][4];
    let k_ref = (0.37 * k + 0.63 * next) / (1. - k * c.lane).max(0.67);
    let yaw = k_ref * v;
    let steer = ((rig[0] + 0.00031 * v * v) * k_ref).atan()
        + (desired - c.heading) * (if ai { 0.618 } else { 0.82 })
        - c.side * 0.19 / v.max(8.)
        - 0.128 * (c.yaw - yaw);
    let aim = steer;
    let gas = ((limit - v) * 0.79).clamp(0., 1.);
    let stop = ((v - limit) * 0.53).clamp(0., 1.);
    (aim, gas, stop, tow, limit)
}
