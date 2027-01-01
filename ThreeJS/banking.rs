// One tensor-product cubic fit on the first banking. The two extra columns
// carry antisymmetric endpoint coefficients. Heights are quantized at 10 µm.
// See track/refine06.py for the spatial validation and exact knot layout.
const BOWL_GRID: &[u8; 20 * 27 * 2] = include_bytes!("env/bowl06.bin");

#[inline]
fn cardinal(t: f32) -> [f32; 4] {
    let a = 1. - t;
    [a * a * a / 6., (4. - 6. * t * t + 3. * t * t * t) / 6.,
        (4. - 6. * a * a + 3. * a * a * a) / 6., t * t * t / 6.]
}

#[inline]
fn cardinal_dx(t: f32) -> [f32; 4] {
    let a = 1. - t;
    [-0.5 * a * a, -2. * t + 1.5 * t * t,
      2. * a - 1.5 * a * a, 0.5 * t * t]
}

// Return vertical displacement and its analytic derivative with respect
// to transverse position in metres. A short continuation in the width of
// the edge paint meets the unchanged runoff without a hard normal seam.
#[inline]
fn banking(s: f32, half: f32, x: f32) -> (f32, f32) {
    let shoulder = x.abs() - half;
    if !(728.0..864.0).contains(&s) || shoulder >= 0.221 || half <= 0. {
        return (0., 0.);
    }
    let row = (s - 728.) * 0.125;
    let ix = (row as usize).min(16);
    let transverse = ((x / half + 1.) * 12.).clamp(0., 24.);
    let jx = (transverse as usize).min(23);
    let along = cardinal(row - ix as f32);
    let transverse_frac = transverse - jx as f32;
    let across = cardinal(transverse_frac);
    let dx = cardinal_dx(transverse_frac);
    let (mut d, mut angle) = (0., 0.);
    for j in 0..4 {
        let mut c = 0.;
        for i in 0..4 {
            let off = 2 * (27 * (ix + i) + jx + j);
            c += along[i] * i16::from_le_bytes([BOWL_GRID[off], BOWL_GRID[off+1]]) as f32;
        }
        d += c * across[j];
        angle += c * dx[j];
    }
    let rate = angle * (0.00012 / half);
    if shoulder > 0. {
        let a = 1. - shoulder / 0.221;
        return (rate * x.signum() * shoulder * a * a, rate * a * (3. * a - 2.));
    }
    (d * 0.00001, rate)
}
#[inline]
fn surveyed_surface(s: f32, r: &Section, x: f32) -> f32 {
    surface(r,x) + banking(s,r[5],x).0
}
#[inline]
fn surveyed_bank(s: f32, r: &Section, x: f32) -> f32 {
    bank_at(r,x) + banking(s,r[5],x).1
}
// Public slope query for the registration rig and numerical checks.
#[no_mangle]
pub unsafe extern "C" fn tangent(s:f32,x:f32)->f32 {
    surveyed_bank(s,&road_at(s),x)
}
