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
include!("banking.rs");
// Ground returns give a low shoulder before the raised right-hand kerb
// at Gerlach. The same profile drives both wheel contacts and road geometry.
include!("env/gerlach.rs");
#[inline]
fn gerlach_kerb(s:f32,x:f32)->bool{
    x>0. && (606.0..642.0).contains(&s)
}
// The Scheivlak through Turn 9 scans include ramps, toes and the negative
// slope on the long outer shoulder. Only a small corrugation remains
// between the sample rows. Fade back into the old ground over six metres.
#[inline]
fn edge_fade(u:f32)->f32{
    let a=u.clamp(0.,1.);
    a*a*(3.-2.*a)
}
#[inline]
fn sampled_edge(s:f32,x:f32)->f32{
    if s<1442.92 || s>2321. {return 0.}
    let (lo,hi)=if x>0. {
        if s<1830. {(1646.12,1698.27)}
        else if s<2040. {(1963.21,1987.09)}
        else {(2191.24,2219.66)}
    }else if s<1610. {(1448.92,1471.26)}
    else if s<1821. {(1746.95,1806.04)}
    else if s<1960. {(1836.52,1881.82)}
    else if s<2231. {(2025.,2193.)}
    else {(2279.,2315.)};
    edge_fade((s-lo+6.)/6.)*edge_fade((hi+6.-s)/6.)
}
fn kerb_crest(s:f32,x:f32)->f32 {
    if !gerlach_kerb(s,x){return 0.044-0.040*sampled_edge(s,x)}
    let i=T2_CREST.partition_point(|a|a.0<s).clamp(1,T2_CREST.len()-1);
    let (a,l)=T2_CREST[i-1];let (b,h)=T2_CREST[i];
    let f=((s-a)/(b-a)).clamp(0.,1.);
    l+(h-l)*f
}
// Recover the projected substrate under the crest using the surveyed
// road polynomial. Blend continuously into the runoff at both toes.
fn kerb_bed(s:f32,x:f32,q:&Section,rise:f32,base:f32)->f32{
    if rise<=0. || !gerlach_kerb(s,x){return base}
    base+(surface(q,x)-base)*(rise/kerb_crest(s,x)).clamp(0.,1.)
}
fn shoulder(s:f32, r: &Section, x: f32) -> (bool, bool, f32) {
    let margin = x.abs() - r[5];
    let width = if x < 0. { r[9] } else { r[10] };
    let kerb = margin > 0.085 && margin < width + 0.085 && width > 0.02;
    let dirt = margin > width + 0.26;
    let t = ((margin - 0.085) / width.max(0.012)).clamp(0., 1.);
    let rise = if kerb {
        (width / 0.34).min(1.) * kerb_crest(s,x) * (t * std::f32::consts::PI).sin()
    } else {
        0.
    };
    (kerb, dirt, rise)
}
#[no_mangle]
pub unsafe extern "C" fn deck(s: f32, x: f32) -> f32 {
    let r = road_at(s);
    let rise=shoulder(s,&r,x).2;
    ground_at(s,&r,x)+rise
}
// Prepare brake-limited corner speeds. Each bank is evaluated at the preferred lane.
unsafe fn speeds(len: f32) {
    // Allow the computer drivers to plan earlier braking and lower peak
    // lateral acceleration on slippery surfaces. Only the advisory profile
    // changes. A human driver retains full control of steering and pedals.
    let wet=ATMOSPHERE.moisture;
    let cold=((25.-ATMOSPHERE.road)/28.).clamp(0.,1.);
    let traction=(1.-wet*(0.369+0.032*cold)-0.029*cold).max(0.55);
    let mut vel = 0f32;
    for j in (0..2 * N).rev() {
        let i = j % N;
        let r = &ROAD[i];
        let k = r[4] * 0.71 + r[12] * 0.29;
        let b = surveyed_bank(i as f32*len/N as f32, r, r[11] * 0.6);
        let accel = (9.68*traction - 9.81 * b * k.signum()).max(3.9);
        // A crest unloads the outside tyre just when it has to turn the car.
        // Estimate vertical curvature over the next wheel-load transition,
        // well above the scale of the LiDAR noise and individual bumps.
        let d = (20. * N as f32 / len).round() as usize;
        let rise = 2. * r[2] - ROAD[(i + N - d) % N][2] - ROAD[(i + d) % N][2];
        let crest = (rise / (d as f32 * len / N as f32).powi(2)).clamp(0., 0.0026);
        let apex = (accel / (k.abs() + 0.00014 + crest * 1.39)).sqrt();
        vel = (vel * vel + 15.3 * traction * len / N as f32)
            .sqrt()
            .min(apex)
            .min(79.*traction.sqrt());
        LIMIT[i] = vel;
    }
}
// A passing side is a short-lived intention. Car positions and velocity
// are never overwritten by this logic. Only request steering and pedals.
#[derive(Default, Copy, Clone)]
struct Passing {
    side: f32,
    hold: f32,
    mix: f32,
}
static mut PASS: [Passing; 8] = [Passing {
    side: 0.,
    hold: 0.,
    mix: 0.,
}; 8];

