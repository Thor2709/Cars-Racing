// One independent bank per side of the exposed V8. Model the visible
// fraction of a 720-degree cycle at the outlet. This is a visual proxy,
// separate from the fuel, pressure and ignition cut in Drive::update.
use std::f32::consts::TAU;
const CYCLE: f32 = TAU * 2.;
// Conventional cross-plane 1-8-4-3-6-5-7-2, assumed. The glTF lists
// both banks from back to front. Cylinder 1 is at the front of bank 0.
const ORDER: [usize; 8] = [1, 8, 4, 3, 6, 5, 7, 2];
const BANKS: [usize; 8] = [7, 5, 3, 1, 8, 6, 4, 2];
fn outputs(angle: f32, rev_hz: f32, flash: f32) -> [f32; 8] {
    let mut heat = [0.; 8];
    if flash <= 0.022 {
        return heat;
    }
    let flow = ((flash - 0.28) / 0.63).clamp(0., 1.);
    let boost = flow * flow * (3. - 2. * flow);
    // A 133-degree opening delay plus about 1.04 m of hot tube.
    // Eight quadrature points spread the pulse across a short exposure.
    let delay = 133. / 720. + 0.5 * rev_hz * (1.04 / 487.);
    let centre = (angle / CYCLE - delay).rem_euclid(1.);
    let window = 0.5 * rev_hz.clamp(0., 160.) / 228.;
    for (event, cylinder) in ORDER.iter().enumerate() {
        let slot = BANKS.iter().position(|c| c == cylinder).unwrap();
        let mut sum = 0.;
        for sample in 0..8 {
            let u = centre + window * ((sample as f32 + 0.5) * 0.125 - 0.5);
            let age = (u - event as f32 * 0.125).rem_euclid(1.);
            // Fast rise, longer fall, with glow across the exhaust stroke.
            let rise = (age * 18.).min(1.);
            let tail = (1. - ((age - 0.176) / 0.446).max(0.)).max(0.);
            sum += rise * tail * tail;
        }
        let pulse = (sum * 0.125).sqrt();
        heat[slot] = (0.075 + 1.185 * pulse) * (1. - boost) + (0.931 + 0.139 * pulse) * boost;
    }
    heat
}
// Fixed scratch view. The renderer consumes all eight values before sampling
// the next car. No change to the chassis or 24-float drive telemetry layouts.
static mut HEADER_OUTPUT: [f32; 8] = [0.; 8];
#[no_mangle]
pub unsafe extern "C" fn header_output(angle: f32, rev_hz: f32, flash: f32) -> *const f32 {
    HEADER_OUTPUT = outputs(angle, rev_hz, flash);
    std::ptr::addr_of!(HEADER_OUTPUT).cast()
}
#[cfg(test)]
mod header_tests {
    use super::*;
    #[test]
    fn crossover_and_cut() {
        assert_eq!([0.; 8], outputs(0., 120., 0.));
        for h in [0., 23., 52., 84., 116., 133.] {
            for t in 0..128 {
                let phase = t as f32 * CYCLE / 128.;
                let low = outputs(phase, h, 0.17);
                let repeat = outputs(phase + CYCLE, h, 0.17);
                let high = outputs(phase, h, 1.);
                for slot in 0..8 {
                    assert!((low[slot] - repeat[slot]).abs() < 0.0001);
                    assert!((0.074..1.261).contains(&low[slot]));
                    assert!((0.93..1.071).contains(&high[slot]));
                }
            }
        }
    }
    #[test]
    fn independent_pipes_follow_the_crank() {
        for j in 0..8 {
            let a = (j as f32 * 0.125 + 133. / 720. + 0.11) * CYCLE;
            let bank = outputs(a, 0., 0.16);
            let peak = bank.iter().position(|&e| e > 1.259).unwrap();
            assert_eq!(BANKS[peak], ORDER[j]);
            assert!(bank[(peak + 4) % 8] < bank[peak]);
        }
    }
}
