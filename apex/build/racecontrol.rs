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
static mut LENGTH_LAPS: u32 = 1;
// Completed laps, start of the current lap, last/best times, last three
// sectors and previous trap speed. Current splits retain the original ABI.
static mut SCORE: [[f32; 8]; 8] = [[0.; 8]; 8];
#[no_mangle]
pub unsafe extern "C" fn distance_laps(laps: u32, level: f32) {
    LENGTH_LAPS = laps.clamp(1, 72);
    CONFIG.field = level.clamp(0.72, 1.025);
}
#[no_mangle]
pub unsafe extern "C" fn score_data() -> *const f32 {
    SCORE.as_ptr().cast()
}
unsafe fn race_gap(gap: f32) -> f32 {
    if gap > 0.5 * LEN {
        gap - LEN
    } else if gap < -0.5 * LEN {
        gap + LEN
    } else {
        gap
    }
}
unsafe fn progress(i: usize) -> f32 {
    let c = &CARS[i];
    if c.finish > 0. {
        LENGTH_LAPS as f32 * LEN - FINISH_GAP
    } else {
        c.s + SCORE[i][0] * LEN
    }
}
#[no_mangle]
pub unsafe extern "C" fn rank_of(slot: usize) -> u32 {
    if slot >= 8 {
        return 0;
    }
    let a = CARS[slot];
    1 + (0..8)
        .filter(|&i| {
            if i == slot {
                return false;
            }
            let b = CARS[i];
            if b.finish > 0. {
                a.finish == 0. || b.finish < a.finish || b.finish == a.finish && i < slot
            } else if a.finish > 0. {
                false
            } else {
                progress(i) > progress(slot) || progress(i) == progress(slot) && i < slot
            }
        })
        .count() as u32
}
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
    SCORE.fill([0.; 8]);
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
        let score = &mut SCORE[i];
        if c.finish > 0. {
            finished = true;
            continue;
        }
        if card[3] == 0. && s < TRAP && c.s >= TRAP {
            let frac = ((TRAP - s) / (c.s - s).max(1e-5)).clamp(0., 1.);
            card[3] = 3.6 * (prev[i].v + frac * (c.v - prev[i].v));
        }
        if card[0] == 0. && c.s >= FIRST_BEAM {
            card[0] = time_at(s, c.s, FIRST_BEAM) - score[1];
        }
        if card[1] == 0. && c.s >= SECOND_BEAM {
            card[1] = time_at(s, c.s, SECOND_BEAM) - score[1] - card[0];
        }
        if c.s >= LEN - FINISH_GAP && s < LEN - FINISH_GAP {
            let at = time_at(s, c.s, LEN - FINISH_GAP);
            let lap = at - score[1];
            card[2] = lap - card[0] - card[1];
            score[0] += 1.;
            score[1] = at;
            score[2] = lap;
            if score[3] == 0. || lap < score[3] {
                score[3] = lap;
            }
            score[4..8].copy_from_slice(card);
            if score[0] >= LENGTH_LAPS as f32 {
                c.finish = at;
            } else {
                c.s -= LEN;
                card.fill(0.);
            }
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
