// Per-wheel suspension, driven slip and contact-patch force. SI units.
// The contact state is separate from body motion and the 34-float car ABI.
// Order FL FR RL RR. Positive lateral forces and steering point right.
#[derive(Clone, Copy, Default)]
#[repr(C)]
struct Contact {
    z: f32,
    dz: f32,
    road: f32,
    sag: f32,
    alpha: f32,
    kappa: f32,
    fx: f32,
    fy: f32,
    fz: f32,
    steer: f32,
    abs: f32,
    tc: f32,
    use_grip: f32,
    friction: f32,
    material: f32,
    speed: f32,
}
static mut PATCH: [[Contact; 4]; 8] = unsafe { std::mem::zeroed() };
#[no_mangle]
pub unsafe extern "C" fn patch_data() -> *const f32 {
    PATCH.as_ptr().cast()
}

impl Contact {
    // Unsprung motion with tyre compliance and a separate sprung mass.
    // The suspension is preloaded statically. Road input and damper
    // velocity are relative to the plane through the centre of the body.
    fn vertical(
        &mut self,
        bump: f32,
        body: &mut f32,
        rate: &mut f32,
        k: f32,
        compression: f32,
        rebound: f32,
        bar: f32,
        mass: f32,
        load: f32,
        g: f32,
        low_profile: bool,
    ) -> f32 {
        let unsprung = (mass * 0.105).clamp(30., 55.);
        let kt = if low_profile { 242000. } else { 202000. };
        let kt_damp = if low_profile { 465. } else { 523. };
        let step = clamp((bump - self.road) / DT, 1.16);
        self.road = bump;
        let dy = *body + self.z;
        let rel = *rate + self.dz;
        let damper = if rel > 0. { compression } else { rebound };
        let bound = (dy - 0.064).max(0.) * 146000. + (dy + 0.091).min(0.) * 84000.;
        let elastic = k * dy + bar + bound;
        // Semi-implicit damper coupling. This keeps a narrow kerb from
        // making the light wheel bounce numerically at 120 Hz.
        let damper_force = k * damper * rel / (1. + DT * k * damper / (2. * unsprung));
        let spring = elastic + damper_force;
        let pressure = mass * 9.81 + kt * (bump - self.z) + kt_damp * (step - self.dz);
        let contact = pressure.max(0.);
        let net = contact - mass * 9.81 - unsprung * (g - 9.81) - spring;
        self.dz = clamp(
            self.dz + DT * net / (unsprung + DT * (kt_damp + kt * DT)),
            4.5,
        );
        self.z = clamp(self.z + self.dz * DT, 0.15);
        let accel = (load - mass * 9.81 - unsprung * (g - 9.81) - spring) / (mass - unsprung);
        *rate = clamp(*rate + DT * accel, 2.75);
        *body = clamp(*body + DT * *rate, 0.133);
        self.sag = dy;
        self.fz = contact;
        contact
    }
    // Compact combined-slip brush model. Normalised force is parabolic
    // through adhesion, peaks at unity, then decays towards sliding grip.
    // The coefficient multiplies the longitudinal and lateral slip vector.
    fn brush(u: f32, v: f32, loss: f32) -> f32 {
        let rho = (u * u + v * v).sqrt();
        if rho <= 1. {
            2. - rho
        } else {
            let r = (rho - 1.).powi(2);
            (1. - loss * r / (0.9 + r)) / rho
        }
    }
    // Solve against wheel inertia rather than prescribing wheel rpm.
    // The forward term is implicit down to rest. The normalised lateral
    // slip includes a finite distance delay for tread distortion.
    fn forces(
        &mut self,
        vx: f32,
        vy: f32,
        spin: &mut f32,
        radius: f32,
        road_mu: f32,
        ratio: f32,
        drive: f32,
        brake: f32,
        aids: u32,
        surface: u8,
        fz: f32,
        steer: f32,
        inclination: f32,
        sport: bool,
    ) -> (f32, f32) {
        let (sn, cs) = steer.sin_cos();
        let speed = vx * cs + vy * sn;
        let cross = vy * cs - vx * sn;
        self.speed = speed;
        self.material = surface as f32;
        self.steer = steer;
        let ref_speed = speed.abs().max(2.7);
        let peak_y = fz.max(0.) * road_mu * (3500. / fz.max(200.)).powf(0.078);
        let peak_x = peak_y * ratio;
        self.friction = road_mu;
        let loose = surface == 1 || surface == 2;
        let alpha_peak = if loose {
            0.202
        } else if sport {
            0.129
        } else {
            0.139
        };
        let kappa_peak = if loose { 0.209 } else { 0.139 };
        let alpha = (-cross / speed.abs().max(4.65)).atan()
            + camber_slip(inclination, speed, loose);
        let a = if loose { 0.51 } else { 0.287 };
        // At very low speed the bristles relax in time as well as distance.
        let mix = (DT * speed.abs().max(11.) / a).min(1.);
        self.alpha += (alpha - self.alpha) * mix;
        let y = self.alpha / alpha_peak;
        let loss = if loose {
            0.08
        } else if sport {
            0.224
        } else {
            0.196
        };
        let free = (1. - y * y).max(0.).sqrt();
        let reserve = (free * 0.94 + 0.043).min(0.974);
        let slip = (*spin * radius - speed) * drive.signum() / ref_speed;
        let tc = if aids & TRACTION != 0 {
            (drive.abs() - peak_x * reserve)
                .max(0.)
                .max(drive.abs() * ((slip - 0.105) / 0.058).clamp(0., 1.))
        } else {
            0.
        };
        self.tc = (tc / drive.abs().max(1.)).min(1.);
        let drive = (drive.abs() - tc).max(0.) * drive.signum();
        let locked = (speed.abs() - *spin * radius * speed.signum()) / ref_speed;
        let abs = if aids & ABS != 0 && speed.abs() > 1.24 {
            (brake - peak_x * reserve)
                .max(0.)
                .max(brake * ((locked - 0.124) / 0.062).clamp(0., 0.98))
        } else {
            0.
        };
        self.abs = (abs / brake.max(1.)).min(1.);
        let brake = (brake - abs).max(0.);
        // I/r² is the effective mass at the tread. Drive torque and caliper
        // torque integrate before reaction from the contact patch.
        let h = DT / (if sport { 11.45 } else { 12.68 });
        let wheel = *spin * radius + h * drive;
        let sign = if wheel.abs() > 0.015 {
            wheel.signum()
        } else {
            speed.signum()
        };
        let request = wheel - brake * h * sign;
        let denom = kappa_peak * ref_speed;
        let q = (request - speed) / denom;
        let gain = h * peak_x / denom;
        let mut x = q / (1. + gain * Self::brush(self.kappa / kappa_peak, y, loss));
        // Bounded scalar solve of x + gain * x * brush(x,y) = q.
        // A fixed number of updates keeps the browser and native code equal.
        for _ in 0..3 {
            x = q / (1. + gain * Self::brush(x, y, loss));
        }
        let mut rolling = speed + x * denom;
        let mut shear = Self::brush(x, y, loss);
        if brake > 0. && (rolling * sign <= 0. || speed.abs() < 0.14 && wheel.abs() <= brake * h) {
            rolling = 0.;
            x = -speed / denom;
            shear = Self::brush(x, y, loss);
        }
        self.kappa = x * kappa_peak;
        self.fx = x * shear * peak_x;
        self.fy = y * shear * peak_y;
        self.use_grip = ((x * x + y * y).sqrt() * shear).min(1.);
        // Prevent unbounded rpm on an airborne driven wheel.
        *spin = clamp(rolling, 124.) / radius;
        (self.fx * cs - self.fy * sn, self.fx * sn + self.fy * cs)
    }
}

