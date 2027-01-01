// Human controls are in the frame of the vehicle. There are no track,
// path, heading or advisory inputs to the driver's steering rack.
#[derive(Clone, Copy)]
struct Setup {
    steering: f32,
    speed_filter: f32,
    response: f32,
    brake_gain: f32,
    bias: f32,
    aids: u32,
    field: f32,
}
const ABS: u32 = 1;
const TRACTION: u32 = 2;
const STABILITY: u32 = 4;
const DEFAULTS: Setup = Setup {
    steering: 1.,
    speed_filter: 1.,
    response: 1.,
    brake_gain: 1.,
    bias: 0.,
    aids: 7,
    field: 1.,
};
static mut CONFIG: Setup = DEFAULTS;
static mut STABILITY_BRAKE: [f32;8]=[0.;8];
#[no_mangle]
pub unsafe extern "C" fn stability_brake(index: usize) -> f32 {
    STABILITY_BRAKE[index.min(7)]
}
static mut HANDBRAKE: bool = false;
#[no_mangle]
pub unsafe extern "C" fn handbrake(value: i32) {
    HANDBRAKE = value != 0;
}
#[no_mangle]
pub unsafe extern "C" fn controls(
    steering: f32,
    response: f32,
    speed_filter: f32,
    brake_gain: f32,
    bias: f32,
    aids: u32,
) {
    CONFIG.steering = steering.clamp(0.45, 1.65);
    CONFIG.speed_filter = speed_filter.clamp(0., 1.5);
    CONFIG.response = response.clamp(0.45, 1.8);
    CONFIG.brake_gain = brake_gain.clamp(0.5, 1.25);
    CONFIG.bias = bias.clamp(-0.12, 0.12);
    CONFIG.aids = aids & 7;
}
#[derive(Clone, Copy, Default)]
struct Human {
    rack: f32,
    brake: f32,
    reverse: bool,
    analog: bool,
}
static mut INPUT: Human = Human {
    rack: 0.,
    brake: 0.,
    reverse: false,
    analog: false,
};
#[no_mangle]
pub unsafe extern "C" fn control_device(continuous: i32, reverse: i32) {
    INPUT.analog = continuous != 0;
    INPUT.reverse = reverse != 0;
}
impl Human {
    fn angle(&mut self, cfg: Setup, axis: f32, speed: f32, wb: f32, grip: f32) -> f32 {
        let a = axis.clamp(-1., 1.);
        let returning = a * self.rack <= 0. || a.abs() < self.rack.abs();
        let slew = if self.analog {
            25.
        } else if returning {
            10.6
        } else {
            4.9
        };
        self.rack += clamp(a - self.rack, slew * cfg.response * DT);
        let x = self.rack;
        let shape = if self.analog { 0.39 } else { 0.51 };
        let demand = x * (1. - shape + shape * x * x);
        // Normalised input is the driver's requested rack displacement.
        // At speed, apply steering ratio only. No aiming toward the centreline.
        let lock = steering_lock(wb);
        let v = speed.abs();
        let a_ref = (10.7 * grip * cfg.steering).clamp(4.5, 26.);
        let k = cfg.speed_filter;
        let angle = lock * (wb + 0.00079 * k * v * v) / (wb + k * v * v * lock / a_ref);
        demand * angle.min(lock)
    }
    fn pressure(&mut self, cfg: Setup, brake: f32) -> f32 {
        let goal = (cfg.brake_gain * brake).clamp(0., 1.);
        self.brake += clamp(
            goal - self.brake,
            DT * if goal > self.brake { 10.3 } else { 17. },
        );
        self.brake
    }
}
fn shortest_arc(mut angle: f32) -> f32 {
    if angle > std::f32::consts::PI {
        angle -= std::f32::consts::TAU
    } else if angle < -std::f32::consts::PI {
        angle += std::f32::consts::TAU
    }
    angle
}
// Use the local median's actual turn to transform vehicle attitude into
// the next coordinate frame. A Frenet reference is not a steering command.
unsafe fn yaw_frame(s: f32, to: f32) -> f32 {
    let d = LEN / N as f32;
    let tangent = |t: f32| {
        let a = road_at(t - d);
        let b = road_at(t + d);
        (b[0] - a[0], b[1] - a[1])
    };
    let (x, y) = tangent(s);
    let (u, v) = tangent(to);
    let dot = x * u + y * v;
    if dot.abs() + (x * v - y * u).abs() > 1e-5 {
        (x * v - y * u).atan2(dot)
    } else {
        road_at(s)[4] * (to - s)
    }
}
#[no_mangle]
pub unsafe extern "C" fn recover_player() {
    let car = &mut CARS[0];
    if car.finish > 0. {
        return;
    }
    // Recover where the driver is stranded. Do not gain track distance.
    let width = (road_at(car.s)[5] - 1.8).max(0.);
    let mut lane = car.lane.clamp(-width, width);
    for p in &CARS[1..] {
        if race_gap(p.s - car.s).abs() < 7. && (p.lane - lane).abs() < 2.65 {
            lane = if p.lane > 0. { -width } else { width };
        }
    }
    *car = State {
        s: car.s,
        lane,
        gear: 1.,
        heat: car.heat,
        ..Default::default()
    };
    let (dust, temp, gas) = (FILM[0], DRIVE[0].surface, DRIVE[0].tank);
    DRIVE[0] = Drive::fresh();
    DRIVE[0].tank = gas;
    DRIVE[0].surface = temp;
    FILM[0] = dust;
    SHAFT[0] = Shaft::default();
    PATCH[0] = [Contact::default(); 4];
    // Recovery reseats the wheels. Retain the oil temperature, mode and
    // controller clock. Do not launch the car on a stored damper transient.
    for damper in &mut CYLINDERS[0]{damper.compression=0.;}
    SHOCK_LOG[0]=[[0.;SHOCK_STRIDE];4];
    WAKE[0]=Passage::default();GUST[0]=[0.;12];
    for q in &mut CORNER[0] { q.recover(); }
    // Only transient force and speed channels clear on recovery.
    // Keep the last measured pressure and temperatures until the
    // first sample in the recovered position.
    for i in 0..4{
        let saved=CORNER_LOG[0][i];
        CORNER_LOG[0][i]=[0.;CORNER_SIZE];
        for k in [0,1,3,4,5,8,9,26]{CORNER_LOG[0][i][k]=saved[k];}
        THERMAL[0][i][6..11].fill(0.);
        THERMAL[0][i][14..].fill(0.);
    }
    STABILITY_BRAKE[0]=0.;
    MODULATOR[0]=YawControl::default();
    VECTOR_DATA[0]=[0.;8];
    AXLES[0]=[0.;8];
    HANDBRAKE = false;
    INPUT = Human::default();
}
#[cfg(test)]
mod input_checks {
    use super::*;
    #[test]
    fn human_returns_to_zero_and_is_mirror_symmetric() {
        for speed in [0., 12., 30., 56., 80.] {
            let mut a = Human::default();
            let mut b = a;
            for _ in 0..90 {
                let right = a.angle(DEFAULTS, 1., speed, 2.62, 1.12);
                let left = b.angle(DEFAULTS, -1., speed, 2.62, 1.12);
                assert!(right > 0. && (left + right).abs() < 1e-5);
            }
            for _ in 0..20 {
                a.angle(DEFAULTS, 0., speed, 2.62, 1.12);
            }
            assert_eq!(a.angle(DEFAULTS, 0., speed, 2.62, 1.12), 0.);
        }
    }
}