fn lane_speed(a: &State) -> f32 {
    a.v * a.heading.sin() + a.side * a.heading.cos()
}
// Treat a slow or stranded human separately. Form one queue on the
// unobstructed side. An AI cannot infer that a stalled car will move.
unsafe fn obstruction(c: &State, p: &State, manual: bool) -> Option<(f32, f32)> {
    if !manual || p.finish > 0. || p.v.abs() > 4.6 {
        return None;
    }
    let gap = race_gap(p.s - c.s);
    if gap < -13. || gap > (c.v.max(0.).powi(2) / 10.8 + 58.).max(198.) {
        return None;
    }
    let side = if p.lane > 0. { -1. } else { 1. };
    Some((gap, side))
}
unsafe fn battle(prev: &[State; 8], manual: bool) {
    let old = PASS;
    for (i, c) in prev.iter().enumerate() {
        if c.finish > 0. || (manual && i == 0) {
            PASS[i] = Passing::default();
            continue;
        }
        let mut intent = old[i];
        let on_side = if c.lane.abs() > 0.18 {
            c.lane.signum()
        } else if i % 2 == 0 {
            1.
        } else {
            -1.
        };
        if intent.side == 0. {
            intent.side = on_side
        }
        let mut weight = 0f32;
        let mut closest = 100.;
        let mut opp_clear = true;
        let mut catch = false;
        let mut side_rival = 0.;
        let mut overlap = 10.;
        for (j, b) in prev.iter().enumerate() {
            if j == i || b.finish > 0. {
                continue;
            }
            let gap = race_gap(b.s - c.s);
            let closing = (c.v - b.v) * gap.signum();
            let distance = gap.abs();
            let search = if gap >= 0. { 33. } else { 25. } + closing.clamp(0., 20.) * 1.9;
            if distance > search + 5. {
                continue;
            }
            weight = weight.max(((search - distance) / 12.).clamp(0., 1.));
            let lat = b.lane - c.lane;
            if distance < overlap && lat.abs() > 1.25 {
                side_rival = -lat.signum();
                overlap = distance;
            }
            let target = if old[j].mix > 0.15 {
                old[j].side
            } else {
                b.lane.signum()
            };
            let near =
                gap < 16.0 + (c.v - b.v).max(0.) * 1.25 && gap > -12. - (b.v - c.v).max(0.) * 1.25;
            if near && (b.lane * intent.side < 0.61 || target * intent.side < 0.) {
                opp_clear = false
            }
            if gap > 0.
                && gap < closest
                && (target * intent.side > 0. || b.lane * intent.side > 0.67)
            {
                closest = gap;
                catch = (c.v - b.v) > 0.33 || gap < 11.2;
            }
        }
        intent.hold = (intent.hold - DT).max(0.);
        if side_rival != 0. {
            intent.side = side_rival;
            intent.hold = 0.75;
        } else if intent.hold == 0. && intent.mix > 0.42 && opp_clear && catch && closest < 29. {
            intent.side *= -1.;
            intent.hold = 2.55;
        }
        intent.mix += clamp(
            weight - intent.mix,
            if weight > intent.mix {
                2.9 * DT
            } else {
                1.18 * DT
            },
        );
        if intent.mix < 0.01 {
            intent.side = on_side;
        }
        if let Some((_, side)) = obstruction(c, &prev[0], manual) {
            intent.side = side;
            intent.hold = 0.56;
            intent.mix = 1.;
        }
        PASS[i] = intent;
    }
}
// A corner changes progress along the median even at constant road
// speed. Allow 6.75 m/s² of relative braking and cap the small-gap
// response to keep the speed demand continuous near equilibrium.
fn following_speed(v: f32, lead: f32, gap: f32, length: f32) -> f32 {
    let target = length + 1.2 + 0.078 * v;
    let spare = gap - target;
    let closing = if spare > 0. {
        (spare * 0.80).min((lead * lead + 13.5 * spare).sqrt() - lead)
    } else {
        spare * 1.02
    };
    (lead + closing).max(0.)
}

