// Local race logic, not a model of every real-world flag procedure.
// Coordinates in metres measured along the fitted road. See track/stations.py.
const PANELS: [f32; 18] = [
    -55.74, 243.8, 471., 615.8, 693.3, 937.3, 1144., 1468., 1678., 1867., 2128., 2379.6, 2627.7,
    2984., 3214., 3382., 3623.5, 3826.,
];
const TRAP: f32 = 166.6;
const FIRST_BEAM: f32 = 1425.3;
const SECOND_BEAM: f32 = 2877.3;
static mut STEPS: u32 = 0;
static mut LAMPS: [f32; 18] = [0.; 18];
static mut UNTIL: [f32; 18] = [0.; 18];
static mut SPLITS: [[f32; 4]; 8] = [[0.; 4]; 8];
#[no_mangle]
pub unsafe extern "C" fn signals() -> *const f32 {
    LAMPS.as_ptr()
}
#[no_mangle]
pub unsafe extern "C" fn timing() -> *const f32 {
    SPLITS.as_ptr().cast()
}
unsafe fn reset_officials() {
    STEPS = 0;
    LAMPS.fill(0.);
    UNTIL.fill(0.);
    SPLITS.fill([0.; 4]);
}
unsafe fn time_at(a: f32, b: f32, gate: f32) -> f32 {
    CLOCK - DT * ((b - gate) / (b - a).max(1e-5)).clamp(0., 1.)
}
unsafe fn control_cycle(prev: &[State; 8]) {
    let mut finished = false;
    for (i, c) in CARS.iter_mut().enumerate() {
        let s = prev[i].s;
        let card = &mut SPLITS[i];
        if card[3] == 0. && s < TRAP && c.s >= TRAP {
            let frac = ((TRAP - s) / (c.s - s).max(1e-5)).clamp(0., 1.);
            card[3] = 3.6 * (prev[i].v + frac * (c.v - prev[i].v));
        }
        if card[0] == 0. && c.s >= FIRST_BEAM {
            card[0] = time_at(s, c.s, FIRST_BEAM);
        }
        if card[1] == 0. && c.s >= SECOND_BEAM {
            card[1] = time_at(s, c.s, SECOND_BEAM) - card[0];
        }
        if c.finish == 0. && c.s >= LEN - FINISH_GAP {
            c.finish = time_at(s, c.s, LEN - FINISH_GAP);
            card[2] = c.finish - card[0] - card[1];
        }
        if c.finish > 0. {
            finished = true;
            continue;
        }
        let q = road_at(c.s);
        let excursion = c.lane.abs() > q[5] + 0.96;
        let stopped = c.v < 3.8 && CLOCK > 5.;
        let spin = c.heading.abs() > 0.42 && c.v > 5.;
        if excursion || stopped || spin {
            let n = PANELS.partition_point(|&p| p < c.s - 8.);
            let j = (n + 17) % 18;
            UNTIL[j] = CLOCK + 1.73;
        }
    }
    for j in 0..18 {
        LAMPS[j] = if j == 0 && finished {
            3.
        } else if UNTIL[j] > CLOCK {
            2.
        } else if (UNTIL[j] > 0. && UNTIL[j] + 1.28 > CLOCK) || CLOCK < 4.08 {
            1.
        } else {
            0.
        };
    }
}