// Rigid body has heave, pitch and roll, no fourth (twisting) degree of
// freedom. Project both displacement and velocity back to that plane.
fn plane(w: &mut [f32; 4], rig: &[f32; 9], front: f32) {
    let [a, b, c, d] = *w;
    let f = (a + b) * 0.5;
    let r = (c + d) * 0.5;
    let roll = ((a - b) * rig[1] * front + (c - d) * rig[2] * (1. - front))
        / (rig[1].powi(2) * front + rig[2].powi(2) * (1. - front)).max(0.01);
    let x = 0.5 * roll * rig[1];
    let y = 0.5 * roll * rig[2];
    *w = [f + x, f - x, r + y, r - y];
}
fn ackermann(lock: f32, y: f32, l: f32) -> f32 {
    let tan = lock.tan();
    (tan / (1. - tan * y / l).max(0.48)).atan()
}
#[cfg(test)]
mod contact_checks {
    use super::*;
    #[test]
    fn friction_cannot_be_spent_twice() {
        for a in -90..=90 {
            for b in -90..=90 {
                let x = a as f32 * 0.1;
                let y = b as f32 * 0.1;
                let k = Contact::brush(x, y, 0.199);
                assert!((x * x + y * y) * k * k <= 1.000005);
            }
        }
        assert!(Contact::brush(7., 0., 0.199) * 7. < 0.84);
    }
    #[test]
    fn inner_wheel_turns_more_than_the_outer() {
        let (l, r) = (ackermann(0.38, -0.8, 2.5), ackermann(0.38, 0.8, 2.5));
        assert!(r > l && r > 0.38 && l < 0.38);
        assert_eq!(r, -ackermann(-0.38, -0.8, 2.5));
    }
    #[test]
    fn free_rolling_and_no_drive_without_a_normal_load() {
        let mut p = Contact::default();
        let mut wheel = 50.;
        let f = p.forces(
            16., 0., &mut wheel, 0.32, 1.24, 1., 0., 0., 0, 0, 3500., 0., 0., true,
        );
        assert!(f.0.abs() < 0.005 && f.1 == 0.);
        let f = p.forces(
            16., 2., &mut wheel, 0.32, 1.24, 1., 9000., 0., 0, 0, 0., 0.02, 0., true,
        );
        assert!(f.0 == 0. && f.1 == 0. && wheel > 50.);
    }
    #[test]
    fn suspension_returns_to_static_load() {
        let mut p = Contact::default();
        let (mut body, mut v) = (0., 0.);
        for n in 0..540 {
            let f = p.vertical(
                if n < 11 { 0.037 } else { 0. },
                &mut body,
                &mut v,
                38200.,
                0.061,
                0.088,
                0.,
                355.,
                355. * 9.81,
                9.81,
                false,
            );
            assert!(f.is_finite() && f >= 0.);
        }
        assert!((p.fz - 355. * 9.81).abs() < 1. && body.abs() < 0.0002);
    }
}
