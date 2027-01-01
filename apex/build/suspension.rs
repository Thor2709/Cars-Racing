// Kinematic approximation for the seven production vehicles. The hinge
// lengths and angles below are engineering estimates by suspension layout.
// Wheels are FL FR RL RR. Units are radians and metres in the exported API.
// Positive inclination is rotation about +Z, with the tyre top to the left.
// The spring and contact loads are integrated separately in patch.rs.
#[derive(Clone, Copy)]
struct Axle {
    static_in: f32, // degrees leaning inward
    gain: f32,      // extra degrees per 25 mm of compression
    caster: f32,    // degrees
    swing: f32,     // effective transverse swing radius
    rise: f32,      // outer pivot above its neutral line
    roll_axis: f32, // height of instantaneous roll axis
}

const fn arm(a: f32, g: f32, c: f32, r: f32, h: f32, z: f32) -> Axle {
    Axle {
        static_in: a,
        gain: g,
        caster: c,
        swing: r,
        rise: h,
        roll_axis: z,
    }
}
const BEAM: Axle = arm(0., 0., 0., 0., 0., 0.);
const UPRIGHTS: [[Axle; 2]; FACTORY.len()] = [
    // 944 and 930. Strut front, semi-trailing rear.
    [
        arm(0.55, 0.34, 3.5, 0.415, 0.004, 0.084),
        arm(1.00, 0.53, 0., 0.53, 0.008, 0.128),
    ],
    [
        arm(0.42, 0.31, 6.1, 0.37, 0.004, 0.091),
        arm(1.10, 0.50, 0., 0.52, 0.006, 0.131),
    ],
    // DB5 live axle and the 1977 V8 De Dion rear assembly.
    [arm(0.18, 0.43, 2.5, 0.383, -0.006, 0.122), BEAM],
    [arm(0.34, 0.46, 3.5, 0.422, -0.004, 0.109), BEAM],
    // VH and current Vantage, then G11.
    [
        arm(0.76, 0.65, 6.2, 0.445, 0.011, 0.078),
        arm(1.37, 0.62, 0., 0.50, 0.012, 0.110),
    ],
    [
        arm(1.10, 0.73, 7.4, 0.469, 0.014, 0.066),
        arm(1.49, 0.61, 0., 0.53, 0.014, 0.100),
    ],
    [
        arm(0.37, 0.51, 7.0, 0.482, 0.004, 0.085),
        arm(1.43, 0.51, 0., 0.53, 0.008, 0.127),
    ],
    // P2 R strut and multilink, with nominal R camber settings.
    [
        arm(0.30, 0.34, 4.0, 0.414, 0.003, 0.090),
        arm(0.30, 0.53, 0., 0.51, 0.007, 0.121),
    ],
    // VF II FE3. Strut and independent rear, provisional gains.
    [
        arm(0.67, 0.38, 6.9, 0.459, 0.007, 0.082),
        arm(1.09, 0.56, 0., 0.55, 0.009, 0.126),
    ],
];

// The current chassis coordinates place the origin on the road. Use the
// mean hub plane as the pitch reference for the production linkages.
// That keeps the 3D mounting points from swinging around the road surface.
#[no_mangle]
pub extern "C" fn pitch_pivot(model: usize) -> f32 {
    if model >= FILM_COUNT && model < FLEET {
        let p = DIMS[model];
        (p[3] + p[4] + p[5] + p[6]) * 0.25
    } else {
        0.
    }
}
fn steering_lock(wb: f32) -> f32 {
    (wb / 4.38).atan().clamp(0.43, 0.61)
}
#[no_mangle]
pub extern "C" fn front_wheel_lock(model: usize, wheel: usize, input: f32) -> f32 {
    if wheel >= 2 || model >= FLEET {
        return 0.;
    }
    let d = DIMS[model];
    ackermann(
        steering_lock(d[0]) * clamp(input, 1.),
        sign_side(wheel) * d[1] * 0.5,
        d[0],
    )
}
fn upright(model: usize, wheel: usize) -> Option<Axle> {
    UPRIGHTS
        .get(model.wrapping_sub(FILM_COUNT))?
        .get(wheel / 2)
        .copied()
}
fn sign_side(wheel: usize) -> f32 {
    if wheel & 1 == 0 {
        -1.
    } else {
        1.
    }
}

