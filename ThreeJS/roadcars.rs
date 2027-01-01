// The base simulation has eight grid positions. The catalogue, the grid
// and the rotating state arrays have different lengths. A single mapping
// is exported to the renderer, timing board and all collision code.
#[derive(Clone, Copy)]
struct Variant {
    mass: f32,
    balance: f32,
    cd_area: f32,
    aero_f: f32,
    aero_r: f32,
    h_cg: f32,
    freq_f: f32,
    freq_r: f32,
    friction: f32,
    long_ratio: f32,
    roll: f32,
    kw: f32,
    rated: f32,
    peak: f32,
    onset: f32,
    idle: f32,
    launch: f32,
    upshift: f32,
    cut: f32,
    duration: f32,
    eff: f32,
    lag: f32,
    unboosted_loss: f32,
    coast: f32,
    split: f32,
    final_drive: f32,
    governor: f32,
    converter: bool,
    gears: &'static [f32],
    curve: &'static [(f32, f32)],
}
include!("packed/production.rs");
const FILM_COUNT: usize = 8;
const FLEET: usize = FILM_COUNT + FACTORY.len();
// Keep the two catalogues independent of grid size. A mixed race
// alternates from the selected entry and wraps inside each group.
static mut MIXED: bool = false;
#[no_mangle]
pub unsafe extern "C" fn use_mixed(yes: i32) {
    MIXED = yes != 0;
}
#[no_mangle]
pub unsafe extern "C" fn grid_id(pick: usize, slot: usize) -> usize {
    lineup(pick % FLEET, slot % 8, MIXED)
}
fn lineup(pick: usize, slot: usize, mix: bool) -> usize {
    let road = pick >= FILM_COUNT;
    let start = if road { pick - FILM_COUNT } else { pick };
    let same = !mix || slot % 2 == 0;
    let offset = if mix { slot / 2 } else { slot };
    let next = start + offset + usize::from(!same && road);
    if same == road {
        FILM_COUNT + next % FACTORY.len()
    } else {
        next % FILM_COUNT
    }
}
fn factory(id: usize) -> Option<&'static Variant> {
    FACTORY.get(id.wrapping_sub(FILM_COUNT))
}
const RPM_PER_RAD: f32 = 60. / std::f32::consts::TAU;
impl Variant {
    // Piecewise measured/estimated full-load torque. Interpolation is
    // capped by the rated power envelope even between authored samples.
    fn tq(&self, rev: f32) -> f32 {
        if rev >= self.cut + 100. {
            return 0.;
        }
        for p in self.curve.windows(2) {
            let [(a, ta), (b, tb)] = [p[0], p[1]];
            if rev <= b {
                let t = ta + (tb - ta) * ((rev - a) / (b - a)).clamp(0., 1.);
                let ceiling = self.kw * 1000. * RPM_PER_RAD / rev.max(1.);
                return t.min(ceiling).min(self.peak);
            }
        }
        0.
    }
    fn rate(&self, front: bool) -> f32 {
        let share = if front {
            self.balance
        } else {
            1. - self.balance
        };
        let freq = if front { self.freq_f } else { self.freq_r };
        self.mass * 0.5 * share * (freq * std::f32::consts::TAU).powi(2)
    }
    fn damping(&self, front: bool, compression: bool) -> f32 {
        let freq = if front { self.freq_f } else { self.freq_r };
        let zeta = if compression { 0.326 } else { 0.48 };
        zeta / (std::f32::consts::PI * freq)
    }
    fn speed_margin(&self) -> f32 {
        (self.friction / 1.35).sqrt().clamp(0.785, 1.)
    }
}
// rpm, crank kW, delivered Nm, turbo fill, front drive fraction,
// overall ratio, fraction transmitted during the shift, speed limiter.
#[repr(C)]
#[derive(Clone, Copy, Default)]
struct Shaft {
    rpm: f32,
    power: f32,
    nm: f32,
    boost: f32,
    front: f32,
    ratio: f32,
    engaged: f32,
    limiter: f32,
}
static mut SHAFT: [Shaft; 8] = unsafe { std::mem::zeroed() };
#[no_mangle]
pub unsafe extern "C" fn power_data() -> *const f32 {
    SHAFT.as_ptr().cast()
}
#[no_mangle]
pub extern "C" fn catalogue_len() -> usize {
    FLEET
}
#[no_mangle]
pub extern "C" fn full_load(id: usize, rev: f32) -> f32 {
    factory(id).map_or(0., |v| v.tq(rev.max(0.)))
}
impl Shaft {
    fn transmit(
        &mut self,
        id: usize,
        v: &Variant,
        s: &mut State,
        d: &mut Drive,
        rig: &[f32; 9],
        gas: f32,
        tow: f32,
    ) -> f32 {
        let p2=id==15;
        let input=gas.clamp(0.,1.);
        let old_rpm=self.rpm.max(v.idle);
        d.wake = tow;
        d.pedal += clamp(
            input - d.pedal,
            DT * if input > d.pedal {if p2{4.7}else{9.5}} else { 15. },
        );
        let gas = d.pedal;
        let f = 0.5 * (s.spin[0] * rig[3] + s.spin[1] * rig[4]);
        let r = 0.5 * (s.spin[2] * rig[5] + s.spin[3] * rig[6]);
        // Vary the transfer case split under acceleration. A small rear
        // overspeed sends additional torque to the front differential.
        if v.split > 0. {
            let base = v.split - (s.ax * v.h_cg / (9.81 * rig[0])).clamp(-0.12, 0.19);
            let slip = (r - f) / s.v.max(4.);
            let target = if p2 {
                // The P2 rear coupling vents under braking. It is front
                // biased at cruise and reacts to wheel-speed imbalance
                // and launch torque before reaching a near-even split.
                if s.brake>0.013 {1.}else{
                    (base-0.104*gas + 2.38*slip.min(0.) + 0.43*slip.max(0.)).clamp(0.50,1.)
                }
            } else {
                (base + 1.41 * slip).clamp(0.14, 0.67)
            };
            if self.rpm == 0. {
                self.front = v.split;
            }
            self.front += clamp(target-self.front,DT*if p2&&s.brake>0.013{16.}else{6.});
        } else {
            self.front = 0.
        }
        let radius = (rig[3] * self.front + rig[5] * (1. - self.front)) * 0.998;
        let wheel = f * self.front + r * (1. - self.front);
        let mean_speed = (0.68 * wheel + 0.32 * s.v).max(0.);
        let rpm_in = mean_speed / radius * RPM_PER_RAD * v.final_drive;
        let mut gear = ((s.gear as usize).max(1) - 1).min(v.gears.len() - 1);
        d.shift = (d.shift - DT).max(0.);
        let top = v.gears.len() - 1;
        // Gear choice follows estimated road speed when the driven wheels
        // spin or lock. Actual engine revs still follow the shaft below.
        let target_in = (s.v.max(0.) * RPM_PER_RAD * v.final_drive) / radius;
        let selector = rpm_in.clamp(0.95 * target_in, 1.069 * target_in);
        let driven = selector * v.gears[gear];
        // Choose the next gear where tractive effort crosses over, subject
        // to the rev limit. Use separate up/down thresholds for hysteresis.
        let lift = if v.converter {
            (1. - gas) * v.upshift * 0.29
        } else {
            0.
        };
        let mut shift_up = false;
        if d.shift == 0. && gear < top {
            let next = v.gears[gear + 1];
            let crossover = driven > v.rated
                && v.tq(selector * next) * next > v.tq(driven) * v.gears[gear] * 1.008;
            let pump_limit=p2 && gas>0.05 && self.rpm>v.upshift-32. && driven>v.upshift*0.76;
            if driven >= v.upshift - lift || crossover || pump_limit {
                gear += 1;
                shift_up = true;
                d.shift = v.duration;
            }
        }
        if d.shift == 0. && gear > 0 {
            let prior = selector * v.gears[gear - 1];
            let floor = (v.onset * 0.77).max(v.rated * 0.39);
            let kickdown = gas > 0.74
                && v.tq(prior) * v.gears[gear - 1] > v.tq(driven) * v.gears[gear] * 1.105;
            if prior < (v.upshift - lift) * if p2 {0.816} else {0.897} && (driven < floor || kickdown || s.brake > 0.2) {
                gear -= 1;
                d.shift = v.duration * 0.63;
            }
        }
        s.gear = (gear + 1) as f32;
        self.ratio = v.gears[gear] * v.final_drive;
        let coupled = rpm_in * v.gears[gear];
        let launch = if gear == 0 {
            v.idle + (v.launch - v.idle) * gas
        } else {
            v.idle
        };
        // The five-speed carries hydrodynamic slip in first and second.
        // Partial/full lock is permitted only in 3–5. Pressure, torque
        // ratio and throttle schedules are estimates, not a factory map.
        let flow_speed=if p2{
            let open=if gear<2{1.}else{edge_fade((gas-0.60)/0.40)*0.24};
            coupled*(1.+open*gas*(0.152-0.055*edge_fade((coupled-2300.)/2800.)))
        }else{coupled};
        let target = flow_speed.max(launch).clamp(v.idle, v.cut + 270.);
        if self.rpm == 0. {
            self.rpm = v.idle;
        }
        let t = if d.shift > 0. {
            0.044
        } else if coupled > launch {
            0.018
        } else {
            0.076
        };
        self.rpm += (target - self.rpm) * DT / (t + DT);
        s.rev = self.rpm / v.cut;
        d.phase = (d.phase + DT * self.rpm / RPM_PER_RAD) % std::f32::consts::TAU;
        if v.lag > 0. {
            let fill = gas * ((self.rpm - v.idle) / (v.onset - v.idle)).clamp(0., 1.);
            if shift_up {
                self.boost *= if v.converter { 0.93 } else { 0.69 };
            }
            self.boost += (fill - self.boost) * DT
                / (DT
                    + if fill > self.boost {
                        v.lag
                    } else {
                        v.lag * 0.48
                    });
        }
        let spool = 1. - v.unboosted_loss * (1. - self.boost);
        self.limiter = if v.governor > 0. {
            ((s.v - v.governor + 0.066) / 0.49).clamp(0., 1.)
        } else {
            0.
        };
        let converter = v.converter;
        let cut = if d.shift <= 0. {
            1.
        } else {
            let u = d.shift / v.duration;
            let engagement = 1. - (u * 5.).min(1.);
            let residual = if converter { 0.39 } else { 0.032 };
            residual + (1. - residual) * engagement
        };
        let freewheel =
            (1. - ((coupled - v.cut + 70.) / 100.).clamp(0., 1.)).min(1. - self.limiter);
        self.engaged = cut;
        self.nm = v.tq(self.rpm) * gas * spool * freewheel;
        self.power = self.nm * self.rpm / (1000. * RPM_PER_RAD);
        // The converter multiplies torque only while the input shaft turns
        // faster than the wheels. Bound it by the available engine power.
        let slip = (self.rpm / coupled.max(5.) - 1.).max(0.);
        let mult = if converter {
            1. + (slip * 0.54).min(0.71)
        } else {
            1.
        };
        // Only accelerating shaft components absorb power. Engine
        // braking is handled in the coast branch. Never create energy
        // by returning flywheel speed during an automatic gear change.
        let crank_inertia=match id{
            8=>0.170,9=>0.171,10=>0.215,11=>0.224,12=>0.152,13=>0.160,
            14=>0.245,15=>0.235,_=>0.209
        };
        let accel=((self.rpm-old_rpm)/(DT*RPM_PER_RAD)).clamp(0.,440.);
        let coupling=edge_fade((coupled/v.launch-0.48)/0.55);
        let inertial=(crank_inertia*accel*coupling).min(self.nm*0.27);
        let torque_ratio=if p2{
            let ratio=(coupled/self.rpm.max(1.)).clamp(0.,1.);
            (1.+0.86*(1.-ratio).powf(2.17)).min(mult)
        }else{mult};
        let torque=(self.nm-inertial)*torque_ratio;
        let work_limit = self.power * 1000. / mean_speed.max(0.01);
        (torque * self.ratio / radius).min(work_limit) * v.eff * cut
    }
}

