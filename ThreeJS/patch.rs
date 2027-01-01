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

fn ackermann(lock: f32, y: f32, l: f32) -> f32 {
    let tan = lock.tan();
    (tan / (1. - tan * y / l).max(0.48)).atan()
}
