// The car files supply extents and a wheelbase. Effective areas and centres
// of pressure are race setup choices, not tunnel data from the film.
#[derive(Default, Clone, Copy)]
struct Aero {
    travel: f32,
    raising: bool,
}
static mut LIDS: [Aero; 8] = [Aero {
    travel: 0.,
    raising: false,
}; 8];
static mut AIR: [[f32; 4]; 8] = [[0.; 4]; 8];
#[no_mangle]
pub unsafe extern "C" fn aero_data() -> *mut f32 {
    AIR.as_mut_ptr() as *mut f32
}
impl Aero {
    fn act(&mut self, speed: f32) -> f32 {
        // Separate thresholds keep the ram from chattering under a brief lift.
        if speed > 120.0 / 3.6 {
            self.raising = true;
        } else if speed < 60.0 / 3.6 {
            self.raising = false;
        }
        self.travel =
            (self.travel + if self.raising { DT / 1.26 } else { -DT / 1.54 }).clamp(0., 1.);
        self.travel * self.travel * (3. - 2. * self.travel)
    }
    fn sample(&mut self, model: usize, s: &State, tow: f32) -> [f32; 4] {
        let wing = if model == 5 { self.act(s.v) } else { 0. };
        // Crossflow is lateral air velocity in chassis axes, not the heading
        // error relative to the path. Nominal air density is 1.225 kg/m^3.
        let cross = (s.side.abs() / (3.0 + s.v.abs())).min(0.664);
        let q = 0.6125 * (s.v * s.v + s.side * s.side);
        if let Some(car) = factory(model) {
            // Signed lift areas. Positive is downward. Pitch redistributes
            // the load without changing the total force.
            let pressure = q * (1. - tow * 0.62) * (1. - (cross * 0.69).min(0.5));
            let trim = (s.pitch * 0.44).clamp(-0.045, 0.045);
            let lift_f = pressure * (car.aero_f - trim);
            let lift_r = pressure * (car.aero_r + trim);
            return [
                0.,
                q * (car.cd_area + 0.53 * cross * cross) * (1. - tow),
                lift_f,
                lift_r,
            ];
        }
        let area = [0.68, 0.92, 0.81, 0.89, 0.71, 0.594, 0.95, 0.70][model] + 0.042 * wing;
        let smooth = [1.05, 0.65, 1.23, 0.43, 1.65, 0.382, 0.36, 1.55][model];
        // A moving tail transfers its incremental downforce to the rear pair.
        let balance = [0.414, 0.438, 0.392, 0.463, 0.478, 0.485, 0.46, 0.418][model];
        let pitch_shift = (s.pitch * 0.77).clamp(-0.046, 0.046);
        let ride = (1.0 - s.heave.abs() * 1.2).clamp(0.86, 1.);
        let a = q * (1. - tow * 0.62) * (1. - (cross * 0.69).min(0.5));
        let base = smooth * a * ride;
        let front = base * (balance - pitch_shift);
        let back = (base - front) + 0.218 * wing * a;
        let drag = q * (area + 0.53 * cross * cross) * (1.0 - tow);
        [wing, drag, front, back]
    }
}

#[cfg(test)]
mod aerodynamic_tests {
    use super::*;
    #[test]
    fn ram_is_stable_at_threshold() {
        let mut a = Aero::default();
        for _ in 0..300 {
            assert_eq!(a.act(31.), 0.);
        }
        for _ in 0..200 {
            a.act(35.);
        }
        for _ in 0..300 {
            assert_eq!(a.act(28.), 1.);
        }
        for _ in 0..200 {
            a.act(14.);
        }
        assert_eq!(a.act(19.), 0.);
    }
    #[test]
    fn deployment_changes_only_rear_load_and_drag_at_fixed_speed() {
        let s = State {
            v: 30.,
            ..Default::default()
        };
        let a = Aero::default().sample(5, &s, 0.);
        let b = Aero {
            travel: 1.,
            raising: true,
        }
        .sample(5, &s, 0.);
        assert_eq!(a[0], 0.);
        assert_eq!(b[0], 1.);
        assert!(a[1] < b[1] && a[3] < b[3]);
        assert_eq!(a[2], b[2]);
    }
    #[test]
    fn pressure_and_slipstream() {
        let v = |x: f32| State {
            v: x,
            ..Default::default()
        };
        let mut a = Aero::default();
        for id in [0usize, 1, 2, 3, 4, 6, 7] {
            let low = a.sample(id, &v(20.), 0.);
            let high = a.sample(id, &v(40.), 0.);
            let wake = a.sample(id, &v(40.), 0.15);
            for j in 1..4 {
                assert_eq!(low[j] * 4.0, high[j]);
                assert!(wake[j] < high[j]);
            }
        }
    }
}