#[cfg(test)]
mod road_car_tests {
    use super::*;
    #[test]
    fn power_and_torque_envelopes() {
        for v in FACTORY {
            let mut pk = 0f32;
            let mut tr = 0f32;
            for r in 0..v.cut as i32 + 110 {
                let n = v.tq(r as f32);
                pk = pk.max(n * r as f32 / (1000. * RPM_PER_RAD));
                tr = tr.max(n);
                assert!(n >= 0. && n <= v.peak + 0.001);
            }
            assert!((pk - v.kw).abs() < 0.005 && (tr - v.peak).abs() < 0.005);
            assert!((v.tq(v.rated) * v.rated / (1000. * RPM_PER_RAD) - v.kw).abs() < 0.002);
            assert_eq!(v.tq(v.cut + 101.), 0.);
        }
    }
    #[test]
    fn lineup_always_has_eight_distinct_cars() {
        for picked in 0..FLEET {
            for mixed in [true, false] {
                let mut used = [false; FLEET];
                assert_eq!(lineup(picked, 0, mixed), picked);
                for i in 0..8 {
                    let m = lineup(picked, i, mixed);
                    assert!(!used[m]);
                    assert_eq!(
                        m >= FILM_COUNT,
                        (picked >= FILM_COUNT) ^ (mixed && i % 2 != 0)
                    );
                    used[m] = true;
                }
            }
        }
    }
    #[test]
    fn suspension_signs_and_balance() {
        for v in FACTORY {
            for front in [true, false] {
                assert!(v.rate(front) > 11000. && v.rate(front) < 105000.);
                assert!(v.damping(front, false) > v.damping(front, true));
            }
            let a = (1. - v.balance) * 2.7;
            let b = -v.balance * 2.7;
            assert!((v.balance * a + (1. - v.balance) * b).abs() < 1e-5);
        }
    }
}