#[no_mangle]
pub extern "C" fn inclination(
    model: usize,
    wheel: usize,
    roll: f32,
    stroke: f32,
    steer: f32,
    rear_height_difference: f32,
) -> f32 {
    let Some(link) = upright(model, wheel) else {
        return 0.;
    };
    if link.swing == 0. {
        // Both hubs on a rigid tube lean together whatever the body angle.
        return (rear_height_difference / DIMS[model][2]).atan();
    }
    let lean = (link.static_in + link.gain * clamp(stroke, 0.109) / 0.025).to_radians();
    let caster = (link.caster.to_radians().sin() * steer.sin()).asin();
    roll + sign_side(wheel) * lean - caster
}
#[no_mangle]
pub extern "C" fn lateral_shift(model: usize, wheel: usize, roll: f32, stroke: f32) -> f32 {
    let Some(link) = upright(model, wheel) else {
        return 0.;
    };
    if link.swing == 0. {
        return 0.;
    }
    // A compression towards the top of the arm's arc reduces track.
    let span = |h: f32| (link.swing.powi(2) - h * h).max(0.).sqrt();
    let offset = span(link.rise + clamp(stroke, 0.109)) - span(link.rise);
    let lever = DIMS[model][3 + wheel] - link.roll_axis;
    sign_side(wheel) * offset - lever * roll.sin()
}

fn camber_slip(gamma: f32, v: f32, loose: bool) -> f32 {
    // Ratio of camber stiffness to cornering stiffness. The term enters
    // before combined-slip saturation. A parked tyre has no camber thrust.
    -gamma * (if loose { 0.026 } else { 0.075 }) * (v.abs() / 4.65).min(1.)
}

#[cfg(test)]
mod linkage_checks {
    use super::*;
    #[test]
    fn paired_wheels_mirror_under_opposite_travel_and_lock() {
        for id in 0..FLEET {
            for a in [0, 2] {
                for k in -25..=25 {
                    let s = k as f32 * 0.003;
                    let l = inclination(id, a, 0.04, s, 0.21, 0.035);
                    let r = inclination(id, a + 1, -0.04, s, -0.21, -0.035);
                    assert_eq!(l, -r);
                    assert_eq!(
                        lateral_shift(id, a, 0.04, s),
                        -lateral_shift(id, a + 1, -0.04, s)
                    );
                    assert!(l.is_finite() && l.abs() < 0.2);
                    assert!(lateral_shift(id, a, 0.04, s).abs() < 0.038);
                }
            }
        }
    }
    #[test]
    fn neutral_track_and_camber_thrust() {
        for id in 0..FLEET {
            for w in 0..4 {
                assert_eq!(lateral_shift(id, w, 0., 0.), 0.);
                let g = inclination(id, w, 0., 0., 0., 0.);
                assert_eq!(camber_slip(g, 0., false), 0.);
                let other = inclination(id, w ^ 1, 0., 0., 0., 0.);
                assert_eq!(camber_slip(g, 23., false), -camber_slip(other, 23., false));
                if id < 8 {
                    assert_eq!(inclination(id, w, 0.05, 0.05, 0.11, 0.019), 0.)
                }
            }
        }
        assert!(camber_slip(0.024, 11., false) < camber_slip(0.024, 11., true));
    }
    #[test]
    fn compression_tucks_the_top_in_and_shortens_track() {
        for id in 8..FLEET {
            for w in [0, 2] {
                if upright(id, w).unwrap().swing == 0. {
                    continue;
                }
                let base = inclination(id, w, 0., 0., 0., 0.);
                assert!(inclination(id, w, 0., 0.067, 0., 0.) < base);
                assert!(lateral_shift(id, w, 0., 0.067) > 0.);
                if w == 0 {
                    assert!(inclination(id, w, 0., 0., 0.20, 0.) < base);
                }
            }
        }
    }
    #[test]
    fn coupled_rear_wheels_stay_parallel() {
        for id in [10, 11] {
            assert_eq!(
                inclination(id, 2, 0.06, 0.059, 0., 0.042),
                inclination(id, 3, 0.06, -0.061, 0., 0.042)
            );
            assert_eq!(inclination(id, 2, 0.07, 0.015, 0., 0.), 0.);
            assert_eq!(lateral_shift(id, 2, 0.07, 0.015), 0.);
        }
    }
}
