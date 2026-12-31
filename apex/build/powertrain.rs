// Separate telemetry keeps the compact 34-float chassis ABI and the renderer independent.
include!("packed/chassis.rs");
#[path = "headers.rs"]
mod headers;
#[derive(Clone, Copy, Default)]
#[repr(C)]
struct Drive {
    pedal: f32, // 0 smoothed throttle plate
    tank: f32,  // 1 normalized charge
    flow: f32,  // 2 solenoid pressure
    plume: f32, // 3 visible pulse
    shift: f32, // 4 ignition interruption, seconds left
    phase: f32, // 5 crank radians
    focus: f32, // 6-8 expression weights and gaze in metres
    smile: f32,
    eyes: f32,
    wake: f32, // 9 drag benefit
    overrun: f32,
    cooldown: f32,
    patch: [f32; 4],   // 12-15 vertical contact
    load: [f32; 4],    // 16-19 corner load
    surface: [f32; 4], // 20-23 per-corner temperature
}
static mut DRIVE: [Drive; 8] = unsafe { std::mem::zeroed() };
#[no_mangle]
pub unsafe extern "C" fn drive_data() -> *mut f32 {
    DRIVE.as_mut_ptr() as *mut f32
}
impl Drive {
    fn fresh() -> Self {
        Self {
            tank: 1.,
            surface: [69.; 4],
            ..Default::default()
        }
    }
    fn update(
        &mut self,
        c: &mut State,
        car: usize,
        gas: f32,
        ai: bool,
        input: f32,
        limit: f32,
        tow: f32,
    ) -> f32 {
        let tuner = car < 4;
        self.wake = tow;
        let gear = (c.gear - 1.) as usize;
        let ratios = [18., 30., 43., 56., 70., 84.];
        let old = self.pedal;
        self.pedal += clamp(gas - self.pedal, DT * if gas > old { 8.0 } else { 13.5 });
        self.shift = (self.shift - DT).max(0.);
        let upshift = gear < 5 && c.v > ratios[gear] * 0.946 && self.shift == 0.;
        if upshift {
            c.gear += 1.;
            self.shift = if car == 6 { 0.187 } else { 0.093 };
        } else if gear > 0 && c.v < ratios[gear - 1] * 0.806 && self.shift == 0. {
            c.gear -= 1.;
            self.shift = 0.055;
        }
        let rev = (c.v / ratios[(c.gear - 1.) as usize])
            .max(0.14 + 0.24 * self.pedal)
            .min(1.055);
        c.rev += (rev - c.rev) * DT * 21.;
        self.phase = (self.phase
            + DT * std::f32::consts::TAU
                * c.rev
                * [129., 116., 141., 128., 151., 128., 85., 137.][car])
            % (std::f32::consts::TAU * if car == 3 { 2. } else { 1. });
        let arm = if ai {
            limit > c.v + 5. && c.v > 14. && (self.flow > 0.1 || self.tank > 0.38)
        } else {
            input > 0.1
        };
        self.cooldown = (self.cooldown - DT).max(0.);
        let open =
            tuner && arm && gas > 0.66 && c.brake < 0.05 && self.tank > 0. && self.cooldown == 0.;
        self.tank = (self.tank
            + DT * if open {
                -0.205
            } else if self.flow > 0.03 {
                0.
            } else {
                0.05 + 0.078 * c.brake
            })
        .clamp(0., 1.);
        if self.tank == 0. {
            self.cooldown = 2.6;
        }
        self.flow += clamp((if open { 1. } else { 0. }) - self.flow, DT * 9.);
        if tuner {
            // Overrun on throttle lift and ignition cut. Snot Rod's side pipes light up at launch.
            if upshift && self.pedal > 0.46 {
                self.overrun = 0.71;
            }
            if gas < 0.05 && old > 0.93 && c.rev > 0.51 {
                self.overrun = self.overrun.max(0.31);
            }
            self.overrun = (self.overrun - DT * 2.86).max(0.);
            let launch = if car == 3 { 0.85 } else { 0.51 };
            let launch = launch * self.pedal * (1. - (c.v / 12.).powi(2)).clamp(0., 1.);
            let plume = self.overrun.max(self.flow).max(launch);
            self.plume += clamp(plume - self.plume, DT * 11.);
        }
        let concentrate =
            (c.brake * 0.76 + self.flow * 0.34 + c.grip * 0.35 + c.v * 0.004).clamp(0., 1.);
        self.focus += (concentrate - self.focus) * DT * 7.;
        self.smile += ((self.pedal * 0.39 + 0.13) * (1. - self.focus) - self.smile) * DT * 5.;
        self.eyes += clamp(
            clamp(c.steer * 0.71 + c.yaw * 0.106, 0.102) - self.eyes,
            DT * 0.98,
        );
        self.pedal
            * (1. + self.flow * [0.40, 0.49, 0.44, 0.29, 0., 0., 0., 0.][car])
            * if self.shift > 0. {
                0.20
            } else if c.rev >= 1.03 {
                0.3
            } else {
                1.
            }
    }
}