#[cfg(test)]
mod traffic_tests {
    use super::*;
    #[test]
    fn close_the_gap_without_rear_ending_a_stationary_car() {
        let length = 4.85;
        for v in [4., 12., 25., 40., 64.] {
            let reserve = length + 1.2 + 0.078 * v;
            assert_eq!(following_speed(v, 0., length, length), 0.);
            for extra in [1., 5., 20., 71.] {
                let request = following_speed(v, 0., reserve + extra, length);
                assert!(request > 0. && request * request <= 13.5 * extra + 0.001);
            }
        }
    }
    #[test]
    fn match_the_speed_of_a_car_at_following_distance() {
        let length = 4.64;
        for v in [0., 10., 60.] {
            let gap = length + 1.2 + 0.078 * v;
            assert!((following_speed(v, v, gap, length) - v).abs() < 1e-4);
            assert!(following_speed(v, v, gap + 4., length) > v);
            if v > 0. {
                assert!(following_speed(v, v, gap - 2., length) < v);
            }
        }
    }
    #[test]
    fn account_for_sideslip_when_testing_lane_changes() {
        let a = State {
            v: 22.,
            side: 1.5,
            heading: -0.08,
            ..Default::default()
        };
        assert!(lane_speed(&a) < 0.);
        assert!(lane_speed(&State { heading: 0., ..a }) > 0.);
    }
}
unsafe fn plan(
    c: &State,
    prev: &[State; 8],
    i: usize,
    ai: bool,
    rig: &[f32; 9],
    selected: usize,
    manual: bool,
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
    let intent = PASS[i];
    let lane = intent.side * 2.13;
    offset += (lane - offset) * intent.mix;
    let lateral_speed = lane_speed(c);
    let obstacle = obstruction(c, &prev[0], i > 0 && manual);
    let mut bypass = None;
    if let Some((gap, side)) = obstacle {
        let p = &prev[0];
        let other = DIMS[grid_id(selected, 0)];
        let lateral = other[8] * p.heading.cos().abs() + other[7] * p.heading.sin().abs();
        let room = (0.5 * (rig[8] + lateral) + side * p.lane).max(1.);
        let edge = ROAD[idx(p.s)][5] - 0.5 * rig[8];
        let target = room + (0.5 * (edge - room)).clamp(0.17, 0.86);
        let available = r[5].min(anticipation[5]) - 0.5 * rig[8];
        // Stay in the centre of the available pavement until it is
        // time to move out. Ease back in after clearing the obstacle.
        let enter = ((58. - gap) / 32.).clamp(0., 1.);
        let exit = ((gap + 13.) / 7.).clamp(0., 1.);
        let blend = enter * exit;
        let near = target.min(available - 0.28).min(4.80).max(0.);
        let line = 1.42f32.min(available - 1.03);
        let aim = line + blend * (near - line);
        let roll = if edge - room < 0.78 || p.heading.sin().abs() > 0.4 {
            7.5
        } else {
            11.5
        };
        limit = limit.min((roll * roll + 11.4 * (gap - 19.).max(0.)).sqrt());
        bypass = Some((side * aim, room, edge));
    }
    for (j, p) in prev.iter().enumerate() {
        if i == j || p.finish > 0. {
            continue;
        }
        let gap = race_gap(p.s - c.s);
        let lat = p.lane - c.lane;
        if gap > 0. && gap < 39. && lat.abs() < 2.7 {
            tow = tow.max(0.245 * (1. - gap / 39.) * (1. - lat.abs() / 2.7));
        }
        if !ai || gap <= 0. || gap > 95. {
            continue;
        }
        if j == 0 {
            if let (Some((_, side)), Some((_, need, max))) = (obstacle, bypass) {
                if max - need
                    < if prev[0].heading.sin().abs() > 0.40 {
                        0.59
                    } else {
                        0.23
                    }
                {
                    limit = limit.min(((gap - 6.) * 0.75).max(0.));
                } else if c.lane * side < need + 0.07 || lateral_speed * side < -1.0 {
                    limit = limit.min(((gap - 5.9) * 0.82).max(3.6));
                }
                continue;
            }
        }
        let other = DIMS[grid_id(selected, j)];
        let width = 0.5 * (rig[8] + other[8]);
        // While filing around an obstruction at walking speed,
        // reserve space for the swept corners of the next car.
        let length = 0.5 * (rig[7] + other[7]) + if bypass.is_some() { 0.95 } else { 0. };
        let clearance = lat.abs();
        let future = (lane_speed(p) - lateral_speed) * lat.signum();
        // When two lanes converge, reserve the time needed to shed the
        // closing velocity. A fixed 0.42 s preview only works for small
        // speed differences and cannot protect a closing car at turn-in.
        let turn = (1. - k * c.lane) / (1. - k * p.lane).max(0.66);
        let leader = p.v * turn.clamp(0.92, 1.08);
        let closing=(v-leader).max(0.);
        let relative_brake=6.75*(1.-0.24*ATMOSPHERE.moisture);
        let horizon=(0.24+closing/relative_brake).clamp(0.42,1.48);
        // Don't veto a passing lane for a distant car with a brief
        // lateral transient. Apply the extra look-ahead near a possible pass.
        let reserve=length+1.2+0.078*v+0.24*closing+0.5*closing*closing/relative_brake;
        let preview=0.42+(horizon-0.42)*edge_fade((reserve+4.-gap)/4.);
        let blocked = clearance + future.min(0.) * preview < width + 0.40;
        let crossing = PASS[j].side == intent.side && intent.mix > 0.2;
        if !blocked && !crossing {
            continue;
        }
        limit = limit.min(following_speed(v, leader, gap, length));
    }
    // An unassisted human only feels the wake.
    if !ai {
        return (0., 0., 0., tow, limit);
    }
    let wet=ATMOSPHERE.moisture;
    let wear=CORNER[i].iter().fold(0_f32,|m,w|m.max(w.wear));
    if wear>0.31 {
        limit*=tread_pace(fitment(grid_id(selected,i),0).race,wear,wet);
    }
    limit *= 1. - intent.mix * (k.abs() * (2.67+0.94*wet)).min(0.050);
    // Preview the available width before turn-in. The projected corner
    // of a yawed car can be significantly wider than its straight track.
    // Keep extra speed margin through narrow reversals when overtaking.
    let farther=road_at(c.s+v*1.16);
    let narrowest=r[5].min(anticipation[5]).min(farther[5]);
    let pinch=edge_fade((5.73-narrowest)/1.19);
    let twist=edge_fade((k.abs().max(anticipation[4].abs()).max(farther[4].abs())-0.0014)/0.0044);
    let rush=edge_fade((v-17.)/10.);
    limit*=1.-pinch*twist*rush*(0.022+0.013*intent.mix+0.018*wet);
    if wet>0.{
        // Estimate the expected loss of the actual steer tyres on the
        // rubbered line and carry some reserve for braking and yaw. The
        // road profile above already contains a generic wet correction.
        let profile=Footprint{clean:0.74,drain:0.30,..Default::default()};
        let estimate=profile.wet(fitment(grid_id(selected,i),0),&CORNER[i][0],v,ATMOSPHERE);
        let climate=wet*(0.364+0.021*wet);
        let deficit=((estimate.loss-climate)/(1.-climate)).clamp(0.,0.22);
        limit*=(1.-0.85*deficit).sqrt();
    }
    {
        // Reduce passing speed and smooth out the lateral request before
        // a narrow shoulder. Never apply this guard to the human controls.
        let projected = c.lane + lateral_speed * (0.48 + 0.113 * wet);
        let narrow = r[5].min(anticipation[5]);
        let sweep=0.5*(rig[8]*c.heading.cos().abs()+rig[7]*c.heading.sin().abs());
        let spare = narrow - (projected.abs() + sweep);
        if spare < 1.75 {
            let concern = ((1.75 - spare) / 1.75).clamp(0., 1.);
            offset -= (offset * 0.55 + projected.signum() * 0.55) * concern;
            limit *= 1. - (0.092 + 0.06*wet) * concern;
        }
        let quick = ((v - 29.) / 12.).clamp(0., 1.);
        limit *= 1. - quick * ((5.35 - narrow) * 0.028).clamp(0., 0.031);
    }
    // Preserve lateral authority while changing lanes on a bend. Braking
    // at the edge cannot remove a transverse velocity instantly. Reserve
    // room for the projected front corner, steering response and the
    // distance needed to cancel the cross-track velocity. Modify only
    // the requested path, never the measured pose or tyre forces.
    if bypass.is_none() {
        let side=lateral_speed.signum();
        let speed=lateral_speed.abs();
        let width=r[5].min(anticipation[5]).min(farther[5]);
        let run=(width-0.5*rig[8]-0.58-side*c.lane).max(0.);
        let demand=(k*0.42+anticipation[4]*0.58)*v*v;
        let difficult=(-side*demand).max(0.);
        let spare=(4.55-0.43*difficult-1.2*wet).clamp(1.45,4.55);
        let need=0.49*speed+0.5*speed*speed/spare;
        let steer_now=edge_fade((need+1.12-run)/1.46)*edge_fade(speed/1.0);
        let goal=c.lane-side*(0.85+0.32*speed);
        offset-=side*((offset-goal)*side).max(0.)*steer_now;
        limit*=1.-0.035*steer_now*twist;
    }
    offset = if let Some((aim, _, _)) = bypass {
        aim
    } else {
        clamp(offset, bound)
    };
    let desired = if c.s < 14. && SCORE[i][0] == 0. && bypass.is_none() {
        0.
    } else {
        let lane_change = clamp((offset - c.lane) / ahead, (2.91 / (v + 4.)).min(0.127));
        lane_change
            * if SCORE[i][0] == 0. && bypass.is_none() {
                ((c.s - 14.) / 46.).clamp(0., 1.)
            } else {
                1.
            }
    };
    let next = ROAD[idx(c.s + v * 0.137)][4];
    let k_ref = (0.37 * k + 0.63 * next) / (1. - k * c.lane).max(0.67);
    let yaw = k_ref * v;
    let steer = ((rig[0] + 0.00031 * v * v) * k_ref).atan() + (desired - c.heading) * 0.618
        - c.side * 0.19 / v.max(8.)
        - 0.128 * (c.yaw - yaw);

    let gas = ((limit - v) * 0.79).clamp(0., 1.);
    let stop = ((v - limit) * 0.53).clamp(0., 1.);
    (steer, gas, stop, tow, limit)
}
// An automatic driver must allow for the installed tread. Lateral
// demand is v^2/R and the existing brake envelope is in v^2. Scale
// both consistently with the lesser remaining force at the four tyres.
// Keep additional reserve for loss of lateral stiffness during turn-in,
// especially on wet pavement. Never change grip, steering or position.
fn remaining_force(race:bool,wear:f32)->f32{
    if race {1.-0.243*edge_fade((wear-0.37)/0.63)}
    else {1.-0.055*edge_fade((wear-0.51)/0.49)}
}
fn tread_pace(race:bool,wear:f32,wet:f32)->f32{
    let force=remaining_force(race,wear);
    let spent=edge_fade((wear-0.31)/0.69);
    (force*(1.-spent*((if race{0.099}else{0.026})+0.048*wet))).sqrt()
}
#[cfg(test)]mod tread_plan_tests{
    use super::*;
    #[test]fn speed_budget_is_monotone(){
        for race in [false,true]{
            for wet in [0.,0.5,1.]{
                let mut prev=1.;
                for k in 0..=100{
                    let x=k as f32*0.01;
                    let f=tread_pace(race,x,wet);
                    assert!(f<=prev&&f>0.75);
                    assert!(f*f<=remaining_force(race,x)+0.000002);
                    if k<=30{assert_eq!(f,1.);}
                    if k>=80{assert!(f<0.985);}
                    prev=f;
                }
            }
        }
    }
    #[test]fn water_and_casing_changes(){
        assert!(tread_pace(true,0.90,0.)<tread_pace(false,0.90,0.));
        assert!(tread_pace(false,0.95,1.)<tread_pace(false,0.95,0.));
    }
}
