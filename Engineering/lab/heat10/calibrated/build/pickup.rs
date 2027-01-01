// Cosmetic race history. Indexed by entry (not chassis number).
// Channels: thrown rubber, stone chips, left deposits, right deposits.
// The two sides source the surface under each wheel independently.
static mut FILM: [[f32; 4]; 8] = [[0.; 4]; 8];
#[no_mangle]
pub unsafe extern "C" fn residue() -> *const [f32; 4] {
    FILM.as_ptr()
}

fn collect_mass(
    row: &mut [f32; 4],
    w: usize,
    kind: u8,
    speed: f32,
    usage: f32,
    tow: f32,
    heat: f32,
) {
    let travel = DT * speed.max(0.);
    if travel <= 0. {
        return;
    }
    let fast = (speed / 54.).clamp(0., 1.5);
    let hot = ((heat - 62.) / 36.).clamp(0., 1.);
    let throw = (usage * usage * (0.66 + 0.34 * hot) + 0.087 + 3.27 * tow) * fast;
    row[0] += (1. - row[0]) * travel * throw * 0.000076;
    let grit = match kind {
        2 => 0.043,
        1 => 0.024,
        _ => 0.,
    };
    row[1] += (1. - row[1]) * travel * (0.000024 * fast * fast * (0.57 + tow) + grit * 0.061);
    let side = 2 + (w & 1);
    // A portion of the dust drops away with speed. Chips and rubber stay.
    row[side] += (1. - row[side]) * travel * (grit + 0.000012 * usage);
    row[side] *= (1. - travel * 0.000129 * fast).max(0.);
}
#[cfg(test)]
mod pickup_check {
    use super::*;
    #[test]
    fn directional_spray() {
        let mut gravel = [0.; 4];
        let mut road = [0.; 4];
        let mut wake = [0.; 4];
        let mut idle = [0.; 4];
        for _ in 0..265 {
            for w in 0..4 {
                collect_mass(
                    &mut gravel,
                    w,
                    if w == 3 { 2 } else { 0 },
                    20.,
                    0.61,
                    0.,
                    65.,
                );
                collect_mass(&mut road, w, 0, 20., 0.61, 0., 65.);
                collect_mass(&mut wake, w, 0, 20., 0.61, 0.189, 65.);
                collect_mass(&mut idle, w, 2, 0., 1.4, 0.2, 86.);
            }
        }
        assert_eq!(idle, [0.; 4]);
        assert!(gravel[3] > 0.64 && gravel[2] < 0.01);
        assert!(wake[0] > road[0]);
        assert!(gravel[1] > road[1]);
        for _ in 0..50000 {
            collect_mass(&mut gravel, 3, 0, 77., 1.5, 0.2, 94.)
        }
        assert!(gravel[3] < 0.12 && gravel.iter().all(|v| (0.0..=1.0).contains(v)));
    }
}
